import pathlib,hashlib,json,time,itertools
from fractions import Fraction as F
import numpy as np
h=pathlib.Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
t0=time.monotonic()
rows=[]
for mode in ('O','I'):
 p=h/f'width-four-{mode}.json';d=json.loads(p.read_bytes())
 W=12;full=(1<<W)-1;mid=sum(1<<j for j in range(W) if j%3!=1)
 # Generate actual row subsets from original geometric vertices, not
 # submasks of prefiltered predecessor requirements.
 opts={}
 for R in (full,mid):
  X={j for j in range(W) if R>>j&1};L=[]
  for c in range(1<<W):
   C={j for j in range(W) if c>>j&1}
   if not C<=X or (mode=='I' and any(j+1 in C for j in C)):continue
   cover={k for j in C for k in (j-1,j,j+1)}
   L.append((c,len(C),sum(1<<j for j in X-cover)))
  opts[R]=L
 def step(t,R,nextR,norm):
  K=sorted(t);prev=np.array([k[0] for k in K],np.int32)
  pending=np.array([k[1] for k in K],np.int32)
  C=np.array([t[k][0] for k in K],np.int64)
  assert max(abs(int(v)) for v in C)<2**50
  assert max(t[k][1] for k in K)*len(K)<2**62
  N=np.array([t[k][1] for k in K],np.int64);out={}
  for mask,size,not_horiz in opts[R]:
   ok=(pending&mask)==pending
   if mode=='I':ok&=(prev&mask)==0
   u=not_horiz&~prev;ok&=(u&nextR)==u
   ii=np.flatnonzero(ok)
   if not len(ii):continue
   # Independently sort all feasible predecessors by (new pending,cost).
   # Group minimum-cost ties, then sum exact integer multiplicities.
   u=u[ii];v=C[ii]+size-norm
   order=np.lexsort((v,u));u=u[order];v=v[order];n=N[ii[order]]
   starts=np.r_[0,np.flatnonzero(u[1:]!=u[:-1])+1]
   end=np.r_[starts[1:],len(u)]
   b=u[starts];mins=v[starts]
   yes=v==np.repeat(mins,end-starts)
   counts=np.add.reduceat(np.where(yes,n,0),starts)
   assert np.all(counts>0)
   out.update({(mask,int(a)):(int(c),int(k)) for a,c,k in zip(b,mins,counts)})
  return out
 def cv(t):return {k:c for k,(c,n) in t.items()}
 def score(t):
  best=min(c for (m,u),(c,n) in t.items() if not u)
  return [best,sum(n for (m,u),(c,n) in t.items() if not u and c==best)]
 a,b=d['cost_cycle'];assert b==a+1 and d['cycle_period']==1
 target_cost={(i,j):v for i,j,v in d['cycle_cost_vector']}
 keys=sorted(target_cost);assert len(keys)==d['state_count']
 rel=[F(x) for x in d['relation']];D=len(rel);history=[];vectors=[]
 t={(0,0):(0,1)}
 for k in range(1,b+D+1):
  for R,N,c in ((full,mid,0),(mid,full,0),(full,full,8)):
   t=step(t,R,N,c)
  sc=score(t);history.append(sc)
  if k<len(d['terminal_prefix']):assert sc==d['terminal_prefix'][k]
  if k>=a:assert cv(t)==target_cost,(mode,k)
  if k>=b:
   v=tuple(t[q][1] for q in keys);vectors.append(v)
   if k==b:assert list(v)==d['cycle_count_vector']
  print(mode,k,sc,'elapsed',round(time.monotonic()-t0,3),flush=True)
 assert len(vectors)==D+1
 # Exact integer check of every state in the annihilator, not only
 # terminal sequence. Equality of cost vectors proves fixed tied transfer.
 assert all(vectors[D][i]==sum(rel[j]*vectors[j][i] for j in range(D)) for i in range(len(keys)))
 bad=rel.copy();bad[-1]+=1
 assert any(vectors[D][i]!=sum(bad[j]*vectors[j][i] for j in range(D)) for i in range(len(keys)))
 assert all(history[b+j-1][1]==v for j,v in enumerate(d['initial_terminal_counts']))
 assert history[b+D-1][1]==d['terminal_relation_check']
 rows.append({'mode':mode,'width':4,'source_sha256':sha(p),'cycle':d['cost_cycle'],'states':len(keys),'verified_order':D,'terminal_prefix':history,'full_vector':'PASS','mutated_annihilator':'REJECTED'})
print(json.dumps({'rows':rows},indent=2))

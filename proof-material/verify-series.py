"""Derive the two printed generating functions from certified scalar data.

The geometric verifier supplies the full-vector recurrence; this check is
only the exact scalar algebra, not a second run of the geometric verifier.
"""
from pathlib import Path
import json
from fractions import Fraction as Q

ROOT = Path(__file__).resolve().parent
def trim(a):
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return trim(c)
def rem(a,b):
    a=trim(list(map(Q,a)))
    while a != [0] and len(a)>=len(b):
        k=len(a)-len(b)
        x=a[-1]/b[-1]
        for j,y in enumerate(b):
            a[k+j]-=x*y
        trim(a)
    return a
def gcd(a,b):
    while b != [0]:
        a,b=b,rem(a,b)
    return [x/a[-1] for x in a]

printed={
    'O':([1,96,781,-1847,883,-898,23712,-13774,-1368,-21380,-4692,-1368,-10,264,72],[1,-2,1,-1,1]),
    'I':([1,17,142,-152,12,-8,3940,656],[1,-1])
}
for mode,(num,den) in printed.items():
    d=json.loads((ROOT/f'width-four-{mode}.json').read_text(encoding='utf-8'))
    b=d['cost_cycle'][1]
    rel=list(map(Q,d['relation']))
    n=len(rel)
    seq=[Q(x[1]) for x in d['terminal_prefix'][:b]]+list(map(Q,d['initial_terminal_counts']))
    assert len(seq)==b+n
    assert sum(x*y for x,y in zip(rel,seq[b:]))==Q(d['terminal_relation_check'])
    q=trim([Q(1)]+[-x for x in reversed(rel)])
    p=trim(mul(seq,q)[:b+n])
    assert mul(p,den)==mul(num,q)
    assert gcd(list(map(Q,num)),list(map(Q,den)))==[1]
    print(mode, 'rational function and reduced denominator: PASS')

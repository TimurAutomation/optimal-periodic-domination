# Optimal Domination in Periodically Perforated Graphs

Timur Bakhodirkhodzhaev · [ORCID](https://orcid.org/0009-0009-0068-8582) · 13 December 2026 · [DOI](https://doi.org/10.5281/zenodo.25152206)

## Abstract

We show that for a finite integral-weighted directed multigraph the edge language of minimum-weight accepting walks, with the length fixed, is effectively regular. Applied to dominating and independent dominating sets in fixed-width perforated strips, this gives exact rational generating functions for the numbers of optima and an effective residue-wise classification of their growth. For framed masks obtained by repeating a fixed motif between fixed boundary words, a bounded-edit argument forces a common affine slope across all length residues for each domination number. Consequently, their difference is eventually periodic or grows linearly with bounded periodic fluctuation, and the lengths giving equality are effectively ultimately periodic. At coarse width four we obtain the all-length ordinary optimum-count generating function and its exponential rate; the independent count has the previously established eventual constant 4608.

## Common definitions and scientific questions

A retained coarse cell represents the eight vertices of its $3\times3$ block excluding its center. Edges join fine vertices at Manhattan distance one. Write $\gamma(G)$ and $i(G)$ for minimum ordinary and independent domination cardinalities. Counts refer to minimum-cardinality sets, not inclusion-minimal sets.

## Main results

### 1. Optimal-word languages and minimum-set enumeration

#### Theorem 1 — Effective optimal-word language

Let $D$ be a finite directed multigraph with distinguished edges,
a fixed initial vertex, a fixed accepting set, and integral edge
weights. For length $n$, let $m(n)$ be the minimum weight of
an accepting walk, taking $+\infty$ if none exists.
Then one can effectively compute $N,p$ such that on every residue modulo
$p$, the sufficiently long lengths are either all infeasible or
$m(n)=\lambda_r n+\beta_r$ for rational $\lambda_r,\beta_r$.
The language of accepting edge-words attaining their length's minimum
is effectively regular. Its count sequence has a rational generating
function and an effective constant-coefficient recurrence.

After a further effective refinement into residues, the count is
eventually zero, eventually polynomial (including constant), or
of order $\Theta(j^{k-1}\rho^j)$ in the residue index $j$,
with algebraic $\rho>1$ and positive integral $k$ in the
exponential case.

[Theorem 1 in the article](Article.en.pdf#page=2).

#### Corollary 2 — Minimum-set enumeration in fixed-width strips

For each fixed coarse width $w\ge1$, in both ordinary and independent
domination of full perforated strips of height $h$, the minimum-set
count has an effective rational generating function, recurrence and
residue growth classification. The same holds for fixed finite
boundary rules and a fixed periodic interior, using their actual
accepting conditions.

[Corollary 2 in the article](Article.en.pdf#page=4).

**Exact width-four example.** For ordinary domination at coarse width four, with the empty strip
convention $a_0=1$, an exact generating function is


$$
\frac{P(z)}{(1-z)(1-z-z^3)},
$$


where


$$
\begin{aligned}
P(z)={}&1+96z+781z^2-1847z^3+883z^4-898z^5\\
 &+23712z^6-13774z^7-1368z^8-21380z^9\\
 &-4692z^{10}-1368z^{11}-10z^{12}+264z^{13}+72z^{14}.
\end{aligned}
$$


The exact recurrence


$$
a_{n+4}=2a_{n+3}-a_{n+2}+a_{n+1}-a_n\quad(n\ge11)
$$


follows. In particular, the growth is $\Theta(\rho^h)$, where
$\rho>1$ is the real root of $\rho^3-\rho^2-1=0$.

For independent domination the all-length series is

$$
\frac{1+17z+142z^2-152z^3+12z^4-8z^5+3940z^6+656z^7}{1-z}.
$$

The eventual constant 4608 from height seven was already established in earlier work; the all-length generating function and the uniform language method are the extension.

### 2. Periodic masks, affine slopes and equality

#### Theorem 3 — Periodic defects and equality

Let $H_n$ have fixed coarse width, a fixed finite prefix and suffix, and $n$ repetitions of a fixed motif of at least one coarse row. Assume it is framed for every sufficiently large $n$. Let $B_n=bn+c$ count its retained cells, and let $g(n)=\gamma(G(H_n))$, $j(n)=i(G(H_n))$.

There exist effective integers $N,p\ge1$, rational numbers $\lambda_g,\lambda_i$, and rational periodic functions $a_g,a_i$ on $\mathbb Z/p\mathbb Z$, such that for every $n\ge N$,


$$
g(n)=\lambda_g n+a_g(n\bmod p),\qquad
j(n)=\lambda_i n+a_i(n\bmod p).
$$


In particular, the defects $g(n)-2B_n$ and $j(n)-2B_n$ have a single affine slope each and bounded periodic remainders. The difference $j(n)-g(n)$ is eventually bounded periodic if $\lambda_i=\lambda_g$, and otherwise grows linearly with bounded periodic fluctuation. The set of $n$ giving equality is effectively ultimately periodic, finite in the positive-slope case. All finite exceptions are computable.

[Theorem 3 in the article](Article.en.pdf#page=5).

The full proofs, supporting lemmas and detailed scope are in [Article.en.pdf](Article.en.pdf). The all-parameter classification remains open beyond the stated results.

## References

- T. Bakhodirkhodzhaev, Domination and Enumeration in Perforated Block Grids, 2026. [DOI](https://doi.org/10.5281/zenodo.24794960)
- T. Bakhodirkhodzhaev, Domination in Perforated and Recursive Graphs, 2026. [DOI](https://doi.org/10.5281/zenodo.25027697)
- J. Su, J. Allagan, S. Gao, O. Malomo, W. Gao and E. Eyob, Dominion on Grids, Mathematics 12 (2024), 3408. [DOI](https://doi.org/10.3390/math12213408)
- T. Kotek, J. Preen, F. Simon, P. Tittmann and M. Trinks, Recurrence relations and splitting formulas for the domination polynomial, Electron. J. Combin. 19(3) (2012), P47. [Article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i3p47), [arXiv](https://arxiv.org/abs/1206.5926)
- S. Almagor, I. Jecker, F. Mazowiecki, L. Orlikowski, D. Purser and H. Sinclair-Banks, Representing One Letter Weighted Automata over the Tropical Semiring, LIPIcs 391 (CONCUR 2026), 10:1–10:20. [DOI](https://doi.org/10.4230/LIPIcs.CONCUR.2026.10)
- T. Bakhodirkhodzhaev, Counting minimum dominating sets in perforated grids derived from the Sierpinski carpet graph, version 1.1, 2026. [DOI](https://doi.org/10.5281/zenodo.24774415)
- S. Mertens, Domination Polynomials of the Grid, the Cylinder, the Torus, and the King Graph, J. Integer Seq. 27 (2024). [arXiv](https://arxiv.org/abs/2408.08053)
- E. Carta-Gerardino and P. Babaali, Weighted Automata and Recurrence Equations for Regular Languages, 2010. [arXiv](https://arxiv.org/abs/1007.1045)

**Keywords:** domination, independent domination, regular language, rational generating function, periodic mask.

- T. Bakhodirkhodzhaev, Optimal periodic domination — supporting software, 2026. [GitHub](https://github.com/TimurAutomation/optimal-periodic-domination).

## Files

- [Article (PDF)](Article.en.pdf)
- [LaTeX source](Article.en.tex)
- Computational proof material: [Proof-Material.zip](https://doi.org/10.5281/zenodo.25152206); source tree: [proof-material/](https://github.com/TimurAutomation/optimal-periodic-domination/tree/v1/proof-material) (unchanged from the first edition)

The archive contains its own reproduction instructions and SHA-256 checksums. The article distinguishes exact values, proved bounds and open cases. No end-to-end formal machine verification of this article is claimed.

This work was carried out with substantial assistance from GPT-6.2.

## Reproduction and tests

See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for executable commands and the distinction between checks performed and larger computations.

Run python proof-material/verify-series.py using Python 3.10+. For the full geometric vector-certificate check, install NumPy in an isolated environment and run python proof-material/verify-width-four.py.

Both exact rational generating functions passed the scalar polynomial and reduced-denominator check. The original full-vector recurrence certificates and their independent geometric checker are included; the large vector recurrence check was not rerun for this edition. No new formal verification or human peer review is claimed.

The companion [Proof-Material.zip](https://doi.org/10.5281/zenodo.25152206) contains the complete certificate material and its own README. The source repository exposes the same member bytes under proof-material/. The archive checksum file covers the full proof-material tree.

## Citation and rights

The revised article supersedes the [first edition](https://doi.org/10.5281/zenodo.25116636). The mathematical statements and proof bodies remain unchanged. The manuscript adds explicit attribution of earlier enumeration, domination-polynomial methods and regular-language counting, with eight references instead of five. Typography, links and reader proof anchors are normalized. No new computation or formal acceptance is claimed.

See [CITATION.cff](CITATION.cff) (preferred paper citation and supporting software metadata) and [citation.bib](citation.bib). The article and original scientific material are CC BY 4.0; original supporting code is Apache-2.0, to the extent rights are held. See [LICENSING.md](LICENSING.md) and the full license texts in the proof archive.

Copyright © 2026 by Timur Bakhodirkhodzhaev. The copyright notice applies only to original contributions in which the named author holds copyright. Third-party materials retain their own rights and licenses.

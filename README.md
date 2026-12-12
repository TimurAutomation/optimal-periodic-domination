# Optimal Domination in Periodically Perforated Graphs

Timur Bakhodirkhodzhaev · [ORCID](https://orcid.org/0009-0009-0068-8582)

[DOI: 10.5281/zenodo.25116636](https://doi.org/10.5281/zenodo.25116636)

We show that for a finite integral-weighted directed multigraph the edge language of minimum-weight accepting walks, with the length fixed, is effectively regular. Applied to dominating and independent dominating sets in fixed-width perforated strips, this gives exact rational generating functions for the numbers of optima and an effective residue-wise classification of their growth. For framed masks obtained by repeating a fixed motif between fixed boundary words, a bounded-edit argument forces a common affine slope across all length residues for each domination number. Consequently their difference is eventually periodic or grows linearly with bounded periodic fluctuation, and the lengths giving equality are effectively ultimately periodic. At coarse width four we obtain the all-length ordinary optimum-count generating function and its exponential rate; the independent count has the previously established eventual constant 4608.

## Files

- [Article (PDF)](Article.en.pdf)
- [LaTeX source](Article.en.tex)
- Computational proof material: Proof-Material.zip (archive); source tree: proof-material/

The archive contains its own reproduction instructions and SHA-256 checksums. The article distinguishes exact values, proved bounds and open cases. No end-to-end formal machine verification of this article is claimed.

This work was carried out with substantial assistance from GPT-6.2.

## Reproduction and tests

Run python proof-material/verify-series.py using Python 3.10+. For the full geometric vector-certificate check, install NumPy in an isolated environment and run python proof-material/verify-width-four.py.

Both exact rational generating functions passed the scalar polynomial and reduced-denominator check. The original full-vector recurrence certificates and their independent geometric checker are included; the large vector recurrence check was not rerun for this edition. No new formal verification or human peer review is claimed.

The Zenodo attachment Proof-Material.zip contains the complete certificate material and its own README. The source repository exposes the same member bytes under proof-material/. The archive checksum file covers the full proof-material tree.

## Citation and rights

See CITATION.cff (preferred paper citation and supporting software metadata) and citation.bib. The article and original scientific material are CC BY 4.0; original supporting code is Apache-2.0, to the extent rights are held. See LICENSING.md and the full license texts in the proof archive.

Copyright © 2026 by Timur Bakhodirkhodzhaev. The copyright notice applies only to original contributions in which the named author holds copyright. Third-party materials retain their own rights and licenses.

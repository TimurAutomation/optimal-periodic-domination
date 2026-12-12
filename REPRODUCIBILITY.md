# Reproduction and verification

Run python proof-material/verify-series.py using Python 3.10+. For the full geometric vector-certificate check, install NumPy in an isolated environment and run python proof-material/verify-width-four.py.

Both exact rational generating functions passed the scalar polynomial and reduced-denominator check. The original full-vector recurrence certificates and their independent geometric checker are included; the large vector recurrence check was not rerun for this edition. No new formal verification or human peer review is claimed.

## Quick checks

From the root of the source repository, run:

```sh
python proof-material/verify-series.py
```

Expected output: O and I rational function and reduced denominator PASS. The separate full-vector verifier requires NumPy and is substantially more expensive.

Full instructions are in the proof archive README. When using the ZIP instead of the Git source tree, extract it and run the same scripts relative to its root, without the proof-material/ prefix.

# Reproduction and verification

Run python proof-material/verify-series.py using Python 3.10+. For the full geometric vector-certificate check, install NumPy in an isolated environment and run python proof-material/verify-width-four.py.

Both exact rational generating functions passed the scalar polynomial and reduced-denominator check. The original full-vector recurrence certificates and their independent geometric checker are included; the large vector recurrence check was not rerun for this edition. No new formal verification or human peer review is claimed.

Full instructions are in the proof archive README. The small checks can be run with python followed by the script name after extraction.

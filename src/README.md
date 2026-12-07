# src

`torso.py`: NumPy reimplementation of the capsule torso model (Eq. 1 to 6, Table 1 values) for the two-agent corridor. `run_one(width, seed=None, **overrides)` runs one corridor and returns pass or deadlock, travel time and peak rotation. The `rotation_rule` override selects `eq2` (Eq. 2 as printed) or `continuous` (arccos((c - 2r)/l)); `capsule=False` gives the disc control.

Sealed in results/freeze.json; do not edit. Tests: `environment/.venv/bin/python -m pytest -q tests` from the package folder.

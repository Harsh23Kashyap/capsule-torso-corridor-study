# Feasibility

- Tools: uv 0.11.31 (Homebrew), CPython 3.13.14 selected by uv, numpy 2.3.5, pytest 8.4.2. Lockfile: environment/uv.lock.
- Install commands used: `cd environment && uv lock && uv sync`.
- Inputs: author's version PDF, sha256 483551487c7887d6adf54d1e96c53416c81381c31751db57f2dbae3581c33ce6 (private, not redistributed). Author code Capsule_PBD at commit 245eb8de7b869954d88e5605a96ae7ff2e1aab2a, no license, read privately and not copied. No datasets.
- Preflight: `environment/.venv/bin/python -m pytest -q tests` gives 12 passed in 0.15 s. One simulation takes 0.02 to 0.11 s (results/baseline-dev-1/progress.jsonl); the registered cohort of 120 runs (40 pairs plus 40 disc runs) is expected to take under 15 s, so no heavy queue is needed for it.
- Disk: under 1 MB of results; the venv is 32 MB and excluded from release.

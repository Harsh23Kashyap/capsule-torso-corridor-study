# Torso rotation in a two-agent corridor

[Open the interactive study](https://harsh23kashyap.github.io/capsule-torso-corridor-study/)

An independent study of Generalized, Dynamic Multi-Agent Torso Crowds; not affiliated with or endorsed by its authors. Built by Harsh Kashyap.

## What this is

A NumPy reimplementation of the two-agent corridor scenario from Talukdar and Weiss (2025), PACMCGIT 8(1), Article 4 (https://doi.org/10.1145/3728303). In the paper, each agent's torso is a capsule that rotates to fit through gaps where a disc of the same width would block. We rebuilt Eq. 1 to 6 with the Table 1 values, picked and declared values for the parameters the paper leaves out, and tested one thing.

## The question

Eq. 2 as printed sets the target rotation to arccos(c/(2r + l)). For clearances c between 2r and 2r + l, that target sits below the angle the capsule needs to fit. Does the continuous rule arccos((c - 2r)/l) let capsules pass where Eq. 2 as printed deadlocks?

## Finding

On a sealed cohort of 40 paired starts (seeds 1000 to 1009 by widths 6.0, 6.5, 7.0 and 7.5):

- Continuous rule: both capsules passed in 40 of 40 runs.
- Eq. 2 as printed (the control, one line different): passed in 7 of 40. It deadlocked in 10 of 10 runs at 6.0, 6.5 and 7.0 and in 3 of 10 at 7.5.
- Paired pass-rate difference 0.825 (Wald 95% interval 0.707 to 0.943). All 33 discordant pairs favour the continuous rule; one-sided exact McNemar p = 1.2e-10.
- Discs of radius l/2 + r deadlocked in 10 of 10 runs at every width, the paper's capsule versus disc ordering.
- Of the 33 Eq. 2 deadlocks, 33 peaked below the fit angle.

Main limit: the paper does not report tau0, alpha, the rotation cap, the sidestep speed or the corridor geometry, and we did not sweep our chosen values. The result holds for our declared setup. We read it as a difference in setup, not as an error in the paper. Full numbers and limits are in FINDINGS.md and CLAIMS.md.

## What was reproduced, extended and built

- Reproduced: the capsule versus disc ordering (Figure 8, Section 5.1) and the direction of the corridor sweep in Figure 12 bottom (rotation and travel time fall as width grows). Absolute values differ because several parameters are our choices.
- Extended and measured: the Eq. 2 versus continuous rule comparison above, run once on the sealed cohort.
- Built: a static site (website/) with the result, one measured chart and an inspector over 4 widths, 3 rules and 10 starts each, with a checked JSON export.

## Run it

Python (uv installed; no network after sync, no GPU, no credentials):

```
cd environment
uv sync --frozen
.venv/bin/python -m pytest -q ../tests
cd ..
environment/.venv/bin/python scripts/run_extension.py "$(mktemp -d)/run"
```

The runner checks the seal and needs the study toolkit two folders above this one (`../../toolkit`). Validators use only the Python standard library:

```
python3 -B validate/validate_extension.py extension-1 "$(mktemp -d)/v.json"
python3 -B validate/validate_extension.py rerun-1 "$(mktemp -d)/v.json"
cmp results/extension-1/progress.jsonl results/rerun-1/progress.jsonl
```

Site:

```
cd website
npm ci
npm run build
npm run check
npm run preview
```

## Evidence labels

- Extension result: actual local execution, checked by separately implemented local validation (20 of 20 checks, 10 of 10 planted corruptions rejected) and a clean rerun (120 of 120 rows identical).
- Protocol, runner, tests and lockfile: locally frozen (results/freeze.json).
- Site: locally QA checked (40 of 40 checks passed, 2 unverified in the last run). Deployment: awaiting deployment.
- Full 80-sample sweep, real-data overlay, sensitivity sweep over rotation cap and tau0: unrun.

## Limits

- Two homogeneous agents and one corridor geometry of our choosing.
- Start positions vary by plus or minus 0.2 in x and y over 10 seeds at 4 widths, not the paper's 80-sample sweep.
- It shows which rule reproduces the reported ordering here, not which rule the authors used, and says nothing about real pedestrians.
- Prior work on rotation rules was not searched.

## Licenses and credits

Our code is MIT (LICENSE). The paper is ACM copyright and is not redistributed. The authors' code has no license and nothing from it is included. See DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.

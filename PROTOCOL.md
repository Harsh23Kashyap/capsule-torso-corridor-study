# Protocol

## Status at registration

UNRUN; locally frozen on 2026-12-02 by `python3 -m prt seal`. No cohort run (seeds 1000 to 1009) has been executed. Development data seen before the seal is listed in results/exposure-ledger.md.

## Question

In the two-agent corridor of Talukdar and Weiss (2025, Figure 12 bottom), does the target-rotation formula decide whether capsules pass at widths below 8?

## Hypothesis

Eq. 2 as printed, arccos(c/(2r + l)), under-rotates for clearances between 2r and 2r + l, so capsules deadlock more often than with the continuous rule arccos((c - 2r)/l), which rotates to the angle at which the cross width fits the clearance.

## Data

None external. Simulated two-agent corridor in src/torso.py with Table 1 values and the declared choices in BASELINE_FIDELITY.md (section Ours).

## Evaluation cohort

Fixed now: seeds 1000 to 1009 crossed with widths 6.0, 6.5, 7.0 and 7.5, giving 40 paired runs. Each seed jitters both agents' start x and y by a uniform draw in -0.2 to 0.2 (numpy default_rng). The development slice (unperturbed start, and seeds 0 to 9) was used before the seal and is excluded.

## Methods

For each cohort pair, run the same start with rotation_rule "eq2" and "continuous"; all other parameters at DEFAULTS. Also run a disc of radius l/2 + r on each start as a secondary check. Runner: scripts/run_extension.py, which checks the seal, refuses an existing output directory and writes progress.jsonl and summary.json.

## Control

Eq. 2 as printed in the paper, on identical starts and parameters. This is the strongest equally informed control: it is the paper's own rule and differs from the treatment in one line.

## Primary endpoint

Paired pass-rate difference (continuous minus Eq. 2), where a pass means both agents reach their goals within 40 s. Numerical target: difference of at least 0.30 with the 95% interval lower bound above 0.

## Analysis plan

- Independent unit: one (seed, width) start; the two rules are paired on it. No clustering beyond the width; widths are reported separately as a secondary breakdown.
- Method: paired difference of proportions with a Wald 95% interval, and a one-sided exact McNemar test on discordant pairs. Simulations are deterministic given the seed, so seeds are the only source of variation.
- Sample size: on the development seeds the discordant fraction was 32 of 40 (results/power-check-dev.txt). With that fraction the interval half-width at n = 40 is about 0.12, below the 0.15 precision floor; n = 28 is the smallest n that clears it, and 40 keeps the 10 seeds by 4 widths design balanced. Minimum detectable difference at n = 40 for a one-sided exact McNemar at 0.05 with all discordant pairs in one direction is 5 discordant pairs (0.125).
- Discordant-pair floor: fewer than 10 discordant pairs of 40 is inconclusive.
- Tie: difference within plus or minus 0.10 with at least 10 discordant pairs.
- Mechanism check: of the Eq. 2 deadlocks, the share whose mean peak rotation is below the fit angle arccos((W/2 - 2r)/l). Supported needs at least 80%.

## Secondary measures

Travel time of passing runs by width and rule; peak rotation by width and rule; disc deadlock count per width; contact steps.

## Costs

120 simulations at 0.02 to 0.11 s each on a laptop CPU; expected under 15 s wall time. No downloads, no network, no GPU.

## Rerun tolerance

Simulations are deterministic. A clean rerun must reproduce every deadlock flag exactly and every travel time and peak rotation to within 1e-9.

## Failure handling

A crashed or partial run keeps its directory and log; a fix is written as AMENDMENT-1.md and run into a new directory (results/extension-2). Results are never edited.

## Validation scope

The result is limited to two homogeneous agents, our declared start geometry and the parameter values the paper does not report. It says which rotation rule reproduces the reported ordering in this reimplementation, not which rule the authors used, and nothing about real pedestrians.

## Unrun

- The sealed cohort: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_extension.py`
- The full 80-sample sweep of Figure 12 and the real-data overlay (data not released).
- Candidates 2 and 3 in IDEAS.md.

# Claims

Every sentence and number intended for the site or the email, with its evidence label and source. Machine-readable copy: claims.json.

## C1

On 40 paired starts, the continuous rotation rule let both capsules pass in 40 of 40 runs; Eq. 2 as printed let them pass in 7 of 40.

- Label: actual local execution
- Evidence: results/extension-1/summary.json#/continuous_only_pass, results/extension-1/summary.json#/eq2_only_pass, results/extension-1-validation.json#/recomputed/deadlocks_by_width
- Display values: 40, 40 of 40, 7 of 40

## C2

The paired pass-rate difference is 0.825 (Wald 95% interval 0.707 to 0.943); all 33 discordant pairs favour the continuous rule, one-sided exact McNemar p = 1.2e-10.

- Label: actual local execution
- Evidence: results/extension-1/summary.json#/pass_rate_difference, results/extension-1/summary.json#/ci95, results/extension-1/summary.json#/discordant, results/extension-1/summary.json#/mcnemar_exact_p_one_sided
- Display values: 0.825, 95%, 0.707, 0.943, 33, 1.2e-10

## C3

The registered target was a difference of at least 0.30 with the interval lower bound above 0 and at least 10 discordant pairs; both were met.

- Label: locally frozen
- Evidence: PROTOCOL.md#Primary endpoint, PROTOCOL.md#Analysis plan, results/extension-1/summary.json#/ci95
- Display values: 0.30, 0, 10

## C4

Eq. 2 deadlocked in 10 of 10 runs at widths 6.0, 6.5 and 7.0 and in 3 of 10 at width 7.5; the continuous rule deadlocked in 0 of 10 at every width.

- Label: actual local execution
- Evidence: results/extension-1-validation.json#/recomputed/deadlocks_by_width
- Display values: 10 of 10, 6.0, 6.5, 7.0, 3 of 10, 7.5, 0 of 10

## C5

Discs of radius l/2 + r deadlocked in 10 of 10 runs at every width, matching the paper's capsule versus disc ordering.

- Label: actual local execution
- Evidence: results/extension-1-validation.json#/recomputed/deadlocks_by_width
- Display values: 10 of 10, 2

## C6

Of the 33 Eq. 2 deadlocks, 33 (100%) had a mean peak rotation below the fit angle; the registered bar was 80%.

- Label: actual local execution
- Evidence: results/extension-1/summary.json#/mechanism_eq2_deadlocks_under_fit_angle, PROTOCOL.md#Analysis plan
- Display values: 33, 100%, 80%

## C7

Mean peak rotation under Eq. 2 was 52.7, 45.2, 36.6 and 26.9 degrees at widths 6.0 to 7.5; under the continuous rule it was 70.2, 60.0, 48.7 and 35.5 degrees.

- Label: actual local execution
- Evidence: results/extension-1/progress.jsonl
- Display values: 52.7, 45.2, 36.6, 26.9, 6.0, 7.5, 70.2, 60.0, 48.7, 35.5

## C8

Mean travel time of passing runs under the continuous rule was 14.32, 13.84, 13.43 and 13.07 s at widths 6.0 to 7.5; under Eq. 2 only width 7.5 had passing runs, at 13.76 s over 7 runs.

- Label: actual local execution
- Evidence: results/extension-1/progress.jsonl
- Display values: 14.32, 13.84, 13.43, 13.07, 6.0, 7.5, 13.76, 7

## C9

An independent validator passed 20 of 20 checks and rejected 10 of 10 planted corruptions.

- Label: separately implemented local validation
- Evidence: results/extension-1-validation.json#/checks, results/extension-1-validation.json#/corruption_tests
- Display values: 20 of 20, 10 of 10

## C10

A clean rerun reproduced 120 of 120 rows byte for byte.

- Label: clean rerun
- Evidence: results/rerun.json#/rows_compared, results/rerun.json#/byte_identical_progress_jsonl
- Display values: 120 of 120

## C11

With Eq. 2 as printed, the development baseline deadlocked at widths 6.0, 6.5 and 7.0 (3 of 7 widths), failing our capsule versus disc tolerance item.

- Label: actual local execution
- Evidence: results/baseline-dev-1, BASELINE_FIDELITY.md#Verdict
- Display values: 6.0, 6.5, 7.0, 3 of 7

## C12

This is a difference in setup: the authors' code uses a different rotation formula and the paper leaves out tau0, alpha, the rotation cap, the sidestep speed and the corridor geometry.

- Label: actual local execution
- Evidence: BASELINE_FIDELITY.md#Ours, GAP.md#Weakness
- Display values: none

## C13

Unrun: the full 80-sample sweep of Figure 12, the real-data overlay, and a sensitivity sweep over the rotation cap and tau0.

- Label: unrun
- Evidence: PROTOCOL.md#Unrun
- Display values: 80, 12

# Findings

Paper: Talukdar and Weiss (2025), Generalized, Dynamic Multi-Agent Torso Crowds, PACMCGIT. Setting: two capsule agents passing in a corridor (Figure 12 bottom), in our own NumPy reimplementation of Eq. 1 to 6 with Table 1 values and declared choices for the values the paper leaves out.

## Primary result

On the sealed cohort of 40 paired starts (seeds 1000 to 1009 by widths 6.0, 6.5, 7.0 and 7.5), the continuous rotation rule arccos((c - 2r)/l) let both capsules pass in 40 of 40 runs. Eq. 2 as printed, arccos(c/(2r + l)), let them pass in 7 of 40. The paired pass-rate difference is 0.825 (Wald 95% interval 0.707 to 0.943). All 33 discordant pairs favour the continuous rule; the one-sided exact McNemar p is 1.2e-10. The registered target was a difference of at least 0.30 with the lower bound above 0, and at least 10 discordant pairs. The run met both.

Evidence label: actual local execution, checked by separately implemented local validation (20 of 20 checks, 10 of 10 planted corruptions rejected) and a clean rerun (120 of 120 rows identical).

## Control beside it

The control is Eq. 2 exactly as printed, on the same starts and parameters. It differs from the treatment in one line. By width, Eq. 2 deadlocked in 10 of 10 runs at 6.0, 6.5 and 7.0, and in 3 of 10 at 7.5. The continuous rule deadlocked in 0 of 10 at every width. Discs of radius l/2 + r, the secondary check, deadlocked in 10 of 10 at every width, which matches the paper's capsule versus disc ordering (Figure 8, Section 5.1).

## Mechanism

Of the 33 Eq. 2 deadlocks, 33 (100%) had a mean peak rotation below the fit angle arccos((W/2 - 2r)/l), the angle at which the capsule's cross width fits its half of the corridor. The registered bar was 80%. Mean peak rotation under Eq. 2 was 52.7, 45.2, 36.6 and 26.9 degrees at widths 6.0 to 7.5; under the continuous rule it was 70.2, 60.0, 48.7 and 35.5 degrees.

## Secondary measures

Mean travel time of passing runs under the continuous rule was 14.32, 13.84, 13.43 and 13.07 s at widths 6.0 to 7.5 (10 of 10 passing at each width). Under Eq. 2 only width 7.5 had passing runs: 13.76 s over 7 runs. The paper's plot shows about 13.4 s at width 6 and about 85 degrees of rotation; our absolute values differ because start distance, rotation cap and several parameters are our choices, so only the ordering is compared.

## How this relates to the paper

The paper reports that capsules rotate and pass where discs deadlock. In our setup, Eq. 2 as printed does not reproduce that at widths 6.0 to 7.0, and the continuous rule does. We read this as a difference in setup. The authors' released code uses a different, per-scenario rotation formula, and the paper leaves out tau0, alpha, the rotation cap, the sidestep speed and the corridor geometry. The result shows that the rule as printed, under our declared values, under-rotates for clearances between 2r and 2r + l.

## What failed

- Baseline attempt 1, with Eq. 2 as printed, failed tolerance item 3: capsules deadlocked at widths 6.0, 6.5 and 7.0 (3 of 7 development widths). This failure led to the hypothesis. Attempt 2 with the continuous rule passed all 3 items. Both runs came before the seal and are listed in results/exposure-ledger.md.
- No cohort run crashed and no amendment was needed.

## Limits

- Two homogeneous agents, one corridor geometry we chose, and our values for parameters the paper does not report. A different rotation cap or start distance could change which widths deadlock.
- The cohort varies only the start position (uniform jitter of plus or minus 0.2 in x and y), over 10 seeds at 4 widths. It is not the paper's 80-sample sweep.
- It says which rule reproduces the reported ordering in this reimplementation, not which rule the authors used, and nothing about real pedestrians.
- Prior work on rotation rules was not searched (quick depth).

## Unrun

- The full 80-sample sweep of Figure 12 and the real-data overlay (the data is not released).
- The other two candidate ideas in IDEAS.md.
- A sensitivity sweep over the rotation cap and tau0, which would show how far the Eq. 2 deadlocks depend on our chosen values.

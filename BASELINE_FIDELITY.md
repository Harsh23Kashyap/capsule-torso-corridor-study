# Baseline fidelity

Written 2026-12-02 before any baseline run. Evidence label for the baseline: actual local execution of a separate NumPy reimplementation (the authors release code without a license and no outputs, logs or checkpoints, so no released-output replay is possible).

## Reported

- Figure 12 bottom (page 13 of the author's version): two agents start at opposite ends of a corridor; 80 virtual samples; travel time and rotation angle plotted against corridor width 6 to 10. Read from the plot (approximate, no table): travel time about 13.4 at width 6 falling to about 12.5 at widths 8 to 10; rotation about 85 degrees at width 6 falling to 0 at about width 8 and above.
- Figure 8 and Section 5.1: discs of radius l/2 + r deadlock in a narrow two-agent pass where capsules rotate and pass.

## Ours

Setting differences, all declared before running:

- Reimplementation of Eq. 1 to 6 in NumPy (src/torso.py), not the authors' JavaScript. Eq. 2 is used for the target rotation; the author code uses a different, scenario-tuned formula (noted in the reading).
- Geometry the paper does not state: agents start at x = -5 and x = +5 in their own lane centre (y = +W/4 and -W/4) and walk 10 units to the mirrored point; walls at y = +W/2 and -W/2.
- Values the paper does not give: sidestep speed 0.6, alpha 0.3, tau0 3 s, long-range horizon 5 s, personal-space distance 0.1, rotation cap r_f 2 degrees per step, deadlock if no arrival within 40 s. Personal-space stiffness is the midpoint 0.025 of the stated range 0.005 to 0.045.
- Eq. 1 as printed gives the sidestep speed at theta 0; we follow the text (forward speed at theta 0, sidestep speed at pi/2), linear in between.
- Travel time is the mean of the two agents' arrival times; rotation is the mean of the two agents' peak torso rotation.
- Development slice: widths 6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 10.0, the unperturbed start (no seed), capsule and disc. Not the 80 samples.

## Tolerance

Fixed before running. The baseline reproduces the paper if all of these hold on the development slice:

1. Ordering of rotation: peak rotation is non-increasing in width (allowing 2 degrees of noise between neighbours), above 30 degrees at width 6, and below 5 degrees at width 9 and 10.
2. Ordering of travel time: travel time at width 6 exceeds travel time at width 10, and travel time at width 10 is within 12.5 plus or minus 1.5 s (our 10-unit path at speed 0.8 is a declared choice, so only the order of magnitude is checked).
3. Capsule versus disc: discs deadlock at width 6 and 7 while capsules arrive at every width.

The absolute values (85 degrees, 13.4 s) are not a tolerance target because the start distance, rotation formula and missing parameters are our choices.

## Verdict

Filled 2026-12-02 after two development runs (logs: results/baseline-dev-1/, results/baseline-dev-2-continuous/).

Attempt 1, Eq. 2 as printed (target rotation arccos(c/(2r+l))):

| Width | Capsule peak rotation (deg) | Capsule travel time (s) | Disc |
|---|---|---|---|
| 6.0 | 52.5 | deadlock | deadlock |
| 6.5 | 45.0 | deadlock | deadlock |
| 7.0 | 36.3 | deadlock | deadlock |
| 7.5 | 25.6 | 13.41 | deadlock |
| 8.0 | 0.0 | 12.54 | 12.54 |
| 9.0 | 0.0 | 12.54 | 12.54 |
| 10.0 | 0.0 | 12.54 | 12.54 |

Items 1 and 2 hold; item 3 fails: capsules deadlock at widths 6.0, 6.5 and 7.0 (3 of 7 widths). The peak rotation in each of those runs stays below the angle at which the capsule's cross width 2r + l cos(theta) fits half the corridor (60.0, 51.3 and 41.4 degrees). Eq. 2 jumps from arccos(0.5) = 60 degrees to 90 degrees at c = 2r, so for any clearance between 2r and 2r + l it asks for less rotation than the fit needs.

Attempt 2, continuous rule arccos((c - 2r)/l), which keeps Eq. 2's two end cases and is continuous between them:

| Width | Capsule peak rotation (deg) | Capsule travel time (s) | Disc |
|---|---|---|---|
| 6.0 | 69.8 | 14.31 | deadlock |
| 6.5 | 59.4 | 13.80 | deadlock |
| 7.0 | 47.8 | 13.41 | deadlock |
| 7.5 | 33.3 | 13.02 | deadlock |
| 8.0 | 0.0 | 12.54 | 12.54 |
| 9.0 | 0.0 | 12.54 | 12.54 |
| 10.0 | 0.0 | 12.54 | 12.54 |

All three tolerance items hold: rotation falls from 69.8 degrees at width 6 to 0 at width 8 and above, travel time falls from 14.31 s to 12.54 s, and discs deadlock at all 4 widths below 8 while capsules arrive at all 7 widths. Shape matches Figure 12 bottom (rotation onset near width 8); our peak at width 6 is 69.8 degrees against about 85 read from the plot, and our travel time span is 1.77 s against about 0.9 s.

Decision: the reported ordering reproduces only with the continuous rule. The author code also does not use Eq. 2 as printed (reading notes), so which formula produced Figure 12 is unknown. The protocol tests the two rules against each other on a fresh seeded cohort; this is a development finding on 7 unperturbed runs, not a result.

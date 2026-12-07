# Ideas

## Candidates

1. Rotation rule: compare Eq. 2 as printed with the continuous rule arccos((c - 2r)/l) on a seeded two-agent corridor cohort. Mechanism: under-rotation leaves the cross width wider than the gap. Cost: 80 runs of about 0.03 s.
2. Rotation cap r_f: sweep the per-step rotation cap and test whether travel time at width 6.5 rises once the cap is too small to finish the turn within the look-ahead distance l + 2r. Mechanism: rotation must finish before contact.
3. Disc radius choice: compare discs of radius r (torso depth) with radius l/2 + r to separate shape from size in the deadlock claim.

## Novelty check

Not searched (quick depth). Closest paper met in the reading: the source paper itself (Talukdar and Weiss 2025, https://doi.org/10.1145/3728303), whose Section 3.2 gives Eq. 2 and whose Figure 12 is the reproduced result; it does not compare rotation rules. Stuvel et al. 2017 is cited there as the torso-aware comparison and was not read.

## Chosen hypothesis

Candidate 1. Hypothesis: Eq. 2 as printed under-rotates for clearances between 2r and 2r + l, so two capsules deadlock in corridors of width 6 to 7.5 where the continuous rule, which rotates exactly to the fit angle, lets them pass. Told-apart outcomes:

- Supported: continuous-only passes outnumber Eq. 2-only passes, the paired pass-rate difference has a 95% interval above 0, and at least 80% of Eq. 2 deadlocks have peak rotation below the fit angle arccos((W/2 - 2r)/l).
- Tie: fewer than 10 discordant pairs of 40.
- Refuted: the interval includes or lies below 0 with at least 10 discordant pairs, or fewer than 80% of Eq. 2 deadlocks are under-rotated.

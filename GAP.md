# Gap

## Demonstrated

Talukdar and Weiss (2025) model each pedestrian as a 2D capsule and add a rotation planner (Section 3.2, Eq. 2) that turns the torso when the clearance ahead is less than the capsule's width l + 2r. In simulated scenarios only, they show capsules rotate and pass where discs of radius l/2 + r deadlock (Figure 8, Section 5.1), and that in a two-agent corridor sweep of 80 samples, rotation rises from 0 near width 8 to about 85 degrees at width 6 while travel time rises from about 12.5 to 13.4 (Figure 12 bottom, read from the plot). Assumptions: homogeneous agents, timestep 0.03 s, parameters in Table 1, and several values not reported (tau0, alpha, rotation cap, sidestep speed, corridor geometry).

## Reproducible here

The two-agent corridor sweep and the capsule versus disc pass, in a NumPy reimplementation (src/torso.py) that runs one simulation in about 0.03 s on a laptop CPU. The real-world overlay (Yamamoto et al. 2019 data) is not released and is out of scope. The timing claims (frames per second against other methods) are out of scope.

## Weakness

Eq. 2 as printed sets the target rotation to arccos(c/(2r + l)) for 2r < c < 2r + l and to 90 degrees at c <= 2r. It is discontinuous at c = 2r (60 degrees just above, 90 at it) and, for any clearance in between, asks for less rotation than the angle at which the cross width 2r + l cos(theta) fits c. In our development runs with Eq. 2 as printed, two capsules deadlocked at widths 6.0, 6.5 and 7.0 (3 of 7 widths), with peak rotation below the fit angle in each. The authors' code uses yet another formula with per-scenario rotation rates, so the paper does not let a reader tell which rule produced Figure 12.

## Prior work

Not searched (quick depth). The paper itself does not discuss Eq. 2's discontinuity or compare rotation rules. The closest work met in the reading is the shoulder-rotation and torso-shape line the paper cites (Stuvel et al. 2017, the method it reports being at least 6 times faster than), which uses a different collision model and was not read.

## Outcomes

- Useful: on a fresh seeded cohort the continuous rule arccos((c - 2r)/l) passes where Eq. 2 deadlocks, with the Eq. 2 deadlocks showing under-rotation (peak below the fit angle). That pins the reported ordering on a stated rule.
- Tie: both rules pass or both deadlock in the same runs (fewer than 10 discordant pairs of 40), meaning the dev-slice difference came from the unperturbed start.
- Failure: the continuous rule deadlocks as often as Eq. 2, or Eq. 2 deadlocks happen at peak rotation above the fit angle, meaning under-rotation is not the cause.

# Substance

## What an expert learns

In a NumPy reimplementation of the two-agent corridor, Eq. 2 as printed, arccos(c/(2r + l)), asks for less torso rotation than the capsule needs to fit for clearances between 2r and 2r + l, and capsules then deadlock in 33 of 40 seeded starts at widths 6.0 to 7.5, while the continuous rule arccos((c - 2r)/l) passes in 40 of 40.

## Strongest objection

The deadlocks may come from our own values rather than from Eq. 2. The paper does not report tau0, alpha, the rotation cap (we used 2 degrees per step), the sidestep speed or the corridor start geometry, and the authors' code uses a different per-scenario rotation formula. A faster rotation cap or longer approach could let Eq. 2 recover through repeated contact. We did not run a sensitivity sweep over these values, so the result holds for our declared setup only. The geometric argument (Eq. 2's target sits below the fit angle at every clearance in that band, and 33 of 33 deadlocks peaked below it) does not depend on those values, but whether the shortfall turns into a deadlock does.

## Auditor verdict

Accept. All 13 claims in claims.json trace to their evidence: the JSON pointers resolve, the Markdown anchors exist, and C7, C8 and C11 were recomputed by the auditor from the raw rows (results/extension-1/progress.jsonl, 120 rows; results/baseline-dev-1/progress.jsonl, 14 rows) and match. The result is narrow, as the strongest objection says: it holds for the declared rotation cap, tau0 and geometry only, and the sensitivity sweep is listed as unrun. It is not thin: the primary endpoint was registered before the run, the control behaves as the paper reports, an independent validator and a byte-identical rerun back it.

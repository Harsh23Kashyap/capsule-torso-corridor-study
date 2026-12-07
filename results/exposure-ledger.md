# Exposure ledger

Every look at outcome data before the seal, in order.

| When | What was run | Data seen | Purpose |
|---|---|---|---|
| 2026-12-02 | scripts/run_baseline.py results/baseline-dev-1 (Eq. 2 as printed) | 14 development runs, unperturbed start, widths 6 to 10, capsule and disc | baseline fidelity attempt 1 |
| 2026-12-02 | scripts/run_baseline.py results/baseline-dev-2-continuous continuous | 7 capsule and 7 disc development runs, same slice | baseline fidelity attempt 2 with the continuous rotation rule, added after attempt 1 failed tolerance item 3 |
| 2026-12-02 | inline power check, output in results/power-check-dev.txt | seeds 0 to 9 at widths 6.0, 6.5, 7.0, 7.5, both rules (40 pairs) | discriminating-power check; seeds 1000 to 1009 (the cohort) were never run before the seal |

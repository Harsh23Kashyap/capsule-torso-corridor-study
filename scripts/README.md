# scripts

- `run_baseline.py <out_dir>`: development-slice baseline (Figure 12 bottom ordering, capsule versus disc). Used before the seal; outputs in results/baseline-dev-1 and results/baseline-dev-2-continuous.
- `run_extension.py [out_dir]`: sealed cohort runner (seeds 1000 to 1009, widths 6.0 to 7.5, three rules). Checks the seal first and needs the toolkit at `../../toolkit`. Writes progress.jsonl and summary.json.
- `receipt_call.py [run_name]`: runs the sealed runner once and keeps a gzip receipt in results/receipts/.

Run with `environment/.venv/bin/python scripts/run_extension.py "$(mktemp -d)/run"` from the package folder.

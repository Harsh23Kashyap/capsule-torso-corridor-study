# validate

`validate_extension.py [run_name] [out_json]`: independent validator. Reads only raw outputs (progress.jsonl, summary.json, the receipt, freeze.json) and PROTOCOL.md values; imports nothing from src/ or scripts/ and needs only the Python standard library. Recomputes the primary endpoint, interval, McNemar p, mechanism check and per-width deadlocks, then plants 10 corruptions and checks each is rejected.

```
python3 -B validate/validate_extension.py extension-1 "$(mktemp -d)/v.json"
```

Expected: `passed=True checks=20/20 corruptions_rejected=10/10` (18 of 18 checks for rerun-1, which has no receipt).

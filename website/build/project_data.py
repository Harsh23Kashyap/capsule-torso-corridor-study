"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


RULES = ("eq2", "continuous", "disc")


def widths_table(claims):
    """Per corridor width and rule: runs, deadlocks, mean peak rotation, mean travel time of passing runs, outcome per start (by seed)."""
    rows = [json.loads(line) for line in open(os.path.join(PKG, "results", "extension-1", "progress.jsonl"))]
    shown = {v for c in claims for v in c["display_values"]}
    table = []
    for width in sorted({r["width"] for r in rows}):
        entry = {"width": f"{width:.1f}", "rules": {}}
        for rule in RULES:
            runs = sorted((r for r in rows if r["width"] == width and r["rotation_rule"] == rule), key=lambda r: r["seed"])
            passed = [r["travel_time"] for r in runs if not r["deadlock"]]
            rot = sum(r["peak_rotation_deg"] for r in runs) / len(runs)
            cell = {
                "runs": len(runs),
                "deadlocks": sum(r["deadlock"] for r in runs),
                "mean_peak_rotation_deg": f"{rot:.1f}" if rule != "disc" else None,
                "mean_travel_time_s": f"{sum(passed) / len(passed):.2f}" if passed else None,
                "outcomes": ["deadlock" if r["deadlock"] else "pass" for r in runs],
            }
            for v in (cell["mean_peak_rotation_deg"], cell["mean_travel_time_s"]):
                assert v is None or v in shown, f"{v} at width {width} {rule} is not a claim display value"
            entry["rules"][rule] = cell
        table.append(entry)
    return table


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values")} for c in claims]}
    data["widths"] = widths_table(claims)
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()

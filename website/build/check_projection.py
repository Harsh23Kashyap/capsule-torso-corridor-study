"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    rows = [json.loads(line) for line in open(os.path.join(PKG, "results", "extension-1", "progress.jsonl"))]
    for entry in data["widths"]:
        for rule, cell in entry["rules"].items():
            runs = sorted((r for r in rows if f"{r['width']:.1f}" == entry["width"] and r["rotation_rule"] == rule), key=lambda r: r["seed"])
            passed = [r["travel_time"] for r in runs if not r["deadlock"]]
            expect = {
                "runs": len(runs),
                "deadlocks": sum(r["deadlock"] for r in runs),
                "mean_peak_rotation_deg": f"{sum(r['peak_rotation_deg'] for r in runs) / len(runs):.1f}" if rule != "disc" else None,
                "mean_travel_time_s": f"{sum(passed) / len(passed):.2f}" if passed else None,
                "outcomes": ["deadlock" if r["deadlock"] else "pass" for r in runs],
            }
            for key, value in expect.items():
                if cell.get(key) != value:
                    problems.append(f"width {entry['width']} {rule} {key}: {cell.get(key)} != {value}")
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("data_sha256 does not match the data")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

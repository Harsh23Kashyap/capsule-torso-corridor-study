"""Development-slice baseline: Figure 12 bottom ordering and the capsule versus disc pass."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.torso import run_one  # noqa: E402

WIDTHS = [6.0, 6.5, 7.0, 7.5, 8.0, 9.0, 10.0]


def main(out_dir, rule="eq2"):
    os.makedirs(out_dir, exist_ok=False)
    rows = []
    with open(os.path.join(out_dir, "progress.jsonl"), "x") as log:
        for capsule in (True, False):
            for w in WIDTHS:
                t0 = time.time()
                row = run_one(w, capsule=capsule, rotation_rule=rule)
                row["seconds"] = round(time.time() - t0, 3)
                rows.append(row)
                log.write(json.dumps(row) + "\n")
                log.flush()
    with open(os.path.join(out_dir, "baseline.json"), "x") as f:
        json.dump(rows, f, indent=1)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:3])

"""Sealed evaluation: Eq. 2 as printed versus the continuous rotation rule on the registered cohort."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, PKG)
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))
from prt.integrity import check_seal, open_new  # noqa: E402
from src.torso import run_one  # noqa: E402

COHORT_SEEDS = range(1000, 1010)
COHORT_WIDTHS = [6.0, 6.5, 7.0, 7.5]
RULES = ("eq2", "continuous")


def fit_angle_deg(width, r=1.0, l=2.0):
    return math.degrees(math.acos(min(1.0, max(0.0, (width / 2 - 2 * r) / l))))


def summarise(rows):
    pairs = {}
    for row in rows:
        pairs.setdefault((row["seed"], row["width"]), {})[row["rotation_rule"]] = row
    n = len(pairs)
    a = sum(1 for p in pairs.values() if not p["continuous"]["deadlock"] and p["eq2"]["deadlock"])
    b = sum(1 for p in pairs.values() if p["continuous"]["deadlock"] and not p["eq2"]["deadlock"])
    diff = (a - b) / n
    var = ((a + b) / n - diff ** 2) / n
    half = 1.96 * math.sqrt(max(var, 0.0))
    eq2_dead = [p["eq2"] for p in pairs.values() if p["eq2"]["deadlock"]]
    under = sum(1 for r in eq2_dead if r["peak_rotation_deg"] < fit_angle_deg(r["width"]))
    return {
        "pairs": n, "continuous_only_pass": a, "eq2_only_pass": b, "discordant": a + b,
        "pass_rate_difference": diff, "ci95": [diff - half, diff + half],
        "mcnemar_exact_p_one_sided": sum(math.comb(a + b, k) for k in range(a, a + b + 1)) / 2 ** (a + b) if a + b else None,
        "mechanism_eq2_deadlocks_under_fit_angle": [under, len(eq2_dead)],
    }


def main(out_dir):
    problems = check_seal(PKG)
    if problems:
        sys.exit(f"seal check failed: {problems}")
    if os.path.exists(out_dir):
        sys.exit(f"refusing to overwrite {out_dir}")
    rows = []
    with open_new(os.path.join(out_dir, "progress.jsonl")) as log:
        for seed in COHORT_SEEDS:
            for w in COHORT_WIDTHS:
                for rule in RULES:
                    row = run_one(w, seed=seed, rotation_rule=rule)
                    rows.append(row)
                    log.write(json.dumps(row) + "\n")
                for rule in RULES[:1]:
                    disc = run_one(w, seed=seed, capsule=False)
                    disc["rotation_rule"] = "disc"
                    log.write(json.dumps(disc) + "\n")
    with open_new(os.path.join(out_dir, "summary.json")) as f:
        json.dump(summarise(rows), f, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(PKG, "results", "extension-1"))

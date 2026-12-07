"""Independent validator for the sealed extension run.

Reads only raw outputs (progress.jsonl, summary.json, the receipt, freeze.json) and
PROTOCOL.md definitions. Imports nothing from src/ or scripts/.

Usage: python3 validate/validate_extension.py [run_dir_name] [out_json]
"""
import copy
import gzip
import hashlib
import json
import math
import os
import random
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# From PROTOCOL.md (cohort, primary endpoint, mechanism check) and Table 1 of the paper.
SEEDS = list(range(1000, 1010))
WIDTHS = [6.0, 6.5, 7.0, 7.5]
ORDER = ("eq2", "continuous", "disc")
R, L = 1.0, 2.0          # capsule radius and length, Table 1
DT = 0.03                # timestep, Table 1
# Observed values sit on a 0.015 s grid, consistent with a mean of two agents' arrival
# times (each a whole number of 0.03 s steps). Inferred from the raw rows, not from code.
GRID = DT / 2
HORIZON = 40.0           # deadlock if no arrival within 40 s, PROTOCOL.md
CI_Z = 1.96


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fit_angle_deg(width):
    c = (width / 2 - 2 * R) / L
    return math.degrees(math.acos(min(1.0, max(0.0, c))))


def recompute(rows):
    pairs = {}
    for row in rows:
        pairs.setdefault((row["seed"], row["width"]), {})[row["rotation_rule"]] = row
    n = len(pairs)
    a = sum(1 for p in pairs.values() if p["eq2"]["deadlock"] and not p["continuous"]["deadlock"])
    b = sum(1 for p in pairs.values() if p["continuous"]["deadlock"] and not p["eq2"]["deadlock"])
    diff = (a - b) / n
    var = ((a + b) / n - diff ** 2) / n
    half = CI_Z * math.sqrt(max(var, 0.0))
    k = a + b
    p = sum(math.comb(k, i) for i in range(a, k + 1)) / 2 ** k if k else None
    eq2_dead = [p_["eq2"] for p_ in pairs.values() if p_["eq2"]["deadlock"]]
    under = sum(1 for r in eq2_dead if r["peak_rotation_deg"] < fit_angle_deg(r["width"]))
    by_width = {}
    for w in WIDTHS:
        by_width[str(w)] = {rule: sum(1 for (s, ww), p_ in pairs.items() if ww == w and p_[rule]["deadlock"])
                            for rule in ORDER}
    return {
        "pairs": n, "continuous_only_pass": a, "eq2_only_pass": b, "discordant": k,
        "pass_rate_difference": diff, "ci95": [diff - half, diff + half],
        "mcnemar_exact_p_one_sided": p,
        "mechanism_eq2_deadlocks_under_fit_angle": [under, len(eq2_dead)],
        "deadlocks_by_width": by_width,
    }


def check_rows(rows, summary):
    """Return a list of (name, ok, detail). Any False means the run is rejected."""
    out = []
    expected = [(s, w, rule) for s in SEEDS for w in WIDTHS for rule in ORDER]
    got = [(r.get("seed"), r.get("width"), r.get("rotation_rule")) for r in rows]
    out.append(("row count is 10 seeds x 4 widths x 3 rules = 120", len(rows) == 120, f"{len(rows)} rows"))
    out.append(("rows follow cohort order (seed, width, eq2/continuous/disc)", got == expected,
                "first mismatch: " + str(next(((i, g, e) for i, (g, e) in enumerate(zip(got, expected)) if g != e), None))))
    out.append(("membership equals the registered cohort", sorted(map(str, got)) == sorted(map(str, expected)),
                f"{len(set(got))} unique keys"))
    bad_cap = [i for i, r in enumerate(rows) if r.get("capsule") != (r.get("rotation_rule") != "disc")]
    out.append(("capsule flag matches rule (disc rows are discs)", not bad_cap, f"bad rows {bad_cap[:5]}"))
    bad_dl = [i for i, r in enumerate(rows) if r["deadlock"] != (r["travel_time"] is None)]
    out.append(("deadlock iff travel_time is null", not bad_dl, f"bad rows {bad_dl[:5]}"))
    bad_t = [i for i, r in enumerate(rows) if r["travel_time"] is not None and
             (r["travel_time"] > HORIZON or abs(r["travel_time"] / GRID - round(r["travel_time"] / GRID)) > 1e-6)]
    out.append(("travel times are on the 0.015 s half-step grid and within 40 s", not bad_t, f"bad rows {bad_t[:5]}"))
    bad_disc = [i for i, r in enumerate(rows) if r["rotation_rule"] == "disc" and r["peak_rotation_deg"] != 0.0]
    out.append(("disc rows never rotate", not bad_disc, f"bad rows {bad_disc[:5]}"))
    bad_rot = [i for i, r in enumerate(rows) if not (0.0 <= r["peak_rotation_deg"] <= 90.0 + 1e-9)]
    out.append(("peak rotation within 0 to 90 degrees", not bad_rot, f"bad rows {bad_rot[:5]}"))
    bad_cs = [i for i, r in enumerate(rows) if not (isinstance(r["contact_steps"], int) and
              0 <= r["contact_steps"] <= round(HORIZON / DT) + 1)]
    out.append(("contact steps are integers within the step horizon", not bad_cs, f"bad rows {bad_cs[:5]}"))
    try:
        rec = recompute(rows)
    except (KeyError, ZeroDivisionError) as e:
        out.append(("recompute primary endpoint", False, f"pairing broken: {e!r}"))
        return out, None
    for key in ("pairs", "continuous_only_pass", "eq2_only_pass", "discordant", "mechanism_eq2_deadlocks_under_fit_angle"):
        out.append((f"summary.{key} equals recomputed", summary.get(key) == rec[key], f"{summary.get(key)} vs {rec[key]}"))
    for key in ("pass_rate_difference", "mcnemar_exact_p_one_sided"):
        s, r = summary.get(key), rec[key]
        ok = s is not None and r is not None and math.isclose(s, r, rel_tol=1e-12, abs_tol=1e-15)
        out.append((f"summary.{key} equals recomputed", ok, f"{s} vs {r}"))
    ok = all(math.isclose(x, y, rel_tol=1e-12) for x, y in zip(summary.get("ci95", []), rec["ci95"]))
    out.append(("summary.ci95 equals recomputed", ok and len(summary.get("ci95", [])) == 2, f"{summary.get('ci95')} vs {rec['ci95']}"))
    return out, rec


def corruptions(rows):
    rng = random.Random(0)
    tests = []
    r = copy.deepcopy(rows); i, j = 3, 4; r[i], r[j] = r[j], r[i]
    tests.append(("reorder: swap rows 3 and 4", r))
    r = copy.deepcopy(rows); rng.shuffle(r)
    tests.append(("reorder: shuffle all rows", r))
    r = copy.deepcopy(rows)
    k = next(n for n, x in enumerate(r) if x["rotation_rule"] == "eq2" and x["deadlock"])
    r[k]["deadlock"] = False; r[k]["travel_time"] = 14.22
    tests.append(("score change: one eq2 deadlock turned into a pass", r))
    r = copy.deepcopy(rows)
    k = next(n for n, x in enumerate(r) if x["travel_time"] is not None)
    r[k]["travel_time"] += 0.5
    tests.append(("score change: one travel time plus 0.5 s", r))
    r = copy.deepcopy(rows)
    k = next(n for n, x in enumerate(r) if x["rotation_rule"] == "disc")
    r[k]["peak_rotation_deg"] = 12.0
    tests.append(("score change: disc peak rotation set to 12 degrees", r))
    r = copy.deepcopy(rows); del r[0:3]
    tests.append(("membership change: drop one (seed, width) triple", r))
    r = copy.deepcopy(rows)
    for x in r[0:3]:
        x["seed"] = 5
    tests.append(("membership change: one triple relabelled to dev seed 5", r))
    r = copy.deepcopy(rows); r.append(copy.deepcopy(r[-1]))
    tests.append(("membership change: duplicate last row", r))
    r = copy.deepcopy(rows)
    r[0]["rotation_rule"], r[1]["rotation_rule"] = r[1]["rotation_rule"], r[0]["rotation_rule"]
    tests.append(("label flip: swap eq2 and continuous labels in pair 0", r))
    r = copy.deepcopy(rows); r[2]["capsule"] = True
    tests.append(("label flip: disc row marked capsule", r))
    return tests


def main():
    run = sys.argv[1] if len(sys.argv) > 1 else "extension-1"
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(PKG, "results", f"{run}-validation.json")
    prog = os.path.join(PKG, "results", run, "progress.jsonl")
    summ = os.path.join(PKG, "results", run, "summary.json")
    rows = [json.loads(line) for line in open(prog) if line.strip()]
    summary = json.load(open(summ))
    checks, rec = check_rows(rows, summary)

    freeze = json.load(open(os.path.join(PKG, "results", "freeze.json")))
    drift = [p for p, h in freeze["files"].items() if sha256(os.path.join(PKG, p)) != h]
    checks.append(("sealed files match freeze.json hashes", not drift, f"{len(freeze['files'])} files, drifted {drift}"))
    inputs = {f"results/{run}/progress.jsonl": sha256(prog), f"results/{run}/summary.json": sha256(summ),
              "results/freeze.json": sha256(os.path.join(PKG, "results", "freeze.json")),
              "PROTOCOL.md": sha256(os.path.join(PKG, "PROTOCOL.md"))}
    rpath = os.path.join(PKG, "results", "receipts", f"{run}.json.gz")
    if os.path.exists(rpath):
        receipt = json.load(gzip.open(rpath))
        inputs[f"results/receipts/{run}.json.gz"] = sha256(rpath)
        rin = {os.path.relpath(k, PKG): v for k, v in receipt.get("input_sha256", {}).items()}
        mism = [k for k, v in rin.items() if freeze["files"].get(k) != v]
        checks.append(("receipt input hashes match the seal", bool(rin) and not mism, f"{len(rin)} inputs, mismatched {mism}"))
        checks.append(("receipt exit code 0, not timed out", receipt.get("returncode") == 0 and not receipt.get("timed_out"),
                       f"returncode {receipt.get('returncode')}"))

    ctests = []
    for name, bad in corruptions(rows):
        c, _ = check_rows(bad, summary)
        ctests.append({"name": name, "rejected": not all(ok for _, ok, _ in c),
                       "caught_by": [n for n, ok, _ in c if not ok][:3]})

    passed = all(ok for _, ok, _ in checks) and all(t["rejected"] for t in ctests)
    record = {
        "validator": "validate/validate_extension.py",
        "inputs": inputs,
        "passed": passed,
        "checks": [{"name": n, "ok": ok, "detail": d} for n, ok, d in checks],
        "corruption_tests": ctests,
        "recomputed": {"primary_endpoint": rec["pass_rate_difference"] if rec else None, **(rec or {})},
    }
    if os.path.exists(out_path):
        sys.exit(f"refusing to overwrite {out_path}")
    with open(out_path, "w") as f:
        json.dump(record, f, indent=1)
    print(f"passed={passed} checks={sum(ok for _, ok, _ in checks)}/{len(checks)} "
          f"corruptions_rejected={sum(t['rejected'] for t in ctests)}/{len(ctests)}")


if __name__ == "__main__":
    main()

"""Check a downloaded width export against the built data file. Usage: python3 website/tools/check_export.py <export.json>"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_data():
    for rel in ("../dist/data.json", "../public/data.json"):
        path = os.path.join(HERE, rel)
        if os.path.exists(path):
            return json.load(open(path))
    sys.exit("FAIL no data.json next to the site")


def main(path):
    exp = json.load(open(path))
    data = load_data()
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    problems = []
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("data.json does not match its own data_sha256")
    if exp.get("schema") != 1 or exp.get("kind") != "torso-corridor-width":
        problems.append("not a corridor width export")
    if exp.get("data_sha256") != data["data_sha256"]:
        problems.append("export data_sha256 differs from the site data")
    if exp.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    known = {c["id"] for c in data["claims"]}
    if not exp.get("claim_ids") or not set(exp["claim_ids"]) <= known:
        problems.append(f"claim ids {exp.get('claim_ids')} not all in the data")
    entry = next((e for e in data["widths"] if e["width"] == exp.get("width")), None)
    if entry is None:
        problems.append(f"width {exp.get('width')} is not in the data")
    elif exp.get("rules") != entry["rules"]:
        problems.append("rules differ from the site data for this width")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS", exp.get("width"))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main(sys.argv[1])

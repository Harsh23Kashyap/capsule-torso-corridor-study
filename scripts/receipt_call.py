"""Run the sealed extension runner as one call and keep a gzip receipt of it."""
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))
from prt.integrity import run_with_receipt  # noqa: E402

out_name = sys.argv[1] if len(sys.argv) > 1 else "extension-1"
receipt = run_with_receipt(
    [os.path.join(PKG, "environment", ".venv", "bin", "python"), os.path.join(PKG, "scripts", "run_extension.py"),
     os.path.join(PKG, "results", out_name)],
    os.path.join(PKG, "results", "receipts", f"{out_name}.json.gz"),
    cwd=PKG,
    inputs=[os.path.join(PKG, p) for p in ("scripts/run_extension.py", "src/torso.py", "PROTOCOL.md")],
)
print(f"returncode={receipt['returncode']} seconds={receipt['seconds']}")
sys.exit(receipt["returncode"] if receipt["returncode"] is not None else 124)

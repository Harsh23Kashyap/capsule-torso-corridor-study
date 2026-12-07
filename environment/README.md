# Environment

Fresh machine, macOS or Linux, with uv installed:

```
cd environment
uv sync --frozen
.venv/bin/python -m pytest -q ../tests
```

`uv.lock` pins numpy 2.3.5 and pytest 8.4.2. No network access, credentials or GPU are needed after `uv sync`. The sealed runner `scripts/run_extension.py` imports `prt.integrity` from the toolkit two directories above the package.

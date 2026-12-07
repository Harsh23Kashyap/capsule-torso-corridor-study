# tests

`test_torso.py`: tests for src/torso.py and the runner: closest points between segments, both target-rotation rules, no rotation in a wide corridor, disc blocking, the fit angle, discordant-pair counting, and the runner refusing an existing output folder or a broken seal. Run from the package folder after `uv sync --frozen` in environment/:

```
environment/.venv/bin/python -m pytest -q tests
```

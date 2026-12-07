import math
import os
import sys

import numpy as np
import pytest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PKG)
from src.torso import DEFAULTS, Sim, _closest_segments, run_one  # noqa: E402
from scripts.run_extension import fit_angle_deg, summarise  # noqa: E402


def test_closest_points_parallel_offset():
    pa, pb = _closest_segments(np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([0.5, 2.0]), np.array([0.5, 3.0]))
    assert np.allclose(pa, [0.5, 0.0]) and np.allclose(pb, [0.5, 2.0])


@pytest.mark.parametrize("rule,c,expected", [
    ("eq2", 4.0, 0.0), ("eq2", 2.0, math.pi / 2), ("eq2", 3.0, math.acos(0.75)),
    ("continuous", 3.0, math.acos(0.5)), ("continuous", 2.0001, math.acos(0.00005)),
])
def test_target_rotation(rule, c, expected):
    from dataclasses import replace
    sim = Sim(8.0, replace(DEFAULTS, rotation_rule=rule))
    assert sim.target_rotation(c) == pytest.approx(expected, abs=1e-6)


def test_wide_corridor_no_rotation():
    out = run_one(10.0)
    assert not out["deadlock"] and out["peak_rotation_deg"] < 1.0


def test_disc_cannot_pass_below_its_diameter_pair():
    assert run_one(6.0, capsule=False)["deadlock"]


def test_fit_angle():
    assert fit_angle_deg(6.0) == pytest.approx(60.0)
    assert fit_angle_deg(8.0) == pytest.approx(0.0)


def test_summarise_counts_discordant_pairs():
    rows = []
    for seed, (e, c) in enumerate([(True, False), (True, False), (False, False), (True, True)]):
        rows.append({"seed": seed, "width": 6.0, "rotation_rule": "eq2", "deadlock": e, "peak_rotation_deg": 10.0})
        rows.append({"seed": seed, "width": 6.0, "rotation_rule": "continuous", "deadlock": c, "peak_rotation_deg": 60.0})
    s = summarise(rows)
    assert s["discordant"] == 2 and s["pass_rate_difference"] == 0.5
    assert s["mechanism_eq2_deadlocks_under_fit_angle"] == [3, 3]


def test_runner_refuses_existing_output(tmp_path, monkeypatch):
    import scripts.run_extension as rx
    monkeypatch.setattr(rx, "check_seal", lambda pkg: [])
    with pytest.raises(SystemExit):
        rx.main(str(tmp_path))


def test_runner_refuses_broken_seal(tmp_path, monkeypatch):
    import scripts.run_extension as rx
    monkeypatch.setattr(rx, "check_seal", lambda pkg: ["changed: PROTOCOL.md"])
    with pytest.raises(SystemExit):
        rx.main(str(tmp_path / "new"))

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.6.0 suppression + relink-best tests.

Classical toy ONLY; suppression is population management inside
a simulation, never a claim about people or groups.
"""
import pytest

import infinity as I
from calibrator import validate_calibration

CANON = dict(I.V03_CANONICAL)
GENTLE = {"spawn_mode": "flash_no_sharpen"}
PRIMARY = {**GENTLE, "suppress_interval": 12, "suppress_frac": 0.25,
           "suppress_start": 12, "relink_mode": "best",
           "relink_power": 8.0, "relink_gated": True}
FROZEN = {"bars": {"H1": {"bar": 0.002, "direction": "greater"}}}


def test_defaults_bit_identical():
    a = I.run(7, **CANON, **GENTLE)
    b = I.run(7, **CANON, **GENTLE, suppress_interval=0,
              relink_mode="mean", relink_power=8.0)
    assert a["crystallized"] == b["crystallized"]
    assert a["traj"] == b["traj"]
    assert a["suppressed_total"] == 0


def test_invalid_params_rejected():
    for kw in ({"suppress_interval": -1},
               {"suppress_frac": 0.6},
               {"suppress_frac": float("nan")},
               {"suppress_start": -1},
               {"relink_mode": "worst"},
               {"relink_power": -1.0},
               {"relink_power": float("inf")}):
        with pytest.raises(ValueError):
            I.run(7, **CANON, **kw)


def test_suppression_fires_and_population_recovers():
    r = I.run(11, **CANON, **PRIMARY)
    assert r["suppressed_total"] >= 3
    assert r["suppress_events"] == 3
    assert r["bubbles_final"] >= 12
    assert r["cryst_mass"] > 0.0
    assert r["active_steps"] > 0
    assert r["efficiency"] > 0.0


def test_suppression_never_below_half_or_tiny():
    # frac at max, frequent events: population floor holds and
    # the run still completes with active bubbles.
    r = I.run(13, **CANON, **GENTLE, suppress_interval=1,
              suppress_frac=0.5, suppress_start=0)
    assert r["bubbles_final"] >= 2
    assert 0.0 <= r["crystallized"] <= 1.0


def test_relink_modes_run_and_sham_differs():
    best = I.run(17, **CANON, **PRIMARY)
    sham = I.run(17, **CANON, **{**PRIMARY, "relink_mode": "sham"})
    mean = I.run(17, **CANON, **GENTLE, suppress_interval=12)
    for r in (best, sham, mean):
        assert 0.0 <= r["crystallized"] <= 1.0
    assert best["traj"] != sham["traj"]


def test_observer_zero_with_primary():
    seen = []
    base = I.run(19, **CANON, **PRIMARY)
    obs = I.run(19, **CANON, **PRIMARY, observer=True,
                observer_hook=lambda t, v: seen.append(v.copy()))
    assert abs(base["crystallized"] - obs["crystallized"]) == 0.0
    assert base["traj"] == obs["traj"]
    assert len(seen) > 0


def test_calibrator_accepts_frozen_rejects_moved():
    good = {"bars": {"H1": {"bar": 0.002, "direction": "greater"}},
            "observed": {"H1": 0.003}, "observer_diff": 0.0}
    ok, reasons = validate_calibration(FROZEN, good)
    assert ok and reasons == []
    moved = {"bars": {"H1": {"bar": 0.0, "direction": "greater"}},
             "observed": {"H1": 0.003}, "observer_diff": 0.0}
    ok, reasons = validate_calibration(FROZEN, moved)
    assert not ok and any(r.startswith("moved_bar") for r in reasons)
    for extra in ({"country_acceptance": True},
                  {"observer_diff": 1e-6}):
        ok, _ = validate_calibration(FROZEN, {**good, **extra})
        assert not ok

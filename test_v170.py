# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.7.0 wormhole-inside observer + calibration + scheduled
age-protected suppression tests (prereg_v1.7.0.md).

Classical toy ONLY; "wormhole" labels the portal mask,
suppression is population management inside a simulation,
never a claim about people or groups.
"""
import numpy as np
import pytest

import infinity as I
from calibrator import (validate_calibration,
                        validate_suppression_schedule)

CANON = dict(I.V03_CANONICAL)
GENTLE = {"spawn_mode": "flash_no_sharpen"}
PRIMARY = {**GENTLE, "suppress_times": (12, 24),
           "suppress_frac": 0.125, "suppress_min_age": 12}
FROZEN_SCHED = {"times": [12, 24], "frac": 0.125, "min_age": 12,
                "steps": 40, "observer_diff": 0.0}


def test_defaults_bit_identical():
    a = I.run(7, **CANON, **GENTLE)
    b = I.run(7, **CANON, **GENTLE, suppress_times=None,
              suppress_min_age=0, wormhole_observer=False)
    assert a["crystallized"] == b["crystallized"]
    assert a["traj"] == b["traj"]
    assert b["wormhole_steps"] == 0
    assert b["wormhole_coverage"] == 0.0


def test_v16_suppression_unchanged_at_defaults():
    kw = {**GENTLE, "suppress_interval": 12, "suppress_frac": 0.25,
          "suppress_start": 12}
    r = I.run(11, **CANON, **kw)
    assert r["suppress_events"] == 3
    assert r["suppressed_total"] >= 3
    assert r["suppressed_young_protected"] == 0


def test_invalid_schedule_params_rejected():
    for kw in ({"suppress_times": (24, 12)},
               {"suppress_times": (12, 12)},
               {"suppress_times": (-1,)},
               {"suppress_times": (40,)},
               {"suppress_times": (12.5,)},
               {"suppress_times": "12,24"},
               {"suppress_min_age": -1},
               {"suppress_min_age": 1.5},
               {"suppress_min_age": True}):
        with pytest.raises(ValueError):
            I.run(7, **CANON, **kw)


def test_scheduled_suppression_fires_twice_no_late_event():
    r = I.run(13, **CANON, **PRIMARY)
    assert r["suppress_events"] == 2
    assert r["suppressed_total"] >= 2
    assert r["bubbles_final"] >= 12
    late = I.run(13, **CANON, **{**PRIMARY,
                                 "suppress_times": (12, 24, 36)})
    assert late["suppress_events"] == 3
    assert late["suppressed_total"] >= r["suppressed_total"]


def test_age_protection_never_suppresses_young():
    # min_age beyond run length: only initial bubbles (born -12)
    # can ever be eligible; children are always protected.
    r = I.run(17, **CANON, **{**PRIMARY, "suppress_min_age": 100})
    assert r["suppressed_total"] <= 4  # at most founding bubbles
    assert 0.0 <= r["crystallized"] <= 1.0


def test_wormhole_observer_zero_feedback():
    seen = []
    base = I.run(19, **CANON, **PRIMARY)
    obs = I.run(19, **CANON, **PRIMARY, wormhole_observer=True,
                wormhole_observer_hook=lambda t, v: seen.append(v.copy()))
    assert abs(base["crystallized"] - obs["crystallized"]) == 0.0
    assert base["traj"] == obs["traj"]
    assert len(seen) == 40 and obs["wormhole_steps"] == 40
    # view is interior only: most sites zeroed (portal frac 0.30)
    assert np.mean(seen[-1] == 0.0) > 0.5
    assert 0.0 < obs["wormhole_coverage"] < 1.0


def test_wormhole_throwing_and_mutating_hooks_isolated():
    base = I.run(23, **CANON, **PRIMARY)

    def boom(t, v):
        raise RuntimeError("sink offline")

    def mutate(t, v):
        v[0, 0, 0, 0] = 1.0

    for hook in (boom, mutate):
        r = I.run(23, **CANON, **PRIMARY, wormhole_observer=True,
                  wormhole_observer_hook=hook)
        assert abs(base["crystallized"] - r["crystallized"]) == 0.0
        assert base["traj"] == r["traj"]
        assert r["wormhole_observer_errors"] == 40


def test_wormhole_interior_statistic_identity():
    # One-step run: channel statistic must equal direct
    # recomputation from final state + replicated portal mask
    # (portal RNG stream is SeedSequence(seed).spawn(6)[4]).
    seed = 29
    r = I.run(seed, **CANON, **GENTLE, steps=1,
              wormhole_observer=True, return_state=True)
    ss = np.random.SeedSequence(seed).spawn(6)
    portal = np.random.default_rng(ss[4]).random((2, 16, 16)) < 0.30
    diff = np.abs(r["x"] - r["h"])
    direct = float(np.mean(diff[:, portal] < 0.20))
    assert abs(r["wormhole_portal_cryst"] - direct) <= 1e-12
    assert abs(r["wormhole_coverage"] - float(portal.mean())) <= 1e-12


def test_schedule_calibration_accepts_frozen_rejects_moved():
    ok, reasons = validate_suppression_schedule(
        FROZEN_SCHED, dict(FROZEN_SCHED))
    assert ok and reasons == []
    cases = ({"times": [12, 25]}, {"times": [12, 24, 36]},
             {"min_age": 0}, {"min_age": 6}, {"frac": 0.25},
             {"observer_diff": 1e-6},
             {"country_acceptance": True}, {"funding": True})
    for extra in cases:
        ok, reasons = validate_suppression_schedule(
            FROZEN_SCHED, {**FROZEN_SCHED, **extra})
        assert not ok and reasons
    # late event named even when it also moves the schedule
    ok, reasons = validate_suppression_schedule(
        FROZEN_SCHED, {**FROZEN_SCHED, "times": [12, 24, 36]})
    assert any(r.startswith("late_last_event") for r in reasons)
    ok, reasons = validate_suppression_schedule(
        FROZEN_SCHED, {**FROZEN_SCHED, "min_age": 0})
    assert any(r.startswith("removed_age_protection")
               for r in reasons)


def test_bar_calibrator_still_disciplined():
    frozen = {"bars": {"H1": {"bar": 0.002, "direction": "greater"}}}
    good = {"bars": {"H1": {"bar": 0.002, "direction": "greater"}},
            "observed": {"H1": 0.003}, "observer_diff": 0.0}
    ok, _ = validate_calibration(frozen, good)
    assert ok
    moved = {"bars": {"H1": {"bar": 0.0, "direction": "greater"}},
             "observed": {"H1": 0.003}, "observer_diff": 0.0}
    ok, reasons = validate_calibration(frozen, moved)
    assert not ok and any(r.startswith("moved_bar") for r in reasons)

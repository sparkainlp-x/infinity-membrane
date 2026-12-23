# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.5.0 sync/symmetry/observer/calibrator tests.

Classical toy ONLY; "spooky" is metaphor, CHSH ceiling is a
classical bound by construction.
"""
import numpy as np
import pytest

import checks_8_9 as C
import infinity as I
from calibrator import validate_calibration

CANON = dict(I.V03_CANONICAL)
PRIMARY = {"spawn_mode": "flash_no_sharpen", "sync_kappa": 0.10,
           "sync_gated": True, "symmetry_correction": 0.5}
FROZEN = {"bars": {"H1": {"bar": -0.05, "direction": "greater"}}}


def test_defaults_bit_identical():
    a = I.run(7, **CANON)
    b = I.run(7, **CANON, symmetry_correction=0.0, sync_kappa=0.0)
    assert a["crystallized"] == b["crystallized"]
    assert a["traj"] == b["traj"]


def test_invalid_params_rejected():
    for kw in ({"symmetry_correction": 1.5},
               {"symmetry_correction": float("nan")},
               {"sync_kappa": -0.1}, {"sync_kappa": float("inf")}):
        with pytest.raises(ValueError):
            I.run(7, **CANON, **kw)


def test_symmetry_correction_reduces_error():
    a = I.run(11, **CANON, spawn_mode="flash_no_sharpen")
    b = I.run(11, **CANON, spawn_mode="flash_no_sharpen",
              symmetry_correction=0.5)
    assert b["symmetry_error"] < a["symmetry_error"]


def test_sync_metrics_bounded_and_observer_zero():
    seen = []
    base = I.run(13, **CANON, **PRIMARY)
    obs = I.run(13, **CANON, **PRIMARY, observer=True,
                observer_hook=lambda t, v: seen.append(v.copy()))
    assert abs(base["crystallized"] - obs["crystallized"]) == 0.0
    assert len(seen) > 0
    assert 0.0 <= base["phase_visibility"] <= 1.0
    assert base["cryst_dispersion"] >= 0.0
    assert base["sync_lag_spread"] >= 0.0
    assert base["phase_spread"] >= 0.0


def test_chsh_ceiling_spooky_metaphor_only():
    r = I.run(17, **CANON, **PRIMARY, return_state=True)
    phi, _, _ = C.bubble_phases(r["x"], r["h"])
    pairs = [(phi[i], phi[j]) for i in range(len(phi))
             for j in range(i + 1, len(phi))]
    assert C.chsh_proper(pairs) <= 2.0 + 1e-9


def test_calibrator_accepts_frozen_rejects_moved():
    good = {"bars": {"H1": {"bar": -0.05, "direction": "greater"}},
            "observed": {"H1": -0.028}, "observer_diff": 0.0}
    ok, reasons = validate_calibration(FROZEN, good)
    assert ok and reasons == []
    moved = {"bars": {"H1": {"bar": -0.10, "direction": "greater"}},
             "observed": {"H1": -0.028}, "observer_diff": 0.0}
    ok, reasons = validate_calibration(FROZEN, moved)
    assert not ok and any(r.startswith("moved_bar") for r in reasons)


def test_calibrator_rejects_acceptance_and_observer():
    base = {"bars": {"H1": {"bar": -0.05, "direction": "greater"}},
            "observed": {"H1": 0.0}, "observer_diff": 0.0}
    for extra in ({"country_acceptance": True}, {"funding": True},
                  {"observer_diff": 1e-6}):
        ok, reasons = validate_calibration(FROZEN, {**base, **extra})
        assert not ok and reasons

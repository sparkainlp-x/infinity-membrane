# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.8.0 interval (phonetic) binaural sync tests
(prereg_v1.8.0.md). Classical toy ONLY: ratio / interval /
rotation number are arithmetic; no hearing, entrainment,
brain, or nature claim."""
import numpy as np
import pytest

import infinity as I
import interval_binaural as IB
from calibrator import validate_calibration

CANON = dict(I.V03_CANONICAL)
GENTLE = {"spawn_mode": "flash_no_sharpen"}
PRIMARY = {**GENTLE, "interval_sync_kappa": 0.10,
           "interval_gate_eps": 0.30, "interval_gated": True,
           "interval_classes": 4, "symmetry_correction": 0.5}


def test_defaults_bit_identical():
    a = I.run(7, **CANON, **GENTLE)
    b = I.run(7, **CANON, **GENTLE, interval_sync_kappa=0.0)
    assert a["crystallized"] == b["crystallized"]
    assert a["traj"] == b["traj"]
    assert b["interval_gate_pass_frac"] == 0.0
    assert b["interval_sync_steps"] == 0


def test_global_sync_unchanged_at_defaults():
    kw = {**GENTLE, "sync_kappa": 0.10, "sync_gated": True,
          "symmetry_correction": 0.5}
    a = I.run(11, **CANON, **kw)
    b = I.run(11, **CANON, **kw, interval_sync_kappa=0.0)
    assert a["crystallized"] == b["crystallized"]
    assert a["traj"] == b["traj"]


def test_invalid_interval_params_rejected():
    for kw in ({"interval_sync_kappa": -0.1},
               {"interval_sync_kappa": float("nan")},
               {"interval_gate_eps": 1.5},
               {"interval_gate_eps": float("inf")},
               {"interval_classes": 1},
               {"interval_classes": 9},
               {"interval_classes": 2.5},
               {"interval_classes": True},
               {"interval_gated": "yes"},
               {"interval_sham": 1}):
        with pytest.raises(ValueError):
            I.run(7, **CANON, **kw)


def test_interval_sync_fires_and_gate_binds():
    r = I.run(13, **CANON, **PRIMARY)
    assert r["interval_sync_steps"] == 40
    assert 0.05 < r["interval_gate_pass_frac"] < 0.95


def test_gate_eps_extremes():
    # eps = 1: gate blocks almost all corrections (abar can
    # exceed 1 slightly via noise/inertia, so not exactly 0);
    # eps = -1: gate passes (almost) everything.
    blocked = I.run(13, **CANON, **{**PRIMARY,
                                    "interval_gate_eps": 1.0})
    primary = I.run(13, **CANON, **PRIMARY)
    assert blocked["interval_gate_pass_frac"] < \
        primary["interval_gate_pass_frac"]
    open_eps = I.run(13, **CANON, **{**PRIMARY,
                                     "interval_gate_eps": -1.0})
    assert open_eps["interval_gate_pass_frac"] > 0.99
    ungated = I.run(13, **CANON, **{**PRIMARY,
                                    "interval_gated": False})
    # eps=-1 gated == ungated dynamics (pass frac differs only
    # as a read-only metric definition)
    assert open_eps["crystallized"] == ungated["crystallized"]


def test_sham_partition_is_same_collection():
    # Disclosed design flaw (results_v1.8.0.md): rotating class
    # assignment by one slot permutes labels, partition sets are
    # the same collection, so sham is bit-identical to primary.
    a = I.run(17, **CANON, **PRIMARY)
    b = I.run(17, **CANON, **{**PRIMARY, "interval_sham": True})
    assert a["crystallized"] == b["crystallized"]
    assert a["pairwise_state_rms"] == b["pairwise_state_rms"]


def test_observer_diff_zero_primary():
    base = I.run(19, **CANON, **PRIMARY)
    seen = []
    obs = I.run(19, **CANON, **PRIMARY, observer=True,
                observer_hook=lambda t, v: seen.append(v.copy()))
    assert base["crystallized"] == obs["crystallized"]
    assert base["traj"] == obs["traj"]
    assert len(seen) == 40

    def mutate(t, v):
        v[0, 0, 0, 0] = 1.0     # read-only: raises ValueError

    mut = I.run(19, **CANON, **PRIMARY, observer=True,
                observer_hook=mutate)
    assert mut["crystallized"] == base["crystallized"]
    assert mut["observer_errors"] == 40


def test_interval_table_phonetic_cents_rotation():
    table = {r["name"]: r for r in IB.interval_table()}
    assert table["fifth"]["fraction"] == "3:2"
    assert table["fifth"]["phonetic"] == "sol"
    assert abs(table["fifth"]["cents"] - 701.955) <= 0.01
    assert table["fifth"]["rotation_number"] == 0.5
    assert table["fourth"]["fraction"] == "4:3"
    assert abs(table["fourth"]["cents"] - 498.045) <= 0.01
    assert table["octave"]["cents"] == 1200.0
    assert table["unison"]["cents"] == 0.0
    with pytest.raises(ValueError):
        IB.cents(0.0)
    with pytest.raises(ValueError):
        IB.interval_by_name("tritone-ish")


def test_binaural_interval_arithmetic():
    fifth = IB.binaural_interval(100.0, 1.5)
    assert abs(fifth["recovered_ratio"] - 1.5) <= 0.01
    assert abs(fifth["beat_hz"] - 50.0) <= 1.0
    unison = IB.binaural_interval(100.0, 1.0)
    assert unison["beat_hz"] == 0.0
    octave = IB.binaural_interval(100.0, 2.0)
    assert abs(octave["beat_hz"] - 100.0) <= 1.0
    with pytest.raises(ValueError):
        IB.binaural_interval(-100.0, 1.5)


def test_rotation_locking_and_control():
    locked = IB.rotation_locking(1.5, coupling=60.0)
    assert abs(locked["measured_ratio"] - 1.5) <= 0.02
    uncoupled = IB.rotation_locking(1.5, coupling=0.0)
    assert abs(uncoupled["measured_ratio"] - 1.5) > 0.02


def test_interval_config_validator_rejects_claims():
    ok, _ = IB.validate_interval_config({})
    assert ok
    for bad in ({"entrainment_claim": True},
                {"medical_claim": True},
                {"healing": True},
                {"stimulation": True},
                {"volume_dbfs": -6.0},
                {"flash_hz": 10.0},
                {"ratio": -1.5}):
        ok, _ = IB.validate_interval_config(bad)
        assert not ok


def test_calibrator_discipline():
    frozen = {"bars": {"H1": {"bar": -0.05,
                              "direction": "greater"}}}
    good = {"bars": {"H1": {"bar": -0.05,
                            "direction": "greater"}},
            "observed": {"H1": -0.025}, "observer_diff": 0.0}
    ok, _ = validate_calibration(frozen, good)
    assert ok
    moved = {"bars": {"H1": {"bar": -0.10,
                             "direction": "greater"}},
             "observed": {"H1": -0.025}, "observer_diff": 0.0}
    ok, reasons = validate_calibration(frozen, moved)
    assert not ok and any("moved_bar" in r for r in reasons)
    ok, _ = validate_calibration(
        frozen, {**good, "country_acceptance": True})
    assert not ok
    ok, _ = validate_calibration(
        frozen, {**good, "observer_diff": 1e-6})
    assert not ok

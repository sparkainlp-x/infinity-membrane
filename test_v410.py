# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from klein_frequency import v41_one, V41_MODES, spectrum, BUDGET

def test_klein_spectrum_twist():
    k, t, p = spectrum("klein"), spectrum("torus"), spectrum("plain")
    assert abs(k["gap"] - t["gap"]) < 1e-6
    assert k["gap"] > p["gap"]
    assert k["low_count"] > t["low_count"]
    assert k["gap_degeneracy"] < t["gap_degeneracy"]
    assert abs(k["mean"] - 4.0) < 1e-9
    assert k["zero_count"] == 1

def test_klein_full_beats_nocorr_and_sham():
    seeds = range(999000500, 999000508)
    f = sum(v41_one(s, "klein_full")["sign_acc"] for s in seeds)
    nc = sum(v41_one(s, "no_correction")["sign_acc"] for s in seeds)
    sh = sum(v41_one(s, "sham")["sign_acc"] for s in seeds)
    assert f > nc and sh < f

def test_deposit_budget_caps_low_trust():
    for s in range(999000510, 999000522):
        r = v41_one(s, "foreign_budget")
        assert r["deposit"] <= BUDGET + 1e-9
    nb = sum(v41_one(s, "foreign_no_budget")["deposit"]
             for s in range(999000510, 999000522))
    b = sum(v41_one(s, "foreign_budget")["deposit"]
            for s in range(999000510, 999000522))
    assert b < nb

def test_observer_readonly_and_trace():
    r = v41_one(999000530, "klein_obs")
    assert r["state_diff"] == 0.0 and r["observer_diff"] == 0.0
    for m in V41_MODES:
        t = v41_one(999000531, m)
        assert t["trace_ok"] == 1.0 and t["tamper_detected"] == 1.0

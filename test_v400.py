# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from calibrator3way import v40_one, V40_MODES

def test_full_beats_nocorr_and_sham():
    seeds = range(999000400, 999000408)
    f = sum(v40_one(s, "full")["sign_acc"] for s in seeds)
    nc = sum(v40_one(s, "no_correction")["sign_acc"] for s in seeds)
    sh = sum(v40_one(s, "sham")["sign_acc"] for s in seeds)
    assert f > nc and sh < f

def test_frozen_gate_below_live_gate_foreign():
    seeds = range(999000410, 999000422)
    fr = sum(v40_one(s, "foreign_frozen3")["gate"] for s in seeds)
    lv = sum(v40_one(s, "foreign_live")["gate"] for s in seeds)
    assert fr < lv

def test_3way_corrupt_gate_beats_pooled():
    seeds = range(999000430, 999000438)
    c3 = sum(v40_one(s, "full_corrupt")["gate"] for s in seeds)
    cp = sum(v40_one(s, "pooled_corrupt")["gate"] for s in seeds)
    assert c3 > cp

def test_observer_readonly_and_trace():
    r = v40_one(999000440, "full_obs")
    assert r["state_diff"] == 0.0 and r["observer_diff"] == 0.0
    for m in V40_MODES:
        t = v40_one(999000441, m)
        assert t["trace_ok"] == 1.0 and t["tamper_detected"] == 1.0

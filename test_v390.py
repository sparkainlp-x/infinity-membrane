# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from double_symmetry import v39_one, V39_MODES

def test_double_beats_nocorr_and_sham():
    seeds = range(999000390, 999000398)
    d = sum(v39_one(s, "double")["sign_acc"] for s in seeds)
    nc = sum(v39_one(s, "no_correction")["sign_acc"] for s in seeds)
    sh = sum(v39_one(s, "sham")["sign_acc"] for s in seeds)
    assert d > nc and sh < d

def test_double_sym_both_axes_single_leaves_other():
    r = v39_one(999000391, "double")
    lr = v39_one(999000391, "single_lr")
    assert r["sym_lr"] < 0.1 and r["sym_ud"] < 0.1
    assert lr["sym_ud"] > r["sym_ud"]

def test_observer_readonly_and_trace():
    r = v39_one(999000392, "double_obs")
    assert r["state_diff"] == 0.0 and r["observer_diff"] == 0.0
    for m in V39_MODES:
        t = v39_one(999000393, m)
        assert t["trace_ok"] == 1.0 and t["tamper_detected"] == 1.0

def test_foreign_open_hurts():
    seeds = range(999000394, 999000400)
    fo = sum(v39_one(s, "foreign_open")["net"] for s in seeds)
    nc = sum(v39_one(s, "no_correction")["net"] for s in seeds)
    assert fo < nc

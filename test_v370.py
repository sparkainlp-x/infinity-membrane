# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from crystal_cascade import v37_one, V37_MODES

def test_trace_and_observer():
    for m in V37_MODES:
        r = v37_one(999000371, m, observer=True)
        assert r["observer_diff"] == 0.0
        if m != "no_correction":
            assert r["trace_ok"] == 1.0 and r["tamper_detected"] == 1.0
            assert r["log_len"] == 12

def test_sham_purity_gated_serpentine():
    # v3.6 leak: own-field serpentine repaired sham; gating it by
    # source alignment must leave sham at/below ungated sham
    seeds = range(999000380, 999000388)
    sham = sum(v37_one(s, "sham")["sign_acc"] for s in seeds)
    ung = sum(v37_one(s, "sham_ungated")["sign_acc"] for s in seeds)
    assert sham <= ung

def test_foreign_gate_closed_full_open():
    assert v37_one(999000372, "foreign_gated")["gate"] == 0.0
    assert v37_one(999000372, "full")["gate"] >= 0.95

def test_crystallization_locks():
    r = v37_one(999000373, "full")
    assert r["crystal_frac"] > 0.5
    assert v37_one(999000373, "no_crystal")["crystal_frac"] == 0.0

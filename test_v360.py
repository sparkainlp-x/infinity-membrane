# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from wormhole_serpentine import v36_one, V36_MODES, THIRDS

def test_thirds_identity_kept():
    assert np.allclose(THIRDS, [0.3, 0.3, 0.3])
    assert abs(THIRDS.sum() - 0.9) < 1e-12

def test_trace_and_observer():
    for m in V36_MODES:
        r = v36_one(999000361, m, observer=True)
        assert r["observer_diff"] == 0.0
        if m != "no_correction":
            assert r["trace_ok"] == 1.0 and r["tamper_detected"] == 1.0
            assert r["log_len"] == 12

def test_foreign_gate_closed_full_open():
    assert v36_one(999000362, "foreign_gated")["gate"] == 0.0
    assert v36_one(999000362, "full")["gate"] == 1.0

def test_confidence_dosing_fixes_starvation():
    # v3.5 finding: fixed thirds starve future; v3.6 dosing fixes it
    assert (v36_one(999000363, "full")["sign_acc"]
            > v36_one(999000363, "fixed_thirds")["sign_acc"])

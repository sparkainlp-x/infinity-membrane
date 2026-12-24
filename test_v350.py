# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from symmetry_corrector import v35_one, V35_MODES, THIRDS, verify_chain
def test_thirds_locked():
    assert np.allclose(THIRDS, [0.3, 0.3, 0.3]) and abs(THIRDS.sum() - 0.9) < 1e-12
def test_trace_and_observer():
    for m in V35_MODES:
        r = v35_one(999000351, m, observer=True)
        assert r["observer_diff"] == 0.0
        if m != "no_correction":
            assert r["trace_ok"] == 1.0 and r["tamper_detected"] == 1.0
            assert r["log_len"] == 12
def test_symmetry_only_beats_full_kept_fail():
    # historical v3.5 finding kept: thirds starve future correction
    assert (v35_one(999000352, "symmetry_only")["sign_acc"]
            > v35_one(999000352, "full")["sign_acc"])
def test_foreign_gate_closed():
    assert v35_one(999000353, "foreign_gated")["gate"] == 0.0
    assert v35_one(999000353, "full")["gate"] == 1.0

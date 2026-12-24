# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from arena34 import v34_one, V34_MODES, EDGES
def test_arena_3x3_edges():
    assert len(EDGES) == 12
def test_modes_observer_invariant():
    for m in V34_MODES:
        r = v34_one(999000211, m, observer=True)
        assert r["observer_diff"] == 0.0
        assert r["invariant_diff"] <= 1e-12
def test_gated_beats_no_exchange_and_sham():
    g = v34_one(999000212, "arena_gated")
    assert g["sign_acc"] > v34_one(999000212, "no_exchange")["sign_acc"]
    assert g["sign_acc"] > v34_one(999000212, "arena_sham")["sign_acc"]
def test_foreign_gated_do_no_harm():
    fg = v34_one(999000213, "foreign_gated")
    no = v34_one(999000213, "no_exchange")
    assert fg["sign_acc"] >= no["sign_acc"] - 0.02
    assert fg["align_a"] == 0.5

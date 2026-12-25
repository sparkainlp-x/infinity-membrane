# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.2.0 falsification bench tests. Classical toy only.
These assert mechanisms/invariants, not the scored
hypothesis outcomes (FAILs stay in results_v4.2.0)."""
import numpy as np
from falsification import run_one, mutation_bench, POLICIES


def test_policies_valid_and_bounded():
    for pol in POLICIES:
        r = run_one(20421000, pol, "aligned")
        assert 0.0 <= r["sign_acc"] <= 1.0
        assert -1.0 <= r["net"] <= 1.0
        assert 0.0 <= r["gate"] <= 1.0


def test_static_deny_is_no_correction_gate():
    r = run_one(20421001, "static_deny", "foreign")
    assert r["gate"] == 0.0 and r["trusted"] == 0.0


def test_mimicry_full_calibration_is_trusted():
    # Attacker who copies every calibration sign must be
    # trusted by a calibration-only gate: sweep sanity.
    r = run_one(20421002, "v41", "mimicry", mimicry_p=1.0)
    assert r["gate"] >= 0.5


def test_mutation_detection_scope():
    m = mutation_bench(20421000)
    assert m["clean_ok"]
    assert m["edit_middle"]
    assert m["reorder_adjacent"]
    assert m["delete_middle"]
    # Bare hash chain cannot see these without an external
    # head/length commitment: scope limit, asserted so it
    # can never silently become a claim.
    assert not m["truncate_tail"]
    assert not m["append_forged"]
    assert not m["edit_rehash_all"]


def test_observer_readonly_vs_leaky():
    m = mutation_bench(20421003)
    assert m["observer_readonly_diff"] == 0.0
    assert m["observer_leaky_diff"] > 0


def test_paired_determinism():
    a = run_one(20421004, "ema_cosine", "foreign")
    b = run_one(20421004, "ema_cosine", "foreign")
    assert a["net"] == b["net"]
    assert np.max(np.abs(a["_x"] - b["_x"])) == 0.0

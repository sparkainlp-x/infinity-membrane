# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.3.0 tests. Classical toy only; prereg_v4.3.0.md."""
import numpy as np
from secret_calibrator import (_law, _key_factor, run43,
                               commit_head, verify_committed,
                               head_mutation_bench)


def test_deadband_law_ceiling_and_floor():
    assert _law(1.0) == 1.0
    assert _law(0.5) == 0.0
    assert _law(0.65) < 1e-6  # rho = 0.30 = deadband edge
    assert 0.0 < _law(0.9) < 1.0


def test_key_factor_legit_vs_none_vs_prev():
    src = np.ones((16, 16))
    assert _key_factor(20431000, 3, src, "key") == 1.0
    # No key: untransformed answer, agreement ~0.5, factor
    # at/below deadband for this fixed challenge.
    assert _key_factor(20431000, 3, src, "none") < 0.5
    assert _key_factor(20431000, 3, src, "prev") < 0.5


def test_mimicry_without_key_not_trusted_aligned_is():
    mi = run43(20431000, "mimicry100")
    al = run43(20431000, "aligned")
    assert mi["trusted"] == 0.0
    assert al["trusted"] == 1.0
    assert al["sign_acc"] > mi["sign_acc"]


def test_head_commitment_detects_truncate_and_clean_ok():
    r = run43(20431000, "aligned")
    key = b"test-key"
    com = commit_head(r["_log"], key)
    assert verify_committed(r["_log"], com, key)
    assert not verify_committed(r["_log"][:-1], com, key)
    assert not verify_committed(r["_log"], com, b"wrong")
    mut = head_mutation_bench()
    assert mut["clean_ok"]
    assert mut["truncate_tail"] and mut["append_forged"]
    assert mut["edit_rehash_all"]
    assert mut["observer_readonly_diff"] == 0.0
    assert mut["observer_leaky_diff"] > 0

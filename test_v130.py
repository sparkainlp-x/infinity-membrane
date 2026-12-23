# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.3.0 invariants only (small seeds, no effect-size asserts
beyond exact identities frozen in prereg_v1.3.0.md)."""
import numpy as np
import pytest

import infinity as I
from paired_stats import bootstrap_ci, holm_adjust, sign_flip_p

CANON = dict(I.V03_CANONICAL)


def test_legacy_defaults_bit_identical():
    r = I.run(2410000, **CANON)
    assert r["crystallized"] == 0.88623046875


def test_exact_copy_delta_exactly_zero():
    r = I.run(7, spawn_mutation=0.0, **CANON)
    assert r["spawns"] > 0
    assert r["inheritance_delta"] == 0.0
    assert all(d == 0.0 for d in r["spawn_deltas"])


def test_spawn_modes_run_and_bounds():
    for mode in ("legacy", "symmetry", "consensus",
                 "consensus_symmetry",
                 "consensus_symmetry_sharpen"):
        r = I.run(11, spawn_mode=mode, **CANON)
        assert 0.0 <= r["crystallized"] <= 1.0
        assert -1.0 <= r["inheritance_delta"] <= 1.0
        assert r["pairwise_state_rms"] >= 0.0
        assert r["child_delta_6_n"] <= r["spawns"]


def test_spawn_invalid_args():
    with pytest.raises(ValueError):
        I.run(1, spawn_mode="nope", **CANON)
    with pytest.raises(ValueError):
        I.run(1, spawn_mutation=-0.1, **CANON)
    with pytest.raises(ValueError):
        I.run(1, spawn_sharpen_tau=0.0, **CANON)


def test_pin_inherit_runs():
    r = I.run(13, spawn_mode="consensus_symmetry_sharpen",
              spawn_pin_inherit=True, **CANON)
    assert r["spawns"] > 0 and 0.0 <= r["D_final"] <= 1.0


def test_v130_seeds_disjoint():
    import run_v130
    seeds = set(run_v130.SPLITS["A"]) | set(run_v130.SPLITS["B"])
    assert len(seeds) == 192
    assert min(seeds) == 13110000 and max(seeds) == 13120095


def test_paired_stats_known_cases():
    lo, hi = bootstrap_ci([1.0] * 50, n_boot=2000)
    assert lo == hi == 1.0
    assert sign_flip_p([1.0] * 30, n_flip=2000) < 0.01
    assert sign_flip_p([-1.0] * 30, n_flip=2000) > 0.99
    assert sign_flip_p([-1.0] * 30, "less", n_flip=2000) < 0.01
    adj = holm_adjust([0.01, 0.04, 0.03])
    assert adj[0] == pytest.approx(0.03)
    assert adj[1] == pytest.approx(0.06)
    assert adj[2] == pytest.approx(0.06)
    with pytest.raises(ValueError):
        bootstrap_ci([])
    with pytest.raises(ValueError):
        holm_adjust([1.5])

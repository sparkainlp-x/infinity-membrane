# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.4.0 flash invariants only (small seeds, no effect-size
asserts beyond identities frozen in prereg_v1.4.0.md)."""
import pytest

import infinity as I

CANON = dict(I.V03_CANONICAL)
FLASH_MODES = ("flash_auto", "flash_fixed6", "flash1",
               "flash_open", "flash_no_symmetry",
               "flash_no_sharpen", "flash_sham")


def test_legacy_and_cs_defaults_unchanged():
    r = I.run(2410000, **CANON)
    assert r["crystallized"] == 0.88623046875
    cs = I.run(11, spawn_mode="consensus_symmetry_sharpen", **CANON)
    assert cs["flashes_used"] == 0.0
    assert cs["inheritance_delta"] == cs["raw_inheritance_delta"]


def test_flash_modes_bounds_and_costs():
    for mode in FLASH_MODES:
        r = I.run(11, spawn_mode=mode, **CANON)
        assert r["spawns"] > 0
        assert -1.0 <= r["inheritance_delta"] <= 1.0
        assert 0.0 <= r["flashes_used"] <= 6.0
        assert 0.0 <= r["flash_success_frac"] <= 1.0
        assert r["spawn_novelty_rms"] >= 0.0
    fixed = I.run(11, spawn_mode="flash_fixed6", **CANON)
    assert fixed["flashes_used"] == 6.0
    one = I.run(11, spawn_mode="flash1", **CANON)
    assert one["flashes_used"] == 1.0


def test_flash_auto_never_exceeds_fixed_novelty_cost():
    auto = I.run(13, spawn_mode="flash_auto", **CANON)
    fixed = I.run(13, spawn_mode="flash_fixed6", **CANON)
    assert auto["flashes_used"] <= fixed["flashes_used"]


def test_flash_invalid_args():
    with pytest.raises(ValueError):
        I.run(1, spawn_mode="flash_nope", **CANON)
    with pytest.raises(ValueError):
        I.run(1, spawn_mode="flash_auto",
              spawn_flash_lambda=0.0, **CANON)
    with pytest.raises(ValueError):
        I.run(1, spawn_mode="flash_auto",
              spawn_flash_lambda=1.5, **CANON)
    with pytest.raises(ValueError):
        I.run(1, spawn_mode="flash_auto",
              spawn_flash_kmax=-1, **CANON)
    with pytest.raises(ValueError):
        I.run(1, spawn_mode="flash_auto",
              spawn_flash_margin=-0.1, **CANON)


def test_flash_kmax_zero_is_cs():
    flash = I.run(17, spawn_mode="flash_auto",
                  spawn_flash_kmax=0, **CANON)
    cs = I.run(17, spawn_mode="consensus_symmetry_sharpen", **CANON)
    assert flash["flashes_used"] == 0.0
    assert flash["inheritance_delta"] == cs["inheritance_delta"]
    assert flash["crystallized"] == cs["crystallized"]


def test_v140_seeds_disjoint_from_v130():
    import run_v130
    import run_v140
    s140 = set(run_v140.SPLITS["A"]) | set(run_v140.SPLITS["B"])
    s130 = set(run_v130.SPLITS["A"]) | set(run_v130.SPLITS["B"])
    assert len(s140) == 192
    assert not (s140 & s130)
    assert min(s140) == 15110000 and max(s140) == 15120095

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from flash_wormhole import flash_wormhole, MODES

SEEDS16 = [19510000 + i for i in range(16)]


def _mean(mode, key, seeds=SEEDS16):
    return float(np.mean([flash_wormhole(s, mode=mode)[key]
                          for s in seeds]))


def test_geometry_and_damage_sanity():
    r = flash_wormhole(19510000, mode="none")
    assert 0 < r["zone_sites"] < r["loop_sites"] < 256
    assert _mean("none", "damage_zone") >= 0.05


def test_open_wormhole_worse_than_gated():
    # scored H4/H5 PASS: gate protects vs open portal
    assert _mean("synergy_gated", "kept_loop") > \
        _mean("synergy_open", "kept_loop") + 0.02
    assert _mean("synergy_gated", "damage_zone") < \
        _mean("synergy_open", "damage_zone") - 0.05


def test_no_superadditive_synergy_measured():
    # scored H3 FAIL kept: interaction ~0, mechanisms do not add up
    inter = (_mean("synergy_gated", "kept_loop")
             - _mean("flash_only", "kept_loop")
             - _mean("wormhole_only", "kept_loop")
             + _mean("none", "kept_loop"))
    assert inter < 0.01


def test_sham_beats_gated_disclosed_flaw():
    # scored H6 FAIL kept: sign-shuffled sham deposits aligned
    # amplitude on weakened sites by chance; true gated partner
    # deposits only where receiver is already strong
    assert _mean("sham_synergy", "kept_loop") > \
        _mean("synergy_gated", "kept_loop") + 0.02


def test_flash_alone_small_effect():
    # scored H9 FAIL kept: flash alone < +0.01 over none
    assert _mean("flash_only", "kept_loop") - \
        _mean("none", "kept_loop") < 0.01


def test_observer_diff_zero():
    a = flash_wormhole(19510004, mode="synergy_gated")
    b = flash_wormhole(19510004, mode="synergy_gated", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_bad_mode():
    try:
        flash_wormhole(1, mode="bogus")
        assert False
    except ValueError:
        pass
    assert len(MODES) == 6

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from serpentine_springs import (serpentine_springs, MODES,
                                serpentine_path)

SEEDS16 = [19810000 + i for i in range(16)]


def _mean(mode, key, seeds=SEEDS16):
    return float(np.mean([serpentine_springs(s, mode=mode)[key]
                          for s in seeds]))


def test_geometry_23_springs():
    path, springs, mask = serpentine_path()
    sizes = [len(s) for s in springs]
    assert len(springs) == 23 and len(path) == 160
    assert int(mask.sum()) == 160 and int((~mask).sum()) == 96
    assert max(sizes) - min(sizes) <= 1
    assert _mean("no_correction", "lost_damaged_path") >= 0.05


def test_adaptive_fixes_v240_starvation():
    assert _mean("adaptive", "kept_path") > \
        _mean("gated_fixed", "kept_path") + 0.05
    assert _mean("adaptive", "kept_path") > \
        _mean("open", "kept_path") + 0.05
    assert _mean("adaptive", "kept_path") >= \
        _mean("overstrong", "kept_path") - 0.05
    assert _mean("sham", "kept_path") < \
        _mean("adaptive", "kept_path") - 0.02


def test_alignment_estimator_discriminates():
    assert _mean("adaptive", "alignment") - \
        _mean("adaptive_misaligned", "alignment") >= 0.20


def test_misaligned_protection_is_in_lost_not_kept_disclosed():
    # v2.5 FAIL H8 kept: throttled misaligned help does not beat
    # overstrong misaligned on kept (strong random deposit is
    # half-aligned by chance and kept rewards it), but it does
    # protect on lost.
    assert _mean("adaptive_misaligned", "kept_path") < \
        _mean("overstrong_misaligned", "kept_path")
    assert _mean("adaptive_misaligned", "lost_path") < \
        _mean("overstrong_misaligned", "lost_path") - 0.02


def test_outside_untouched_exact():
    assert _mean("adaptive", "kept_outside") == \
        _mean("no_correction", "kept_outside")


def test_observer_diff_zero():
    a = serpentine_springs(19810004, mode="adaptive")
    b = serpentine_springs(19810004, mode="adaptive", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_bad_mode():
    try:
        serpentine_springs(1, mode="bogus")
        assert False
    except ValueError:
        pass
    assert len(MODES) == 8

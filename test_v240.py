# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from hex_cascade import hex_cascade, MODES, hexagon_masks

SEEDS16 = [19710000 + i for i in range(16)]


def _mean(mode, key, seeds=SEEDS16):
    return float(np.mean([hex_cascade(s, mode=mode)[key] for s in seeds]))


def test_geometry_and_damage():
    ring, interior = hexagon_masks()
    assert int(ring.sum()) >= 24 and int(interior.sum()) > 0
    assert int(ring.sum()) + int(interior.sum()) < 256
    assert _mean("no_correction", "lost_damaged_ring") >= 0.05


def test_cascade_repairs_and_sham_loses():
    assert _mean("cascade", "kept_ring") > \
        _mean("no_correction", "kept_ring") + 0.02
    assert _mean("cascade", "lost_ring") < \
        _mean("no_correction", "lost_ring") - 0.02
    assert _mean("sham", "kept_ring") < _mean("cascade", "kept_ring")


def test_gate_too_weak_when_drive_aligned_disclosed():
    # v2.4 FAILs H6/H7 kept: when superposition drive is aligned
    # (same-target copies), need/confidence gating under-delivers;
    # open and overstrong deposit more correct help and win.
    assert _mean("open", "kept_ring") > _mean("cascade", "kept_ring")
    assert _mean("overstrong", "kept_ring") > _mean("open", "kept_ring")


def test_interior_untouched_exact():
    assert _mean("cascade", "kept_interior") == \
        _mean("no_correction", "kept_interior")


def test_observer_diff_zero():
    a = hex_cascade(19710004, mode="cascade")
    b = hex_cascade(19710004, mode="cascade", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_bad_mode():
    try:
        hex_cascade(1, mode="bogus")
        assert False
    except ValueError:
        pass
    assert len(MODES) == 7

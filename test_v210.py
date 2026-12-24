# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from symmetry_imprint import correct_curve, bend, MODES


def test_geometry_3way():
    r = correct_curve(19410000)
    assert r["bubbles"] == 3 and r["events"] == 3
    assert 0 < r["zone_sites"] < r["loop_sites"] < 256
    assert 0.5 < r["acc_3way"] < 1.0


def test_bend_distorts():
    r = correct_curve(19410001, mode="no_correction")
    assert r["sym_error_distorted"] >= 0.10
    assert r["damage"] >= 0.05


def test_sham_and_sym_only_worse_kept():
    si = correct_curve(19410002, mode="sym_imprint")
    sh = correct_curve(19410002, mode="sham")
    so = correct_curve(19410002, mode="sym_only")
    assert sh["kept"] < si["kept"] - 0.02
    assert so["kept"] < si["kept"] - 0.02
    assert so["sym_error"] == 0.0  # symmetric, but wrong curve


def test_3way_accuracy_beats_1event():
    rows = [correct_curve(19410000 + i) for i in range(16)]
    assert np.mean([r["acc_3way"] for r in rows]) > \
        np.mean([r["acc_1event"] for r in rows]) + 0.03


def test_sym_error_reduced_by_imprint():
    # scored claim is the mean over seeds (H4), not every seed
    si = [correct_curve(19410000 + i, mode="sym_imprint") for i in range(16)]
    nc = [correct_curve(19410000 + i, mode="no_correction") for i in range(16)]
    assert np.mean([r["sym_error"] for r in si]) < \
        np.mean([r["sym_error"] for r in nc]) - 0.05


def test_observer_diff_zero():
    a = correct_curve(19410004, mode="sym_imprint")
    b = correct_curve(19410004, mode="sym_imprint", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_bad_mode():
    try:
        correct_curve(1, mode="bogus")
        assert False
    except ValueError:
        pass
    assert len(MODES) == 6
    assert bend(np.ones((16, 16)), 0).shape == (16, 16)

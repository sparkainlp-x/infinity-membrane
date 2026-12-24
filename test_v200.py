# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from pulled_crystal import pull_crystal, crystal_offsets, pull_centres


def test_crystal_geometry():
    offs = crystal_offsets()
    assert len(offs) == 13
    assert sum(1 for _, _, v in offs if v > 0) >= 1
    assert sum(1 for _, _, v in offs if v < 0) >= 1
    cys, cxs = pull_centres()
    assert cxs.min() < 7.5 < cxs.max()
    assert float(np.min(np.hypot(cxs - 7.5, cys - 7.5))) < 1.0


def test_gated_no_damage_open_damage():
    g = pull_crystal(19310000, mode="gated")
    o = pull_crystal(19310000, mode="open")
    assert g["damage_zone"] <= 0.01
    assert o["damage_zone"] >= g["damage_zone"] + 0.05
    assert g["kept_impact"] > o["kept_impact"]


def test_sham_signs_damage():
    g = pull_crystal(19310001, mode="gated")
    s = pull_crystal(19310001, mode="sham")
    assert s["damage_zone"] >= g["damage_zone"] + 0.02


def test_accounting_identity():
    r = pull_crystal(19310002, mode="gated")
    assert r["accounting_residual"] < 1e-9
    assert r["filtered"] > 0 and r["deposited"] > 0


def test_observer_diff_zero():
    a = pull_crystal(19310003, mode="open")
    b = pull_crystal(19310003, mode="open", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_energy_monotonic_deposited():
    ds = [pull_crystal(19310004, mode="gated", energy=e)["deposited"]
          for e in (0.5, 1.0, 2.0)]
    assert ds[0] < ds[1] < ds[2]


def test_bad_mode():
    try:
        pull_crystal(1, mode="bogus")
        assert False
    except ValueError:
        pass

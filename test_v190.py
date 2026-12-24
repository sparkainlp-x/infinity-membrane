# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from energy_loop import collide_loop, loop_masks


def test_geometry():
    loop, zone = loop_masks()
    assert 0 < int(zone.sum()) < int(loop.sum()) < 256
    assert 0.10 < float(loop.mean()) < 0.60


def test_gated_no_damage_open_damage():
    g = collide_loop(19210000, mode="gated")
    o = collide_loop(19210000, mode="open")
    assert g["damage_zone"] <= 0.01
    assert o["damage_zone"] >= g["damage_zone"] + 0.05


def test_accounting_identity():
    r = collide_loop(19210001, mode="gated")
    assert r["accounting_residual"] < 1e-9
    assert r["filtered"] > 0 and r["deposited"] > 0


def test_observer_diff_zero():
    a = collide_loop(19210002, mode="open")
    b = collide_loop(19210002, mode="open", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_energy_monotonic_deposited():
    ds = [collide_loop(19210003, mode="gated", energy=e)["deposited"]
          for e in (0.5, 1.5, 3.0)]
    assert ds[0] < ds[1] < ds[2]


def test_bad_mode():
    try:
        collide_loop(1, mode="bogus")
        assert False
    except ValueError:
        pass

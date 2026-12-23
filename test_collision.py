# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from collision import collide

def test_gated_no_damage():
    r = collide(6610000, mode="gated", strong=True)
    assert r["cryst_post"] >= 0.99

def test_open_damage():
    g = collide(6610000, mode="gated", strong=True)
    o = collide(6610000, mode="open", strong=True)
    assert g["cryst_post"] - o["cryst_post"] >= 0.05

def test_energy_monotonic_deposited():
    ds = [collide(1, mode="gated", energy=e, strong=True)["deposited"]
          for e in (0.5, 1.5, 3.0)]
    assert ds[0] < ds[1] < ds[2]

def test_observer_zero():
    a = collide(7, mode="open", strong=True)
    b = collide(7, mode="open", strong=True, observer=True)
    assert a["cryst_post"] == b["cryst_post"] and b["observer_steps"] > 0

def test_recovery():
    o = collide(6610001, mode="open", strong=True)
    assert o["cryst"] >= o["cryst_post"]

def test_bad_mode():
    try:
        collide(1, mode="bogus"); assert False
    except ValueError:
        pass

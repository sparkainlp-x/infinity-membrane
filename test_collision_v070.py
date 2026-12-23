# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from collision_v070 import collide2, ShadowObserver
def test_energy(): assert collide2(1,mode="open",energy=3)["damage"]>collide2(1,mode="open",energy=.25)["damage"]
def test_gated_zero(): assert collide2(2,mode="gated")["damage"]==0
def test_nearmiss(): assert collide2(3,mode="open",b=12)["damage"]<collide2(3,mode="open",b=0)["damage"]
def test_observer():
 o=ShadowObserver(); a=collide2(4,mode="open"); b=collide2(4,mode="open",observer=o)
 assert a["cryst_post"]==b["cryst_post"]
 try: o.write(); assert False
 except PermissionError: pass
def test_radius(): assert collide2(5,mode="open",radius=9)["damage"]>collide2(5,mode="open",radius=3)["damage"]

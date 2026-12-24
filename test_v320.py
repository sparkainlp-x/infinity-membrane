# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from fail_fix import v32_one, V32_MODES
def test_modes_observer():
    for m in V32_MODES: assert v32_one(999000111,m,observer=True)["observer_diff"]==0.0
def test_align_unstarves():
    assert v32_one(999000112,"cascade_align")["kept"]>v32_one(999000112,"cascade_old")["kept"]
def test_persite_blend():
    assert v32_one(999000113,"blend_persite")["net"]>=v32_one(999000113,"blend_global")["net"]-0.05

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from fail_fix import v31_one, V31_MODES
def test_modes_observer():
    for m in V31_MODES: assert v31_one(999000111,m,observer=True)["observer_diff"]==0.0
def test_sign_flip_damage():
    assert v31_one(999000112,"none")["lost_damaged_zone"]>0.02
def test_portal_need_addressing():
    assert v31_one(999000113,"portal_only")["kept_zone"]>v31_one(999000113,"none")["kept_zone"]

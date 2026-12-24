# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from fail_fix import v33_one, V33_MODES
def test_modes_observer():
    for m in V33_MODES: assert v33_one(999000111,m,observer=True)["observer_diff"]==0.0
def test_masked_interior_exact():
    assert v33_one(999000112,"cascade_align_masked")["interior_diff"]==0.0
    assert v33_one(999000112,"cascade_align_unmasked")["interior_diff"]>0.0
def test_amp10_beats_full10():
    assert v33_one(999000113,"amp10")["net"]>v33_one(999000113,"full10")["net"]

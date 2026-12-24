# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from fail_fix import v29_one, V29_MODES
def test_modes_observer():
    for m in V29_MODES: assert v29_one(999000111,m,observer=True)["observer_diff"]==0.0
def test_amp_preserve_kept():
    assert v29_one(999000112,"amp_preserve")["kept"]>v29_one(999000112,"full10")["kept"]
def test_sham_loses():
    assert v29_one(999000113,"full10")["net"]>v29_one(999000113,"sham")["net"]

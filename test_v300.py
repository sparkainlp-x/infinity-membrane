# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from fail_fix import v30_one, V30_MODES
def test_modes_observer():
    for m in V30_MODES: assert v30_one(999000111,m,observer=True)["observer_diff"]==0.0
def test_unanimous_precision():
    r=v30_one(999000112,"unanimous"); assert r["acc_corrected"]>0.85 and 0.3<r["coverage"]<0.6
def test_unanimous_beats_sham():
    assert v30_one(999000113,"unanimous")["kept"]>v30_one(999000113,"sham_unanimous")["kept"]

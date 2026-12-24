# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from plasticity_silence import run_one, MODES
def test_modes():
    for m in MODES:
        r=run_one(20110000,m,observer=True)
        assert r["observer_diff"]==0.0 and 0<=r["kept"]<=1
def test_full_beats_sham():
    assert run_one(20110001,"full")["net"]>run_one(20110001,"sham")["net"]
def test_silence_helps():
    assert run_one(20110002,"full")["net"]>run_one(20110002,"no_silence")["net"]

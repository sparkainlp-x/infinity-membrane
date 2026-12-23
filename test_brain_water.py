# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import brain_water as bw

def test_saline_beats_dry():
    seeds = range(8810000, 8810024)
    assert bw.arm(seeds, medium="saline")["corr"] > \
        bw.arm(seeds, medium="dry")["corr"]

def test_safety_validator():
    assert bw.validate_safety({"medium": "saline"})[0]
    assert not bw.validate_safety({"stimulation_current_ma": 1})[0]
    assert not bw.validate_safety({"patient_aux_dc_ua": 11})[0]
    assert not bw.validate_safety({"patient_aux_ac_ua": 101})[0]

def test_observer_readonly():
    base = bw.run(8810000)
    flags = []
    def hook(v):
        try:
            v[0] = 9.0; flags.append(False)
        except ValueError:
            flags.append(True)
    obs = bw.run(8810000, observer_hook=hook)
    assert base["corr"] == obs["corr"] and flags == [True]

def test_electrode_geometry():
    assert len(bw.electrodes(16)) == 16
    assert len(bw.electrodes(4)) == 4

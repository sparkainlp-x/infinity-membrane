# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from confounds import (MATERIALS, aa_attenuation, alias_hz, arm,
                       bias_offset_uv, hum_conversion, run,
                       validate_confounds)
from crystal_symmetry import project_orbit


def test_alias_folding():
    assert alias_hz(60, 70) == 10.0    # mains folds onto signal
    assert alias_hz(50, 60) == 10.0
    assert alias_hz(200, 210) == 10.0  # binaural carrier folds
    assert alias_hz(60, 500) == 60.0   # no folding above Nyquist
    assert alias_hz(60, 90) == 30.0


def test_bias_offset_formula():
    assert bias_offset_uv(1.0, 1000.0) == 1.0      # 1 nA x 1 kohm
    assert bias_offset_uv(50.0, 500e3) == 25000.0   # dry, 25 mV
    assert bias_offset_uv(0.05, 5e3) == 0.25        # Ag/AgCl, pA amp


def test_hum_conversion_terms():
    # balanced + 110 dB CMRR: only the CMRR term remains
    c = hum_conversion(5e3, 5e3, 1e9, 110.0)
    assert abs(c - 10 ** (-110 / 20)) < 1e-12
    # mismatch term dominates when impedances differ
    c2 = hum_conversion(150e3, 50e3, 1e9, 110.0)
    assert c2 > 30 * c
    # leakage lowering effective input impedance raises conversion
    c3 = hum_conversion(150e3, 50e3, 1e7, 110.0)
    assert c3 > 50 * c2


def test_anti_alias_attenuation():
    assert aa_attenuation(10, 70) > 0.99       # signal passes
    assert aa_attenuation(60, 70) < 0.1        # alias source cut
    assert aa_attenuation(200, 210) < 0.05
    assert aa_attenuation(60, 500) > 0.99


def test_material_parameter_ordering():
    # synthetic orders only: polarizable/dry = larger offset,
    # drift and impedance than Ag/AgCl (assumption, not data)
    ag = MATERIALS["ag_agcl"]
    for name in ("platinum", "gold", "stainless", "dry_carbon"):
        m = MATERIALS[name]
        assert m["offset_sd_mv"] > ag["offset_sd_mv"]
        assert m["drift_uv"] > ag["drift_uv"]
        assert m["ze_ohm"] > ag["ze_ohm"]


def test_notch_above_nyquist_is_noop():
    seeds = list(range(12110000, 12110008))
    kw = dict(material="stainless", mismatch_sd=0.5,
              polarization=0, drift_scale=0, fs=70)
    a, b = arm(seeds, **kw), arm(seeds, notch_hz=60, **kw)
    assert abs(a["amp_err_rms_uv"] - b["amp_err_rms_uv"]) < 1e-9


def test_wrong_notch_leaves_hum():
    seeds = list(range(12110000, 12110008))
    kw = dict(material="stainless", mismatch_sd=0.5,
              polarization=0, drift_scale=0)
    none = arm(seeds, **kw)["hum_rms_uv"]
    wrong = arm(seeds, notch_hz=50, **kw)["hum_rms_uv"]
    right = arm(seeds, notch_hz=60, **kw)["hum_rms_uv"]
    assert wrong > 0.8 * none and right < 0.1 * none


def test_projection_spreads_bad_electrode():
    # C6 orbit projection copies one bad channel across its ring:
    # exclude bad channels BEFORE projecting (CONTROLS.md)
    vals = np.zeros(12); vals[0] = 12.0
    out = project_orbit(vals, 6, rings=2)
    assert np.allclose(out[:6], 2.0) and np.allclose(out[6:], 0.0)


def test_sham_controlled_floor():
    seeds = list(range(12110000, 12110008))
    r = arm(seeds, source_uv=0, material="stainless",
            mismatch_sd=0.5, ac_couple=True, discard_s=2,
            notch_hz=60, average_reference=True,
            ref_drift_uv=500, carrier_xtalk_uv=20,
            anti_alias=True)
    assert r["amp_rms_uv"] < 3.0 and r["corr"] == 0.0


def test_safety_validator_passive_only():
    assert validate_confounds({})[0]
    assert validate_confounds({"mode": "passive_sensing",
                               "volume_dbfs": -20,
                               "flash_hz": 0})[0]
    for bad in ({"applied_voltage_v": 1},
                {"stimulation_current_ma": 1},
                {"injected_current_ua": 5},
                {"entrainment_claim": True},
                {"healing": True},
                {"human_subject": True},
                {"ground_current_injection_ma": 1},
                {"mode": "stimulation"},
                {"volume_dbfs": 0},
                {"flash_hz": 10}):
        assert not validate_confounds(bad)[0], bad


def test_observer_readonly():
    seen = []
    run(12110000, observer_hook=lambda v: seen.append(v))
    assert len(seen) == 1 and not seen[0].flags.writeable

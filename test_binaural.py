# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from binaural import (beat_estimate, membrane_plv, ring_voltage_corr,
                      validate_binaural)


def test_beat_recovery():
    for d in (4, 10, 20, 40):
        assert abs(beat_estimate(d, seed=1, noise=0.05)["beat_hz"] - d) <= 0.5


def test_mono_null():
    assert beat_estimate(0, seed=1, noise=0.05)["peak_power_frac"] < 0.10
    assert beat_estimate(10, seed=1, noise=0.05)["peak_power_frac"] > 0.40


def test_locking():
    assert membrane_plv(1, delta_hz=10, coupling=2.0) > \
        membrane_plv(1, delta_hz=10, coupling=0.0)


def test_ring_and_observer():
    base = ring_voltage_corr(1)
    seen = []
    def hook(view):
        try:
            view[0] = 1.0
            seen.append(False)
        except ValueError:
            seen.append(True)
    assert ring_voltage_corr(1, observer_hook=hook) == base
    assert seen == [True]


def test_validator():
    assert validate_binaural({"volume_dbfs": -20, "flash_hz": 0})[0]
    assert not validate_binaural({"entrainment_claim": True})[0]
    assert not validate_binaural({"volume_dbfs": 0})[0]
    assert not validate_binaural({"flash_hz": 10})[0]
    assert not validate_binaural({"stimulation": True})[0]

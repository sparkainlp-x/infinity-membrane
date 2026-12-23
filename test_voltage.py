# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from voltage import (adc_lsb_uv, divider, johnson_uv, quantize_uv,
                     run, validate_voltage)


def test_johnson_scale():
    # 5 kohm, 100 Hz, 310 K ~ 0.09 uV rms; scales sqrt(R)
    assert abs(johnson_uv(5e3) - 0.093) < 0.005
    assert abs(johnson_uv(200e3) / johnson_uv(5e3) - np.sqrt(40)) < 0.01


def test_divider():
    assert divider(1e9, 200e3) > 0.999
    assert abs(divider(1e6, 200e3) - 1e6 / 1.2e6) < 1e-9


def test_adc_lsb():
    assert abs(adc_lsb_uv(12, 100) - 21.97) < 0.01
    assert adc_lsb_uv(24, 100) < 0.01
    assert abs(adc_lsb_uv(16, 100) / adc_lsb_uv(24, 100) - 256) < 1


def test_offset_clipping():
    vals, clipped = quantize_uv(np.zeros(4), 24, 1000.0,
                                offset_mv=100.0)
    assert clipped.all()
    vals, clipped = quantize_uv(np.array([50.0]), 24, 100.0)
    assert not clipped.any() and abs(vals[0] - 50.0) < 0.01


def test_safety_validator_passive_only():
    assert validate_voltage({})[0]
    assert validate_voltage({"mode": "passive_sensing"})[0]
    assert not validate_voltage({"applied_voltage_v": 1})[0]
    assert not validate_voltage({"stimulation_voltage_v": 1})[0]
    assert not validate_voltage({"stimulation_current_ma": 1})[0]
    assert not validate_voltage({"mode": "stimulation"})[0]
    assert not validate_voltage({"healing": True})[0]


def test_observer_readonly():
    seen = []
    run(10110000, observer_hook=lambda v: seen.append(v))
    assert len(seen) == 1 and not seen[0].flags.writeable

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from gate_sqrt import gate_sqrt, MODES, gain_sqrt, gain_pure_sqrt, gain_linear

SEEDS16 = [20010000 + i for i in range(16)]

def _mean(mode, key, seeds=SEEDS16):
    return float(np.mean([gate_sqrt(s, mode=mode)[key] for s in seeds]))

def test_gain_shapes():
    assert gain_sqrt(0.5) == 0.0
    assert gain_sqrt(0.55) == 0.0  # deadband rho<=0.10
    assert abs(gain_sqrt(1.0) - 3.5) < 1e-9
    # blend rho~0.476: sqrt opens wider than linear
    assert gain_sqrt(0.738) > gain_linear(0.738) + 0.4
    assert gain_pure_sqrt(0.738) > gain_sqrt(0.738)

def test_blend_slope_fixed():
    assert _mean("sqrt_blend50", "net_path") >= _mean("linear_blend50", "net_path") + 0.01
    assert _mean("sqrt_blend50", "lost_path") <= _mean("overstrong_blend50", "lost_path") - 0.01

def test_protection_and_h6_fail_kept():
    assert _mean("sqrt_misaligned", "lost_path") <= _mean("no_correction", "lost_path") + 0.01
    assert _mean("sqrt_misaligned", "net_path") > _mean("overstrong_misaligned", "net_path") + 0.02
    # H6 FAIL kept: pure-sqrt estimator-noise harm was only
    # ~0.001 lost, below frozen 0.005 bar (ceiling again).
    assert 0 <= _mean("pure_sqrt_misaligned", "lost_path") - _mean("sqrt_misaligned", "lost_path") < 0.005

def test_observer_and_outside():
    a = gate_sqrt(20010004, mode="sqrt_aligned")
    b = gate_sqrt(20010004, mode="sqrt_aligned", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert _mean("sqrt_aligned", "kept_outside") == _mean("no_correction", "kept_outside")

def test_bad_mode():
    try:
        gate_sqrt(1, mode="bogus"); assert False
    except ValueError:
        pass
    assert len(MODES) == 11

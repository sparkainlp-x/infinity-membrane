# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from crystal_symmetry import (project_orbit, ring_layout, run,
                              symmetric_source, validate_claim)


def test_projection_averages_orbit():
    v = np.arange(12, dtype=float)
    p = project_orbit(v, 6, rings=2)
    assert np.allclose(p[:6], v[:6].mean())
    assert np.allclose(p[6:], v[6:].mean())


def test_ring_layout_symmetric():
    pos = ring_layout(6)
    assert len(pos) == 12
    assert len(set(pos)) == 12


def test_symmetric_source_std():
    s = symmetric_source(np.random.default_rng(1), 6)
    assert abs(np.std(s) - 1.0) < 1e-6


def test_claim_validator():
    assert validate_claim({})[0]
    assert not validate_claim({"healing": True})[0]
    assert not validate_claim({"crystal_signal_source": True})[0]
    assert not validate_claim({"stimulation_current_ma": 1})[0]


def test_observer_readonly():
    seen = []
    run(9910000, symmetric=True, observer_hook=lambda v: seen.append(v))
    assert len(seen) == 1 and not seen[0].flags.writeable

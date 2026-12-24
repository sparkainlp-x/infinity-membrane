# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from serpentine_corrector import serpentine_corrector, MODES

SEEDS16 = [19610000 + i for i in range(16)]


def _mean(mode, key, seeds=SEEDS16):
    return float(np.mean([serpentine_corrector(s, mode=mode)[key]
                          for s in seeds]))


def test_geometry_and_sign_flip_damage():
    r = serpentine_corrector(19610000, mode="no_correction")
    assert 0 < r["core_sites"] < r["shell_sites"]
    assert r["shell_sites"] + r["core_sites"] < 256
    assert _mean("no_correction", "lost_damaged_shell") >= 0.05


def test_self_corrector_repairs():
    assert _mean("self_corrector", "kept_shell") > \
        _mean("no_correction", "kept_shell") + 0.05
    assert _mean("self_corrector", "lost_shell") < \
        _mean("no_correction", "lost_shell") - 0.02
    assert _mean("self_corrector", "damage_shell") < \
        _mean("no_correction", "damage_shell") - 0.05


def test_sham_loses_now():
    # v2.2 sham won; need-gated + sign-flip damage reverses it
    assert _mean("sham", "kept_shell") < \
        _mean("self_corrector", "kept_shell") - 0.02
    assert _mean("sham", "damage_shell") > \
        _mean("self_corrector", "damage_shell") + 0.05


def test_need_gate_beats_strength_gate():
    assert _mean("strength_gated", "kept_shell") < \
        _mean("self_corrector", "kept_shell") - 0.02


def test_targeting_beats_uniform_and_hollow_not_worse():
    assert _mean("uniform_need", "kept_shell") < \
        _mean("self_corrector", "kept_shell")
    assert _mean("self_corrector", "kept_shell") >= \
        _mean("filled_core", "kept_shell") - 0.01
    # hollow core untouched: identical to no_correction core
    assert _mean("self_corrector", "kept_core") == \
        _mean("no_correction", "kept_core")


def test_observer_diff_zero():
    a = serpentine_corrector(19610004, mode="self_corrector")
    b = serpentine_corrector(19610004, mode="self_corrector",
                             observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_bad_mode():
    try:
        serpentine_corrector(1, mode="bogus")
        assert False
    except ValueError:
        pass
    assert len(MODES) == 6

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from gate_law import gate_law, MODES, gain_law, gain_v25

SEEDS16 = [19910000 + i for i in range(16)]


def _mean(mode, key, seeds=SEEDS16):
    return float(np.mean([gate_law(s, mode=mode)[key]
                          for s in seeds]))


def test_gain_law_shut_at_chance_open_when_aligned():
    assert gain_law(0.5) == 0.0
    assert gain_law(0.49) == 0.0
    assert gain_law(1.0) == 3.5
    # v2.5 floor flaw, disclosed: positive gain at chance
    assert gain_v25(0.5) > 0.6


def test_aligned_repair_preserved():
    assert _mean("law_aligned", "kept_path") >= \
        _mean("v25_aligned", "kept_path") - 0.02
    assert _mean("law_aligned", "kept_path") > \
        _mean("no_correction", "kept_path") + 0.05
    assert _mean("sham_law", "kept_path") < \
        _mean("law_aligned", "kept_path") - 0.02


def test_protection_lives_on_lost_and_net():
    assert _mean("law_misaligned", "lost_path") < \
        _mean("overstrong_misaligned", "lost_path") - 0.05
    assert _mean("law_misaligned", "net_path") > \
        _mean("overstrong_misaligned", "net_path") + 0.02
    assert _mean("law_misaligned", "net_path") > \
        _mean("v25_misaligned", "net_path")
    # do-no-harm: refused help leaves kept at no-correction level
    assert _mean("law_misaligned", "kept_path") >= \
        _mean("no_correction", "kept_path") - 0.02
    assert _mean("law_misaligned", "gain") < 0.1


def test_h4_h9_fails_kept_disclosed():
    # H4 FAIL: floor harm was only ~0.011 lost, so the frozen
    # 0.02 bar exceeded the analytic ceiling (law lost cannot
    # go below no-correction lost). Direction holds, bar missed.
    assert 0 < _mean("v25_misaligned", "lost_path") - \
        _mean("law_misaligned", "lost_path") < 0.02
    # H9 FAIL: at blend50 alignment the law's slope is too
    # shallow; overstrong still wins on net. Next candidate:
    # sqrt(rho) slope, new version, fresh seeds.
    assert _mean("law_blend50", "net_path") < \
        _mean("overstrong_blend50", "net_path") - 0.02


def test_outside_untouched_exact():
    assert _mean("law_aligned", "kept_outside") == \
        _mean("no_correction", "kept_outside")


def test_observer_diff_zero():
    a = gate_law(19910004, mode="law_aligned")
    b = gate_law(19910004, mode="law_aligned", observer=True)
    assert float(np.max(np.abs(a["x_final"] - b["x_final"]))) == 0.0
    assert b["observer_steps"] > 0


def test_bad_mode():
    try:
        gate_law(1, mode="bogus")
        assert False
    except ValueError:
        pass
    assert len(MODES) == 10

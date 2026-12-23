# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import math

import numpy as np
import pytest

import formal_spec as F
import infinity as I


def test_gate_aligned_misaligned_borderline():
    assert F.gate(0.5).alignment is F.Alignment.ALIGNED
    assert F.gate(0.5).passed == 0.5
    assert F.gate(-0.5).alignment is F.Alignment.MISALIGNED
    assert F.gate(-0.5).passed == 0.0
    assert F.gate(0.0).alignment is F.Alignment.BORDERLINE
    assert F.gate(0.001, eps=0.01).alignment is F.Alignment.BORDERLINE
    assert F.gate(0.001, eps=0.01).passed == 0.0
    assert F.gate(-0.001, eps=0.01).passed == 0.0


def test_gate_legacy_equivalence_eps0():
    for s in (-2.0, -0.1, 0.0, 0.1, 2.0):
        assert F.gate(s).passed == max(s, 0.0)


@pytest.mark.parametrize("s,eps,why", [
    (math.nan, 0.0, "non_finite"), (math.inf, 0.0, "non_finite"),
    ("x", 0.0, "wrong_type"), (True, 0.0, "wrong_type"),
    (0.5, -0.1, "negative_epsilon"),
    (0.5, math.nan, "non_finite_epsilon"),
])
def test_gate_rejections_pass_nothing(s, eps, why):
    r = F.gate(s, eps)
    assert r.passed == 0.0 and r.rejection.value == why


def test_observer_channel_no_backpressure_no_feedback():
    ch = F.ObserverChannel(maxsize=2)
    for i in range(5):
        ch.emit(i)                    # never blocks, drops counted
    assert ch.dropped == 3
    seen = []
    def sink(v):
        seen.append(v)
        if v == 0:
            raise RuntimeError("sink failure isolated")
        return "ignored"
    ch.drain(sink)
    assert seen == [0, 1] and ch.sink_errors == 1


def test_observer_diff_zero_with_channel_hook():
    ch = F.ObserverChannel(maxsize=1)  # fills, drops, still no feedback
    plain = I.run(1410000, return_state=True, **I.V02_CANONICAL)
    obs = I.run(1410000, observer=True, return_state=True,
                observer_hook=lambda t, v: ch.emit((t, float(v.mean()))),
                **I.V02_CANONICAL)
    assert np.max(np.abs(obs["x"] - plain["x"])) == 0.0
    assert ch.dropped > 0


def _entry(entry_id="v0.1-H4", supersedes=None):
    return {"schema_version": "1.0", "entry_id": entry_id,
            "timestamp_utc": "2026-12-23T00:00:00Z", "version": "0.1.0",
            "hypothesis_id": "H4", "prereg_ref": "prereg_v0.1.0.md",
            "metric": "rotating-fixed cryst", "bar": ">= +0.003",
            "observed": -0.0030, "verdict": "FAIL",
            "seed_sets": ["primary", "robustness"], "commit": "532ab7d",
            "failure_mode": "rotation does not help",
            "supersedes": supersedes}


def test_negative_log_append_only_hash_chain(tmp_path):
    log = F.AppendOnlyNegativeLog(tmp_path / "neg.jsonl")
    a = log.append(_entry())
    b = log.append(_entry("v0.3-H8", supersedes="v0.1-H4"))
    assert b["prev_hash"] == a["entry_hash"]
    assert log.verify() == []
    assert not hasattr(log, "delete") and not hasattr(log, "update")
    with pytest.raises(ValueError):
        log.append(_entry())          # duplicate id rejected


def test_negative_log_tamper_detected(tmp_path):
    p = tmp_path / "neg.jsonl"
    log = F.AppendOnlyNegativeLog(p)
    log.append(_entry())
    rows = [json.loads(x) for x in p.read_text().splitlines()]
    rows[0]["observed"] = 0.999       # rewrite history attempt
    p.write_text(json.dumps(rows[0]) + "\n")
    assert any("hash" in e for e in log.verify())
    with pytest.raises(ValueError):
        log.append(_entry("new"))     # refuse append to broken log


def test_negative_entry_validator_rejects_pass_and_missing():
    e = _entry(); e["verdict"] = "PASS"
    e["prev_hash"] = F.GENESIS_HASH; e["entry_hash"] = F.entry_hash(e)
    assert F.validate_negative_entry(e)
    assert F.validate_negative_entry({"verdict": "FAIL"})

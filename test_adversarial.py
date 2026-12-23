# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Adversarial / fault-injection checks (v1.3.0-prep).

Nominal passes prove function; these prove invariants hold
under sabotage: observer throws/stalls/floods, gate fuzzing.
"""
import json
import math
import random
import time
from decimal import Decimal

import numpy as np

import formal_spec as F
import infinity as I


def _diff(hook):
    plain = I.run(1410000, return_state=True, **I.V02_CANONICAL)
    obs = I.run(1410000, observer=True, return_state=True,
                observer_hook=hook, **I.V02_CANONICAL)
    return float(np.max(np.abs(obs["x"] - plain["x"]))), obs


def test_observer_hook_throws_diff_zero():
    def boom(t, view):
        raise RuntimeError("observer sabotage")
    diff, obs = _diff(boom)
    assert diff == 0.0
    assert obs["observer_errors"] > 0  # counted, isolated


def test_observer_hook_mutation_attempt_diff_zero():
    def mutate(t, view):
        try:
            view[0, 0, 0] = 999.0     # read-only view must refuse
        except ValueError:
            pass
    diff, _ = _diff(mutate)
    assert diff == 0.0


def test_observer_channel_flood_and_stalling_sink():
    ch = F.ObserverChannel(maxsize=4)
    t0 = time.time()
    for i in range(10000):
        ch.emit(i)                    # never blocks the simulation
    assert time.time() - t0 < 1.0
    assert ch.dropped == 10000 - 4
    def stall(v):
        time.sleep(0.01)
        raise RuntimeError("sink down")
    ch.drain(stall)                   # errors isolated in drain
    assert ch.sink_errors == 4


def test_gate_fuzz_deterministic_named_buckets():
    rng = random.Random(20261223)
    cases = [None, "", "0.5", [], {}, True, False, Decimal("0.5"),
             complex(1, 1), math.nan, math.inf, -math.inf,
             0.0, -0.0, 1e-300, -1e-300, 1e308, -1e308]
    cases += [rng.uniform(-2, 2) for _ in range(500)]
    cases += [rng.choice([0.0, 1e-12, -1e-12]) for _ in range(50)]
    for s in cases:
        for eps in (0.0, 0.01, 1.0):
            r1, r2 = F.gate(s, eps), F.gate(s, eps)
            assert r1 == r2                       # deterministic
            assert math.isfinite(r1.passed)       # never leaks NaN/inf
            if r1.rejection is not None:
                assert r1.passed == 0.0 and r1.alignment is None
            elif r1.alignment is F.Alignment.ALIGNED:
                assert r1.passed == float(s) > eps
            else:  # misaligned or named borderline: passes nothing
                assert r1.passed == 0.0
                assert r1.alignment in (F.Alignment.MISALIGNED,
                                        F.Alignment.BORDERLINE)


def test_gate_threshold_adjacent_is_borderline_not_leak():
    eps = 0.01
    for s in (eps, -eps, eps - 1e-15, -eps + 1e-15, 0.0):
        r = F.gate(s, eps)
        assert r.alignment is F.Alignment.BORDERLINE
        assert r.passed == 0.0
    assert F.gate(eps + 1e-9, eps).alignment is F.Alignment.ALIGNED


def test_negative_log_reorder_and_delete_detected(tmp_path):
    p = tmp_path / "neg.jsonl"
    log = F.AppendOnlyNegativeLog(p)
    base = {"schema_version": "1.0", "timestamp_utc": "2026-12-23T00:00:00Z",
            "version": "1.3.0-prep", "hypothesis_id": "HX",
            "prereg_ref": "prereg_v0.1.0.md", "metric": "m",
            "bar": ">= 0", "observed": -1.0, "verdict": "FAIL",
            "seed_sets": ["primary"], "commit": "41baa10",
            "failure_mode": "adversarial test", "supersedes": None}
    log.append({**base, "entry_id": "a"})
    log.append({**base, "entry_id": "b"})
    lines = p.read_text().splitlines()
    p.write_text("\n".join(reversed(lines)) + "\n")   # reorder
    assert log.verify()
    p.write_text(lines[1] + "\n")                     # delete first
    assert log.verify()
    p.write_text("\n".join(lines) + "\n" + lines[0] + "\n")  # replay
    assert log.verify()


def test_sample_negative_log_verifies():
    log = F.AppendOnlyNegativeLog("negative_log.jsonl")
    assert log.verify() == []
    assert len(log.entries()) >= 3
    assert all(e["verdict"] in ("FAIL", "INCONCLUSIVE")
               for e in log.entries())


def test_citation_and_manifest_present():
    cff = open("CITATION.cff").read()
    assert "25546972" in cff and "separate" in cff.lower()
    assert "doi:" not in cff.lower().split("references")[0]
    manifest = open("MANIFEST.sha256").read()
    for name in ("formal_spec.py", "verify_log.py", "CITATION.cff",
                 "negative_log.jsonl"):
        assert name in manifest

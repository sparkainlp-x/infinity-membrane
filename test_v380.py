# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from observer_noise import v38_one, V38_MODES

def test_readonly_invariant_all_noise():
    for m in V38_MODES:
        if m == "leaky": continue
        r = v38_one(999000381, m)
        assert r["state_diff"] == 0.0 and r["net_diff"] == 0.0
        assert r["trace_ok"] == 1.0 and r["tamper_detected"] == 1.0

def test_noiseless_exact_and_noise_degrades():
    assert v38_one(999000382, "obs_s0")["est_err"] == 0.0
    seeds = range(999000390, 999000398)
    lo = sum(v38_one(s, "obs_s01")["est_acc"] for s in seeds)
    hi = sum(v38_one(s, "obs_s10")["est_acc"] for s in seeds)
    assert hi < lo

def test_denoised_recovers_sham_chance():
    seeds = range(999000400, 999000408)
    den = sum(v38_one(s, "denoised_s10")["est_acc"] for s in seeds)
    raw = sum(v38_one(s, "obs_s10")["est_acc"] for s in seeds)
    sham = sum(v38_one(s, "sham_obs")["est_acc"] for s in seeds) / 8
    assert den > raw and sham < 0.60

def test_leaky_breaks_invariant_and_hurts():
    r = v38_one(999000383, "leaky")
    base = v38_one(999000383, "no_observer")
    assert r["state_diff"] >= 0.05
    assert r["net"] < base["net"]

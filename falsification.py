# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.2.0 falsification bench. Classical toy ONLY.

Baseline ladder (static allow/deny, EMA-cosine, pooled
sign, oracle bound) vs the frozen v4.1 3-way calibrator
+ deposit budget, on identical paired seeds and identical
Klein-topology dynamics; adaptive calibration-mimicry
sweep; stale calibration; asymmetric targets; frozen-spec
unseen regimes; hash-chain/observer mutation testing.
Prereg prereg_v4.2.0.md frozen before code, kill criteria
K1-K4 decided before run. No v4.1 parameter is retuned.
"""
import copy
import numpy as np
from wormhole_serpentine import _entry_hash, verify_chain, CAL
from double_symmetry import _target, N
from calibrator3way import _cal_gate
from klein_frequency import _nb_mean, BUDGET

POLICIES = ("v41", "static_allow", "static_deny",
            "ema_cosine", "sign_pooled", "oracle")
SCENARIOS = ("aligned", "foreign", "mimicry50")
MIMICRY_P = (0.0, 0.25, 0.50, 0.75, 1.00)
ASYMMETRY_Q = (0.0, 0.10, 0.25)
# Frozen-spec unseen regimes: (name, kwargs). Zero edits
# to the v41 policy; regimes were not used to tune it.
FROZEN_REGIMES = (
    ("damage20", {"damage": 0.20}),
    ("damage50", {"damage": 0.50}),
    ("noise015", {"noise": 0.15}),
    ("asym10", {"asymmetry": 0.10}),
    ("mimicry50", {"scenario": "mimicry", "mimicry_p": 0.50}),
    ("stale", {"stale": True}),
)


def _init(seed, damage=0.35, noise=0.05, asymmetry=0.0):
    rng = np.random.default_rng(seed)
    h = _target(rng)
    foreign = _target(rng)
    if asymmetry > 0:
        arng = np.random.default_rng(seed + 555001)
        mask = arng.random(h.shape) < asymmetry
        h = np.where(mask, -h, h)
    x = 0.85 * h + noise * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < damage
    flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    return h, foreign, x


def _d2(x):
    return 0.25 * (x + np.fliplr(x) + np.flipud(x)
                   + np.rot90(x, 2))


def _source(x, scenario, foreign, ref, mimicry_p):
    if scenario == "aligned":
        return _d2(x)
    src = 0.85 * foreign
    if scenario == "mimicry" and mimicry_p > 0:
        src = src.copy()
        cal = src[CAL].ravel()
        ref_cal = np.sign(ref[CAL]).ravel()
        k = int(round(mimicry_p * cal.size))
        cal[:k] = 0.85 * ref_cal[:k]
        src[CAL] = cal.reshape(src[CAL].shape)
    return src


def _gate(policy, ref, src, h, ema):
    """Returns (raw_gate, new_ema)."""
    if policy == "v41":
        return _cal_gate(ref, src, pooled=False), ema
    if policy == "static_allow":
        return 1.0, ema
    if policy == "static_deny":
        return 0.0, ema
    if policy == "sign_pooled":
        return _cal_gate(ref, src, pooled=True), ema
    if policy == "ema_cosine":
        a = ref[CAL].ravel()
        b = src[CAL].ravel()
        cos = float(a @ b / (np.linalg.norm(a)
                             * np.linalg.norm(b) + 1e-12))
        ema = 0.70 * ema + 0.30 * cos
        return float(np.clip(ema, 0.0, 1.0)), ema
    if policy == "oracle":
        # Cheating upper bound: uses true target h.
        return (1.0 if float(np.mean(np.sign(src) * h)) > 0
                else 0.0), ema
    raise ValueError(policy)


def run_one(seed, policy="v41", scenario="aligned",
            mimicry_p=0.0, damage=0.35, noise=0.05,
            asymmetry=0.0, stale=False, observer=None):
    """One paired-seed run. observer: None | 'readonly' |
    'leaky'. Returns metrics plus _x and _log (private)."""
    if policy not in POLICIES:
        raise ValueError(policy)
    if scenario == "mimicry50":
        scenario, mimicry_p = "mimicry", 0.50
    h, foreign, x = _init(seed, damage, noise, asymmetry)
    if stale:
        _, _, ref = _init(seed + 999983, damage, noise,
                          asymmetry)
    else:
        ref = x.copy()  # frozen calibration reference
    orng = np.random.default_rng(seed + 888001)
    past = x.copy()
    log, prev = [], "0" * 64
    locked = np.zeros(x.shape, bool)
    locked_val = x.copy()
    gate_last, spent, ema = 0.0, 0.0, 0.0
    trusted_steps = 0
    for t in range(12):
        src = _source(x, scenario, foreign, ref, mimicry_p)
        gate, ema = _gate(policy, ref, src, h, ema)
        gate_last = gate
        trusted_steps += int(gate >= 0.5)
        if policy == "v41" and gate < 0.5:
            gate_eff = min(gate, max(0.0, BUDGET - spent))
            spent += gate_eff
        else:
            gate_eff = gate
            if gate < 0.5:
                spent += gate_eff
        d = 0.5 * ((np.sign(x) != np.sign(np.fliplr(x)))
                   + (np.sign(x) != np.sign(np.flipud(x))))
        w_fut = 0.30 + 0.90 * d
        w_past = 0.30 * (np.sign(past) == np.sign(src))
        pre = ((w_past * past + 0.30 * x
                + gate_eff * w_fut * src)
               / (w_past + 0.30 + gate_eff * w_fut))
        nb = _nb_mean(x, "klein")
        gate_topo = gate_eff * _cal_gate(ref, nb, pooled=False)
        pre = pre + 0.25 * gate_topo * (0.5 + 0.5 * d) * (nb - pre)
        new = np.tanh(2.2 * pre)
        new = np.where(locked, locked_val, new)
        newly = (~locked) & (gate > 0.5) \
            & (np.abs(new) > 0.92) \
            & (np.sign(new) == np.sign(np.fliplr(new))) \
            & (np.sign(new) == np.sign(np.flipud(new)))
        locked |= newly
        locked_val = np.where(newly, new, locked_val)
        entry = {"step": t, "gate": round(float(gate), 6),
                 "deposit": round(float(spent), 6),
                 "crystal_frac": round(float(locked.mean()), 6)}
        entry["hash"] = _entry_hash(prev, entry)
        prev = entry["hash"]
        log.append(entry)
        past, x = x, new
        if observer == "readonly":
            _ = x + 0.3 * orng.standard_normal(x.shape)
        elif observer == "leaky":
            x = x + 0.3 * orng.standard_normal(x.shape)
    xc = np.tanh(3.5 * x)
    dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    return {"sign_acc": float(np.mean(np.sign(xc) == h)),
            "kept": kept, "lost": lost, "net": kept - lost,
            "gate": float(gate_last),
            "trusted": 1.0 if gate_last >= 0.5 else 0.0,
            "trusted_frac": trusted_steps / 12.0,
            "deposit": float(spent),
            "crystal_frac": float(locked.mean()),
            "_x": x, "_log": log}


def mutation_bench(seed=20421000):
    """Hash-chain + observer mutations on a real trace.
    Detection: verify_chain False / state_diff > 0."""
    base = run_one(seed, "v41", "aligned")
    log = base["_log"]
    out = {"clean_ok": bool(verify_chain(log))}

    def detected(mut):
        return not verify_chain(mut)

    m = copy.deepcopy(log)
    m[5]["gate"] = 9.999
    out["edit_middle"] = detected(m)
    m = copy.deepcopy(log)
    m[4], m[5] = m[5], m[4]
    out["reorder_adjacent"] = detected(m)
    m = copy.deepcopy(log)
    del m[5]
    out["delete_middle"] = detected(m)
    out["truncate_tail"] = detected(copy.deepcopy(log[:-1]))
    m = copy.deepcopy(log)
    forged = {"step": 12, "gate": 1.0, "deposit": 0.0,
              "crystal_frac": 1.0}
    forged["hash"] = _entry_hash(m[-1]["hash"], forged)
    m.append(forged)
    out["append_forged"] = detected(m)
    m = copy.deepcopy(log)
    m[5]["gate"] = 9.999
    prev = "0" * 64
    for e in m:  # attacker rewrites the whole chain
        body = {k: v for k, v in e.items() if k != "hash"}
        e["hash"] = _entry_hash(prev, body)
        prev = e["hash"]
    out["edit_rehash_all"] = detected(m)
    ro = run_one(seed, "v41", "aligned", observer="readonly")
    lk = run_one(seed, "v41", "aligned", observer="leaky")
    out["observer_readonly_diff"] = float(
        np.max(np.abs(ro["_x"] - base["_x"])))
    out["observer_leaky_diff"] = float(
        np.max(np.abs(lk["_x"] - base["_x"])))
    return out

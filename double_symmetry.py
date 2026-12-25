# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v3.9.0 double symmetry correction. Classical toy ONLY:
correction source averaged over both mirror axes (D2 group).
Target exactly doubly symmetric by construction (disclosed).
Observer noise read-only (v3.8 channel). Prereg frozen."""
import numpy as np
from wormhole_serpentine import _entry_hash, verify_chain, _law_gate, CAL

V39_MODES = ("double", "single_lr", "single_ud", "sequential",
             "sham", "foreign_gated", "foreign_open",
             "no_correction", "double_obs")
N = 16

def _target(rng):
    q = np.where(rng.random((N // 2, N // 2)) < 0.5, -1.0, 1.0)
    return np.block([[q, np.fliplr(q)], [np.flipud(q), np.rot90(q, 2)]])

def _source(x, mode, seed, t, foreign):
    if mode in ("double", "double_obs"):
        return 0.25 * (x + np.fliplr(x) + np.flipud(x)
                       + np.rot90(x, 2))
    if mode == "single_lr":
        return 0.5 * (x + np.fliplr(x))
    if mode == "single_ud":
        return 0.5 * (x + np.flipud(x))
    if mode == "sequential":
        y = 0.5 * (x + np.fliplr(x))
        return 0.5 * (y + np.flipud(y))
    if mode == "sham":
        src = 0.25 * (x + np.fliplr(x) + np.flipud(x)
                      + np.rot90(x, 2))
        flat = src.ravel().copy(); signs = np.sign(flat)
        np.random.default_rng(seed + 777001 + t).shuffle(signs)
        return (signs * np.abs(flat)).reshape(x.shape)
    if mode in ("foreign_gated", "foreign_open"):
        return 0.85 * foreign
    return x.copy()

def _run(seed, mode):
    rng = np.random.default_rng(seed)
    h = _target(rng); foreign = _target(rng)
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    orng = np.random.default_rng(seed + 888001)
    past = x.copy(); log = []; prev = "0" * 64
    locked = np.zeros(x.shape, bool); locked_val = x.copy()
    gate_last = 0.0; reads = []
    for t in range(12):
        src = _source(x, mode, seed, t, foreign)
        gate, a = _law_gate(x, src)
        if mode == "foreign_open":
            gate = 1.0
        if mode == "no_correction":
            gate = 0.0
        gate_last = gate
        # disagreement across both axes drives dosing
        d = 0.5 * ((np.sign(x) != np.sign(np.fliplr(x)))
                   + (np.sign(x) != np.sign(np.flipud(x))))
        w_fut = 0.30 + 0.90 * d
        w_past = 0.30 * (np.sign(past) == np.sign(src))
        pre = ((w_past * past + 0.30 * x + gate * w_fut * src)
               / (w_past + 0.30 + gate * w_fut))
        new = np.tanh(2.2 * pre)
        new = np.where(locked, locked_val, new)
        newly = (~locked) & (np.abs(new) > 0.92) & \
            (np.sign(new) == np.sign(np.fliplr(new))) & \
            (np.sign(new) == np.sign(np.flipud(new)))
        locked |= newly; locked_val = np.where(newly, new, locked_val)
        entry = {"step": t, "gate": round(gate, 6),
                 "crystal_frac": round(float(locked.mean()), 6),
                 "sym_lr": round(float(np.mean(
                     np.abs(new - np.fliplr(new)))), 6),
                 "sym_ud": round(float(np.mean(
                     np.abs(new - np.flipud(new)))), 6)}
        entry["hash"] = _entry_hash(prev, entry); prev = entry["hash"]
        log.append(entry); past, x = x, new
        if mode == "double_obs":
            reads.append(x + 0.3 * orng.standard_normal(x.shape))
    xc = np.tanh(3.5 * x); dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    acc = float(np.mean(np.sign(xc) == h))
    if reads:
        y = np.mean(reads[-4:], axis=0)
        est_acc = float(np.mean(np.sign(y) == h))
    else:
        est_acc = acc
    tampered = [dict(e) for e in log]
    if tampered:
        tampered[0]["gate"] = 9.999
    return {"sign_acc": acc, "kept": kept, "lost": lost,
            "net": kept - lost,
            "sym_lr": float(np.mean(np.abs(x - np.fliplr(x)))),
            "sym_ud": float(np.mean(np.abs(x - np.flipud(x)))),
            "gate": gate_last, "crystal_frac": float(locked.mean()),
            "est_acc": est_acc, "est_err": abs(est_acc - acc),
            "trace_ok": 1.0 if verify_chain(log) else 0.0,
            "tamper_detected": 1.0 if (log and not verify_chain(tampered)) else 0.0,
            "_x": x}

def v39_one(seed, mode="double"):
    if mode not in V39_MODES:
        raise ValueError(mode)
    r = _run(seed, mode)
    base = _run(seed, "double")
    r["state_diff"] = float(np.max(np.abs(r.pop("_x") - base["_x"])))
    r["observer_diff"] = r["state_diff"] if mode == "double_obs" else 0.0
    return r

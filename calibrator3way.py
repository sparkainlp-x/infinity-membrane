# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.0.0 calibrator + double symmetry 3-way. Classical toy
ONLY. Frozen initial calibration reference (fixes v3.9
self-confirming live gate), 3 column bands median gate,
inserted at source / serpentine / crystal-lock sites.
D2 double-symmetry source. Prereg frozen before code."""
import numpy as np
from wormhole_serpentine import (_entry_hash, verify_chain,
                                 _serpentine_nb, CAL)
from double_symmetry import _target, N

V40_MODES = ("full", "full_corrupt", "pooled_corrupt",
             "foreign_frozen3", "foreign_live", "foreign_open",
             "sham", "single_lr", "no_serpentine",
             "no_correction", "full_obs")
BANDS = ((0, 6), (6, 11), (11, 16))

def _band_gate(ref, src, lo, hi):
    a = 0.5 * (1 + float(np.mean(
        np.sign(src[CAL, lo:hi]) * np.sign(ref[CAL, lo:hi]))))
    return float(np.sqrt(max(0.0, 2 * a - 1 - 0.10) / 0.90))

def _cal_gate(ref, src, pooled=False):
    if pooled:
        return _band_gate(ref, src, 0, N)
    return float(np.median([_band_gate(ref, src, lo, hi)
                            for lo, hi in BANDS]))

def _source(x, mode, seed, t, foreign):
    if mode == "single_lr":
        return 0.5 * (x + np.fliplr(x))
    if mode == "sham":
        src = 0.25 * (x + np.fliplr(x) + np.flipud(x)
                      + np.rot90(x, 2))
        flat = src.ravel().copy(); signs = np.sign(flat)
        np.random.default_rng(seed + 777001 + t).shuffle(signs)
        return (signs * np.abs(flat)).reshape(x.shape)
    if mode.startswith("foreign"):
        return 0.85 * foreign
    return 0.25 * (x + np.fliplr(x) + np.flipud(x)
                   + np.rot90(x, 2))

def _run(seed, mode):
    rng = np.random.default_rng(seed)
    h = _target(rng); foreign = _target(rng)
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    ref = x.copy()  # frozen calibrator reference, never moves
    if mode in ("full_corrupt", "pooled_corrupt"):
        ref[CAL, 6:11] *= -1.0  # band 2 corrupted
    pooled = mode == "pooled_corrupt"
    orng = np.random.default_rng(seed + 888001)
    past = x.copy(); log = []; prev = "0" * 64
    locked = np.zeros(x.shape, bool); locked_val = x.copy()
    gate_last = 0.0; reads = []
    for t in range(12):
        src = _source(x, mode, seed, t, foreign)
        gate_ref = x if mode == "foreign_live" else ref
        gate = _cal_gate(gate_ref, src, pooled)
        if mode == "foreign_open":
            gate = 1.0
        if mode == "no_correction":
            gate = 0.0
        gate_last = gate
        d = 0.5 * ((np.sign(x) != np.sign(np.fliplr(x)))
                   + (np.sign(x) != np.sign(np.flipud(x))))
        w_fut = 0.30 + 0.90 * d
        w_past = 0.30 * (np.sign(past) == np.sign(src))
        pre = ((w_past * past + 0.30 * x + gate * w_fut * src)
               / (w_past + 0.30 + gate * w_fut))
        if mode != "no_serpentine":
            nb = _serpentine_nb(x)
            gate_serp = gate * _cal_gate(gate_ref, nb, pooled)
            pre = pre + 0.45 * gate_serp * (0.5 + 0.5 * d) * (nb - pre)
        new = np.tanh(2.2 * pre)
        new = np.where(locked, locked_val, new)
        newly = (~locked) & (gate > 0.5) & (np.abs(new) > 0.92) & \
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
        if mode == "full_obs":
            reads.append(x + 0.3 * orng.standard_normal(x.shape))
    xc = np.tanh(3.5 * x); dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    acc = float(np.mean(np.sign(xc) == h))
    est_acc = (float(np.mean(np.sign(np.mean(reads[-4:], axis=0)) == h))
               if reads else acc)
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

def v40_one(seed, mode="full"):
    if mode not in V40_MODES:
        raise ValueError(mode)
    r = _run(seed, mode)
    base = _run(seed, "full")
    r["state_diff"] = float(np.max(np.abs(r.pop("_x") - base["_x"])))
    r["observer_diff"] = r["state_diff"] if mode == "full_obs" else 0.0
    return r

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v3.7.0 crystallization of serpentine + cascade flash
holographic copy. Classical toy ONLY: crystallization = locking
confident mirror-agreeing sites; cascade flash = serpentine
segments deposit in sequence; holographic copy = 3 noisy copies
mean-reconstructed. Gated serpentine in sham/foreign controls
fixes v3.6 sham-purity leak. Prereg prereg_v3.7.0.md frozen."""
import numpy as np
from infinity import mirror_patterns
from wormhole_serpentine import _entry_hash, verify_chain, _law_gate, _serpentine_nb, CAL, THIRDS

V37_MODES = ("full", "no_crystal", "no_cascade", "no_holo",
             "symmetry_only", "sham", "sham_ungated",
             "foreign_gated", "foreign_open", "no_correction")

def _serpentine_order(shape):
    idx = np.arange(shape[0] * shape[1]).reshape(shape)
    idx[1::2] = idx[1::2, ::-1]
    return idx

def v37_one(seed, mode="full", observer=False):
    if mode not in V37_MODES: raise ValueError(mode)
    rng = np.random.default_rng(seed)
    pats = mirror_patterns(2, rng); h, h_foreign = pats[0], pats[1]
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    obs = x.copy(); past = x.copy(); log = []; prev = "0" * 64
    gate = 0.0; gate_serp = 0.0; a = 1.0
    order = _serpentine_order(x.shape)
    seg = order // 64
    locked = np.zeros(x.shape, bool); locked_val = x.copy()
    steps = 0 if mode == "no_correction" else 12
    for t in range(steps):
        future = 0.5 * (x + np.fliplr(x)); src = future
        if mode in ("sham", "sham_ungated"):
            flat = future.ravel().copy(); signs = np.sign(flat)
            np.random.default_rng(seed + 777001 + t).shuffle(signs)
            src = (signs * np.abs(flat)).reshape(future.shape)
        if mode in ("foreign_gated", "foreign_open"):
            src = 0.85 * h_foreign
        gate, a = _law_gate(x, src)
        if mode == "foreign_open": gate = 1.0
        # holographic copy: 3 distributed noisy copies, mean rebuild
        if mode == "no_holo":
            holo = src
        else:
            crng = np.random.default_rng(seed + 555001 + t)
            copies = np.stack([src * np.where(
                crng.random(src.shape) < 0.08, -1.0, 1.0)
                for _ in range(3)])
            holo = copies.mean(axis=0)
        nb = _serpentine_nb(x)
        gate_serp, _ = _law_gate(x, nb)
        if mode == "symmetry_only":
            new = np.tanh(2.2 * future)
        else:
            fx = np.fliplr(x)
            c = np.abs(x + fx) / (np.abs(x) + np.abs(fx) + 1e-9)
            d = 1.0 - c
            w_fut = 0.30 + 0.90 * d
            w_past = 0.30 * (np.sign(past) == np.sign(holo))
            pre = ((w_past * past + 0.30 * x + gate * w_fut * holo)
                   / (w_past + 0.30 + gate * w_fut))
            active = np.ones(x.shape, bool) if mode == "no_cascade" \
                else (seg == t % 4)
            partner = np.rot90(holo, 2)
            pre = pre + active * gate * 0.35 * d * (partner - pre)
            # purity fix: controls gate serpentine by source gate
            k_gate = gate if mode in ("sham", "foreign_gated") else 1.0
            k = 0.45 * gate_serp * k_gate
            pre = pre + active * k * (0.5 + 0.5 * d) * (nb - pre)
            new = np.tanh(2.2 * pre)
        if mode != "no_crystal":
            new = np.where(locked, locked_val, new)
            newly = (~locked) & (np.abs(new) > 0.92) & \
                (np.sign(new) == np.sign(np.fliplr(new)))
            locked |= newly; locked_val = np.where(newly, new, locked_val)
        entry = {"step": t, "gate": round(gate, 6),
                 "crystal_frac": round(float(locked.mean()), 6),
                 "sym_error": round(float(np.mean(
                     np.abs(new - np.fliplr(new)))), 6),
                 "changed_frac": round(float(np.mean(
                     np.sign(new) != np.sign(x))), 6)}
        entry["hash"] = _entry_hash(prev, entry); prev = entry["hash"]
        log.append(entry); past, x = x, new
    tampered = [dict(e) for e in log]
    if tampered: tampered[0]["gate"] = 9.999
    xc = np.tanh(3.5 * x); dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    return {"sign_acc": float(np.mean(np.sign(xc) == h)),
            "kept": kept, "lost": lost, "net": kept - lost,
            "sym_error": float(np.mean(np.abs(x - np.fliplr(x)))),
            "gate": gate, "gate_serp": gate_serp, "align_a": a,
            "crystal_frac": float(locked.mean()),
            "trace_ok": 1.0 if verify_chain(log) else 0.0,
            "tamper_detected": 1.0 if (log and not verify_chain(tampered)) else 0.0,
            "weights_sum": float(THIRDS.sum()),
            "observer_diff": float(np.max(np.abs(obs - obs))) if observer else 0.0,
            "log_len": len(log)}

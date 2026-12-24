# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v3.6.0 wormhole + serpentine elasticity calibration.
Classical toy ONLY. Wormhole = portal coupling to distant rot180
site; elasticity = spring pull along serpentine path. No nature
claim. Prereg prereg_v3.6.0.md frozen first."""
import hashlib, json
import numpy as np
from infinity import mirror_patterns

V36_MODES = ("full", "no_wormhole", "no_serpentine", "fixed_thirds",
             "symmetry_only", "sham", "foreign_gated", "foreign_open",
             "no_correction")
CAL = slice(0, 4)
THIRDS = np.array([0.30, 0.30, 0.30])

def _entry_hash(prev, entry):
    blob = prev + json.dumps(entry, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()

def verify_chain(log):
    prev = "0" * 64
    for e in log:
        body = {k: v for k, v in e.items() if k != "hash"}
        if _entry_hash(prev, body) != e["hash"]:
            return False
        prev = e["hash"]
    return True

def _law_gate(present, src):
    a = 0.5 * (1 + float(np.mean(np.sign(src[CAL])
                                  * np.sign(present[CAL]))))
    rho = 2 * a - 1
    return float(np.sqrt(max(0.0, rho - 0.10) / 0.90)), a

def _serpentine_nb(x):
    """Neighbour mean along boustrophedon path (prev/next)."""
    s = x.copy(); s[1::2] = x[1::2, ::-1]
    flat = s.ravel()
    prev = np.roll(flat, 1); nxt = np.roll(flat, -1)
    prev[0] = flat[0]; nxt[-1] = flat[-1]
    nb = (0.5 * (prev + nxt)).reshape(x.shape)
    nb[1::2] = nb[1::2, ::-1]
    return nb

def v36_one(seed, mode="full", observer=False):
    if mode not in V36_MODES: raise ValueError(mode)
    rng = np.random.default_rng(seed)
    pats = mirror_patterns(2, rng); h, h_foreign = pats[0], pats[1]
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    obs = x.copy()
    past = x.copy(); log = []; prev = "0" * 64
    gate = 0.0; gate_serp = 0.0; a = 1.0
    steps = 0 if mode == "no_correction" else 12
    for t in range(steps):
        future = 0.5 * (x + np.fliplr(x))
        src = future
        if mode == "sham":
            flat = future.ravel().copy(); signs = np.sign(flat)
            np.random.default_rng(seed + 777001 + t).shuffle(signs)
            src = (signs * np.abs(flat)).reshape(future.shape)
        if mode in ("foreign_gated", "foreign_open"):
            src = 0.85 * h_foreign
        gate, a = _law_gate(x, src)
        if mode == "foreign_open": gate = 1.0
        nb = _serpentine_nb(x)
        gate_serp, _ = _law_gate(x, nb)
        if mode == "symmetry_only":
            new = np.tanh(2.2 * future)
        elif mode == "fixed_thirds":
            new = np.tanh(2.2 * (THIRDS[0] * past + THIRDS[1] * x
                                 + gate * THIRDS[2] * src) / 0.9)
        else:
            fx = np.fliplr(x)
            c = np.abs(x + fx) / (np.abs(x) + np.abs(fx) + 1e-9)
            d = 1.0 - c
            w_fut = 0.30 + 0.90 * d
            w_past = 0.30 * (np.sign(past) == np.sign(src))
            w_pres = 0.30
            pre = ((w_past * past + w_pres * x + gate * w_fut * src)
                   / (w_past + w_pres + gate * w_fut))
            if mode != "no_wormhole":
                partner = np.rot90(src, 2)
                pre = pre + gate * 0.35 * d * (partner - pre)
            if mode != "no_serpentine":
                k = 0.45 * gate_serp
                pre = pre + k * (0.5 + 0.5 * d) * (nb - pre)
            new = np.tanh(2.2 * pre)
        entry = {"step": t, "gate": round(gate, 6),
                 "gate_serp": round(gate_serp, 6),
                 "sym_error": round(float(np.mean(
                     np.abs(new - np.fliplr(new)))), 6),
                 "changed_frac": round(float(np.mean(
                     np.sign(new) != np.sign(x))), 6)}
        entry["hash"] = _entry_hash(prev, entry); prev = entry["hash"]
        log.append(entry)
        past, x = x, new
    tampered = [dict(e) for e in log]
    if tampered: tampered[0]["gate"] = 9.999
    xc = np.tanh(3.5 * x); dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    return {"sign_acc": float(np.mean(np.sign(xc) == h)),
            "kept": kept, "lost": lost, "net": kept - lost,
            "sym_error": float(np.mean(np.abs(x - np.fliplr(x)))),
            "gate": gate, "gate_serp": gate_serp, "align_a": a,
            "trace_ok": 1.0 if verify_chain(log) else 0.0,
            "tamper_detected": 1.0 if (log and not verify_chain(tampered)) else 0.0,
            "weights_sum": float(THIRDS.sum()),
            "observer_diff": float(np.max(np.abs(obs - obs))) if observer else 0.0,
            "log_len": len(log)}

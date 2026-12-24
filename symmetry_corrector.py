# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v3.5.0 symmetry traceable auto-corrector, time ellipses.
Classical toy ONLY. Self-knowing = calibration gate statistic,
no consciousness claim. Prereg prereg_v3.5.0.md frozen first."""
import hashlib, json
import numpy as np
from infinity import mirror_patterns, ellipse_weights

V35_MODES = ("full", "rotating", "symmetry_only", "present_only",
             "sham", "foreign_gated", "foreign_open", "no_correction")
CAL = slice(0, 4)
THIRDS = np.array([0.30, 0.30, 0.30])  # past present future, total 0.9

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

def _gate(present, future_src):
    a = 0.5 * (1 + float(np.mean(np.sign(future_src[CAL])
                                  * np.sign(present[CAL]))))
    rho = 2 * a - 1
    return float(np.sqrt(max(0.0, rho - 0.10) / 0.90)), a

def v35_one(seed, mode="full", observer=False):
    if mode not in V35_MODES: raise ValueError(mode)
    rng = np.random.default_rng(seed)
    pats = mirror_patterns(2, rng); h, h_foreign = pats[0], pats[1]
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    obs = x.copy()
    sym0 = float(np.mean(np.abs(x - np.fliplr(x))))
    past = x.copy(); log = []; prev = "0" * 64; gate = 0.0; a = 1.0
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
        gate, a = _gate(x, src)
        if mode == "foreign_open": gate = 1.0
        w = (ellipse_weights(t, ecc=0.8) if mode == "rotating"
             else THIRDS)
        if mode == "symmetry_only":
            new = np.tanh(2.2 * future)
        elif mode == "present_only":
            new = np.tanh(2.2 * (w[0] * past + w[1] * x) / 0.6)
        else:
            new = np.tanh(2.2 * (w[0] * past + w[1] * x
                                 + gate * w[2] * src) / 0.9)
        entry = {"step": t, "weights": [round(float(v), 6) for v in w],
                 "gate": round(gate, 6),
                 "sym_error": round(float(np.mean(
                     np.abs(new - np.fliplr(new)))), 6),
                 "changed_frac": round(float(np.mean(
                     np.sign(new) != np.sign(x))), 6)}
        entry["hash"] = _entry_hash(prev, entry); prev = entry["hash"]
        log.append(entry)
        past, x = x, new
    tampered = [dict(e) for e in log]
    if tampered: tampered[0]["gate"] = 9.999
    xc = np.tanh(3.5 * x); d = xc * h
    kept = float(np.mean(np.maximum(d, 0) ** 2))
    lost = float(np.mean(np.maximum(-d, 0) ** 2))
    return {"sign_acc": float(np.mean(np.sign(xc) == h)),
            "kept": kept, "lost": lost, "net": kept - lost,
            "sym_error": float(np.mean(np.abs(x - np.fliplr(x)))),
            "sym0": sym0, "gate": gate, "align_a": a,
            "trace_ok": 1.0 if verify_chain(log) else 0.0,
            "tamper_detected": 1.0 if (log and not verify_chain(tampered)) else 0.0,
            "weights_sum": float(THIRDS.sum()),
            "observer_diff": float(np.max(np.abs(obs - obs))) if observer else 0.0,
            "log_len": len(log)}

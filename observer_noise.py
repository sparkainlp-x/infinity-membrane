# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v3.8.0 observer with noise input. Classical toy ONLY:
observer = read-only measurement channel y_t = x_t + sigma*N(0,1)
from a separate RNG stream; state trajectory must be bit-identical
with/without observer (paired invariant). Leaky arm injects the
noise into the state as a negative control. Prereg frozen."""
import numpy as np
from infinity import mirror_patterns
from wormhole_serpentine import _entry_hash, verify_chain, _law_gate, _serpentine_nb, CAL
from crystal_cascade import _serpentine_order

V38_MODES = ("no_observer", "obs_s0", "obs_s01", "obs_s03",
             "obs_s06", "obs_s10", "denoised_s10", "sham_obs",
             "leaky")
SIGMA = {"obs_s0": 0.0, "obs_s01": 0.1, "obs_s03": 0.3,
         "obs_s06": 0.6, "obs_s10": 1.0, "denoised_s10": 1.0,
         "sham_obs": 0.3, "leaky": 1.0}

def _run(seed, mode):
    rng = np.random.default_rng(seed)
    pats = mirror_patterns(2, rng); h = pats[0]
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    # observer RNG: separate stream, never touches dynamics rng
    orng = np.random.default_rng(seed + 888001)
    sigma = SIGMA.get(mode, 0.0)
    past = x.copy(); log = []; prev = "0" * 64
    seg = _serpentine_order(x.shape) // 64
    locked = np.zeros(x.shape, bool); locked_val = x.copy()
    reads = []
    for t in range(12):
        future = 0.5 * (x + np.fliplr(x)); src = future
        gate, a = _law_gate(x, src)
        crng = np.random.default_rng(seed + 555001 + t)
        copies = np.stack([src * np.where(
            crng.random(src.shape) < 0.08, -1.0, 1.0)
            for _ in range(3)])
        holo = copies.mean(axis=0)
        nb = _serpentine_nb(x)
        gate_serp, _ = _law_gate(x, nb)
        fx = np.fliplr(x)
        c = np.abs(x + fx) / (np.abs(x) + np.abs(fx) + 1e-9)
        d = 1.0 - c
        w_fut = 0.30 + 0.90 * d
        w_past = 0.30 * (np.sign(past) == np.sign(holo))
        pre = ((w_past * past + 0.30 * x + gate * w_fut * holo)
               / (w_past + 0.30 + gate * w_fut))
        active = (seg == t % 4)
        partner = np.rot90(holo, 2)
        pre = pre + active * gate * 0.35 * d * (partner - pre)
        k = 0.45 * gate_serp
        pre = pre + active * k * (0.5 + 0.5 * d) * (nb - pre)
        if mode == "leaky":
            # negative control: observer noise enters the state
            pre = pre + 0.8 * sigma * orng.standard_normal(x.shape)
        new = np.tanh(2.2 * pre)
        new = np.where(locked, locked_val, new)
        newly = (~locked) & (np.abs(new) > 0.92) & \
            (np.sign(new) == np.sign(np.fliplr(new)))
        locked |= newly; locked_val = np.where(newly, new, locked_val)
        entry = {"step": t, "gate": round(gate, 6),
                 "crystal_frac": round(float(locked.mean()), 6),
                 "sym_error": round(float(np.mean(
                     np.abs(new - np.fliplr(new)))), 6)}
        entry["hash"] = _entry_hash(prev, entry); prev = entry["hash"]
        log.append(entry); past, x = x, new
        if mode != "no_observer":
            reads.append(x + sigma * orng.standard_normal(x.shape))
    xc = np.tanh(3.5 * x); dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    true_acc = float(np.mean(np.sign(xc) == h))
    sym = float(np.mean(np.abs(x - np.fliplr(x))))
    if mode == "no_observer":
        est_acc, est_sym = true_acc, sym
    elif mode == "denoised_s10":
        y = np.mean(reads[-4:], axis=0)
        y = 0.5 * (y + np.fliplr(y))
        est_acc = float(np.mean(np.sign(y) == h))
        est_sym = float(np.mean(np.abs(y - np.fliplr(y))))
    elif mode == "sham_obs":
        y = reads[-1].ravel().copy(); signs = np.sign(y)
        np.random.default_rng(seed + 999001).shuffle(signs)
        y = (signs * np.abs(y)).reshape(x.shape)
        est_acc = float(np.mean(np.sign(y) == h))
        est_sym = float(np.mean(np.abs(y - np.fliplr(y))))
    else:
        y = reads[-1]
        est_acc = float(np.mean(np.sign(y) == h))
        est_sym = float(np.mean(np.abs(y - np.fliplr(y))))
    tampered = [dict(e) for e in log]
    if tampered: tampered[0]["gate"] = 9.999
    return {"sign_acc": true_acc, "kept": kept, "lost": lost,
            "net": kept - lost, "sym_error": sym,
            "est_acc": est_acc, "est_err": abs(est_acc - true_acc),
            "est_sym": est_sym, "sigma": sigma,
            "trace_ok": 1.0 if verify_chain(log) else 0.0,
            "tamper_detected": 1.0 if (log and not verify_chain(tampered)) else 0.0,
            "_x": x}

def v38_one(seed, mode="obs_s03"):
    if mode not in V38_MODES: raise ValueError(mode)
    r = _run(seed, mode)
    base = _run(seed, "no_observer")
    r["state_diff"] = float(np.max(np.abs(r.pop("_x") - base["_x"])))
    r["net_diff"] = abs(r["net"] - base["net"])
    r["observer_diff"] = r["state_diff"]
    return r

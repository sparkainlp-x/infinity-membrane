# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.1.0 Klein bottle frequency modes + deposit budget.
Classical toy ONLY. Klein = twisted boundary topology
(Felix Klein), spectrum of graph Laplacian, omega =
sqrt(lambda), m=0. NOT Klein-Gordon (Oskar Klein,
omega^2 = lambda + m^2), no nature/quantum claim.
Frozen 3-way calibrator + D2 source (v4.0), topology
neighbour diffusion, cumulative low-trust deposit budget
B=0.20 (v4.0 foreign-leak fix). Prereg frozen before code.
"""
import numpy as np
from wormhole_serpentine import _entry_hash, verify_chain, CAL
from double_symmetry import _target, N
from calibrator3way import _cal_gate

V41_MODES = ("klein_full", "torus_full", "plain_full",
             "klein_corrupt", "pooled_corrupt",
             "foreign_budget", "foreign_no_budget",
             "foreign_open", "sham", "no_correction",
             "klein_obs")
BUDGET = 0.20
TOPO = {"klein_full": "klein", "klein_corrupt": "klein",
        "pooled_corrupt": "klein", "foreign_budget": "klein",
        "foreign_no_budget": "klein", "foreign_open": "klein",
        "sham": "klein", "no_correction": "klein",
        "klein_obs": "klein", "torus_full": "torus",
        "plain_full": "plain"}

def _neighbours(topo):
    """Neighbour index arrays (up, down, left, right), each
    (N, N, 2). Klein: crossing top/bottom flips column
    j -> (-j mod N). Torus: periodic. Plain: edge replicate."""
    idx = np.indices((N, N))
    i, j = idx[0], idx[1]
    flip = (-j) % N
    if topo == "klein":
        up = np.stack([np.where(i == 0, N - 1, i - 1),
                       np.where(i == 0, flip, j)], -1)
        down = np.stack([np.where(i == N - 1, 0, i + 1),
                         np.where(i == N - 1, flip, j)], -1)
        left = np.stack([i, (j - 1) % N], -1)
        right = np.stack([i, (j + 1) % N], -1)
    elif topo == "torus":
        up = np.stack([(i - 1) % N, j], -1)
        down = np.stack([(i + 1) % N, j], -1)
        left = np.stack([i, (j - 1) % N], -1)
        right = np.stack([i, (j + 1) % N], -1)
    elif topo == "plain":
        up = np.stack([np.maximum(i - 1, 0), j], -1)
        down = np.stack([np.minimum(i + 1, N - 1), j], -1)
        left = np.stack([i, np.maximum(j - 1, 0)], -1)
        right = np.stack([i, np.minimum(j + 1, N - 1)], -1)
    else:
        raise ValueError(topo)
    return up, down, left, right

_NB = {t: _neighbours(t) for t in ("klein", "torus", "plain")}

def _nb_mean(x, topo):
    return 0.25 * sum(x[a[..., 0], a[..., 1]] for a in _NB[topo])

def spectrum(topo):
    """Deterministic graph-Laplacian spectrum. Plain edge
    self-replicates count as no edge (degree < 4)."""
    n = N * N
    A = np.zeros((n, n))
    for a in _NB[topo]:
        src = np.arange(n)
        dst = (a[..., 0] * N + a[..., 1]).ravel()
        keep = dst != src
        A[src[keep], dst[keep]] += 1.0
    # Klein/torus adjacency is symmetric by construction;
    # plain replicate-edges dropped above keep it symmetric.
    L = np.diag(A.sum(1)) - A
    lam = np.sort(np.linalg.eigvalsh(L))
    lam = np.maximum(lam, 0.0)
    nz = lam[lam > 1e-9]
    gap = float(nz[0])
    return {"lambda": lam, "gap": gap,
            "gap_freq": float(np.sqrt(gap) / (2 * np.pi)),
            "max": float(lam[-1]),
            "max_freq": float(np.sqrt(lam[-1]) / (2 * np.pi)),
            "mean": float(lam.mean()),
            "gap_degeneracy": int(np.sum(np.abs(lam - gap) < 1e-6)),
            "low_count": int(np.sum(lam < 0.5)),
            "zero_count": int(np.sum(lam <= 1e-9))}

def _source(x, mode, seed, t, foreign):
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
    topo = TOPO[mode]
    rng = np.random.default_rng(seed)
    h = _target(rng); foreign = _target(rng)
    x = 0.85 * h + 0.05 * rng.standard_normal(h.shape)
    flip = rng.random(h.shape) < 0.35; flip[CAL] = False
    x = np.where(flip, -0.55 * h, x)
    ref = x.copy()
    if mode in ("klein_corrupt", "pooled_corrupt"):
        ref[CAL, 6:11] *= -1.0
    pooled = mode == "pooled_corrupt"
    orng = np.random.default_rng(seed + 888001)
    past = x.copy(); log = []; prev = "0" * 64
    locked = np.zeros(x.shape, bool); locked_val = x.copy()
    gate_last = 0.0; reads = []
    spent = 0.0  # cumulative low-trust deposit
    for t in range(12):
        src = _source(x, mode, seed, t, foreign)
        gate = _cal_gate(ref, src, pooled)
        if mode == "foreign_open":
            gate = 1.0
        if mode == "no_correction":
            gate = 0.0
        gate_last = gate
        # Deposit budget: low-trust source, finite total.
        if gate < 0.5 and mode != "foreign_no_budget":
            gate_eff = min(gate, max(0.0, BUDGET - spent))
            spent += gate_eff
        else:
            gate_eff = gate
            if gate < 0.5:
                spent += gate_eff  # no-budget arm: count leak
        d = 0.5 * ((np.sign(x) != np.sign(np.fliplr(x)))
                   + (np.sign(x) != np.sign(np.flipud(x))))
        w_fut = 0.30 + 0.90 * d
        w_past = 0.30 * (np.sign(past) == np.sign(src))
        pre = ((w_past * past + 0.30 * x + gate_eff * w_fut * src)
               / (w_past + 0.30 + gate_eff * w_fut))
        nb = _nb_mean(x, topo)
        gate_topo = gate_eff * _cal_gate(ref, nb, pooled)
        pre = pre + 0.25 * gate_topo * (0.5 + 0.5 * d) * (nb - pre)
        new = np.tanh(2.2 * pre)
        new = np.where(locked, locked_val, new)
        newly = (~locked) & (gate > 0.5) & (np.abs(new) > 0.92) & \
            (np.sign(new) == np.sign(np.fliplr(new))) & \
            (np.sign(new) == np.sign(np.flipud(new)))
        locked |= newly; locked_val = np.where(newly, new, locked_val)
        entry = {"step": t, "gate": round(gate, 6),
                 "deposit": round(spent, 6),
                 "crystal_frac": round(float(locked.mean()), 6)}
        entry["hash"] = _entry_hash(prev, entry); prev = entry["hash"]
        log.append(entry); past, x = x, new
        if mode == "klein_obs":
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
            "gate": gate_last, "deposit": spent,
            "crystal_frac": float(locked.mean()),
            "est_acc": est_acc, "est_err": abs(est_acc - acc),
            "trace_ok": 1.0 if verify_chain(log) else 0.0,
            "tamper_detected": 1.0 if (log and not verify_chain(tampered)) else 0.0,
            "_x": x}

def v41_one(seed, mode="klein_full"):
    if mode not in V41_MODES:
        raise ValueError(mode)
    r = _run(seed, mode)
    base = _run(seed, "klein_full")
    r["state_diff"] = float(np.max(np.abs(r.pop("_x") - base["_x"])))
    r["observer_diff"] = r["state_diff"] if mode == "klein_obs" else 0.0
    return r

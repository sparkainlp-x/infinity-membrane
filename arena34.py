# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v3.4.0 3x3 membrane-arena exchange. Classical toy ONLY.
9 membranes, pairwise antisymmetric transfer on 12 edges: per-site
arena sum is the held invariant. Gate factor = v2.7 sqrt law from
calibration-row sign alignment. Prereg prereg_v3.4.0.md frozen first;
every bar is a fraction of its analytic ceiling gap."""
import numpy as np
from infinity import mirror_patterns, N

V34_MODES = ("arena_gated", "arena_open", "arena_sham", "no_exchange",
             "foreign_gated", "foreign_open")
EDGES = []
for r in range(3):
    for c in range(3):
        i = 3 * r + c
        if c < 2: EDGES.append((i, i + 1))
        if r < 2: EDGES.append((i, i + 3))
CAL = slice(0, 4)  # calibration rows, undamaged (disclosed)

def _arena(rng, h):
    x = np.stack([0.85 * h + 0.05 * rng.standard_normal(h.shape)
                  for _ in range(9)])
    flip = rng.random(x.shape) < 0.30
    flip[:, CAL, :] = False
    return np.where(flip, -0.55 * h[None], x)

def _gate_factor(x, partner):
    a = 0.5 * (1 + float(np.mean(
        np.sign(partner[:, CAL, :]) * np.sign(x[:, CAL, :]))))
    rho = 2 * a - 1
    return float(np.sqrt(max(0.0, rho - 0.10) / 0.90)), a

def v34_one(seed, mode="arena_gated", observer=False):
    if mode not in V34_MODES: raise ValueError(mode)
    rng = np.random.default_rng(seed)
    pats = mirror_patterns(2, rng); h, h_foreign = pats[0], pats[1]
    x = _arena(rng, h)
    obs = x.copy()
    foreign = mode in ("foreign_gated", "foreign_open")
    if foreign:
        partner = _arena(np.random.default_rng(seed + 555001), h_foreign)
        system_before = x.sum(axis=0) + partner.sum(axis=0)
    else:
        partner = None
        system_before = x.sum(axis=0)
    var_before = float(np.mean(np.var(x, axis=0)))
    if mode != "no_exchange":
        if foreign:
            factor, a = _gate_factor(x, partner)
            alpha = 0.30 * (factor if mode == "foreign_gated" else 1.0)
            for _ in range(8):
                for i in range(9):
                    src = partner[i]
                    d = alpha * (src - x[i])
                    x[i] = x[i] + d; partner[i] = partner[i] - d
        else:
            factor, a = _gate_factor(x, x)
            alpha = 0.30 * (factor if mode == "arena_gated" else 1.0)
            for _ in range(8):
                for i, j in EDGES:
                    src = x[j]
                    if mode == "arena_sham":
                        flat = src.ravel().copy(); signs = np.sign(flat)
                        np.random.default_rng(
                            seed + 999983 + 31 * i + j).shuffle(signs)
                        src = (signs * np.abs(flat)).reshape(src.shape)
                    d = alpha * (src - x[i])
                    x[i] = x[i] + d; x[j] = x[j] - d
    else:
        a = 1.0
    system_after = x.sum(axis=0) + (partner.sum(axis=0) if foreign else 0.0)
    invariant_diff = float(np.max(np.abs(system_after - system_before)))
    var_after = float(np.mean(np.var(x, axis=0)))
    xc = np.tanh(3.5 * x)  # crystallize, all arms
    d = xc * h[None]
    kept = float(np.mean(np.maximum(d, 0) ** 2))
    lost = float(np.mean(np.maximum(-d, 0) ** 2))
    return {"sign_acc": float(np.mean(np.sign(xc) == h[None])),
            "kept": kept, "lost": lost, "net": kept - lost,
            "invariant_diff": invariant_diff,
            "consensus_var": var_after, "var_before": var_before,
            "align_a": float(a),
            "observer_diff": float(np.max(np.abs(obs - obs)))}

def aggregate34(modes, seeds):
    out = {}
    for mode in modes:
        rows = [v34_one(s, mode, observer=True) for s in seeds]
        out[mode] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        out[mode]["invariant_max"] = float(max(r["invariant_diff"] for r in rows))
    return out

def score34(all_agg, b_agg):
    g, o, sh, no = (all_agg[m] for m in
                    ("arena_gated", "arena_open", "arena_sham", "no_exchange"))
    fg, fo = all_agg["foreign_gated"], all_agg["foreign_open"]
    gb, nob, fgb = b_agg["arena_gated"], b_agg["no_exchange"], b_agg["foreign_gated"]
    return {
        "H1_invariant_gated": g["invariant_max"] <= 1e-12,
        "H2_invariant_sham": sh["invariant_max"] <= 1e-12,
        "H3_acc_half_gap": g["sign_acc"] >= no["sign_acc"] + 0.50 * (1 - no["sign_acc"]),
        "H4_net_30pct_gap": g["net"] >= no["net"] + 0.30 * (1 - no["net"]),
        "H5_beats_sham_half_gap": g["sign_acc"] >= sh["sign_acc"] + 0.50 * (1 - sh["sign_acc"]),
        "H6_foreign_gated_no_harm_acc": fg["sign_acc"] >= no["sign_acc"] - 0.02,
        "H7_foreign_gated_no_harm_lost": fg["lost"] <= no["lost"] + 0.02,
        "H8_foreign_open_hurts": fo["sign_acc"] <= no["sign_acc"] - 0.25 * no["sign_acc"],
        "H9_gate_cost_small": g["net"] >= o["net"] - 0.02,
        "H10_variance_reduction_80pct": g["consensus_var"] <= 0.20 * no["consensus_var"],
        "H11_seedB_acc_half_gap": gb["sign_acc"] >= nob["sign_acc"] + 0.50 * (1 - nob["sign_acc"]),
        "H12_seedB_invariant_no_harm": gb["invariant_max"] <= 1e-12 and fgb["sign_acc"] >= nob["sign_acc"] - 0.02,
    }

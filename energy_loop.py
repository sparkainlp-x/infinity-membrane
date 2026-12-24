# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Energy collision inside the infinity loop: classical toy ONLY.

Two bubble membranes, an impulse where the lemniscate lobes cross,
gated vs ungated (open) vs none vs sham gate. "Energy" is a
dimensionless proxy (mean squared amplitude). No claim about nature,
physical energy, particle collisions, or living systems.
Design frozen in prereg_v1.9.0.md before any scored run.
"""
import numpy as np
from infinity import mirror_patterns, N


def loop_masks():
    """Deterministic lemniscate loop mask + centre collision zone."""
    t = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    a = 6.5
    cx = a * np.cos(t) / (1 + np.sin(t) ** 2) + (N / 2 - 0.5)
    cy = a * np.sin(t) * np.cos(t) / (1 + np.sin(t) ** 2) + (N / 2 - 0.5)
    yy, xx = np.mgrid[0:N, 0:N]
    d2 = ((xx[..., None] - cx) ** 2 + (yy[..., None] - cy) ** 2).min(axis=2)
    loop = d2 <= 1.0
    centre = (xx - (N / 2 - 0.5)) ** 2 + (yy - (N / 2 - 0.5)) ** 2 <= 9.0
    return loop, loop & centre


def _step(x, h, rng, sigma=0.03):
    field = 0.8 * x + 1.2 * h
    field = field + 0.5 * (0.5 * (x + x[..., ::-1]) - x)
    return np.tanh(field) + sigma * rng.standard_normal(x.shape)


def collide_loop(seed, energy=1.5, mode="gated", observer=False,
                 pre=10, post=15):
    if mode not in ("gated", "open", "none", "sham"):
        raise ValueError(mode)
    rng = np.random.default_rng(seed)
    hA = mirror_patterns(2, rng)
    hB = np.flipud(hA)
    h = np.stack([hA, hB])                      # (2,M,N,N)
    x = -0.85 * h + 0.10 * rng.standard_normal(h.shape)
    obs = []
    for _ in range(pre):
        x = _step(x, h, rng)
        if observer:
            obs.append(x.copy())                # read-only, ignored
    loop, zone = loop_masks()
    cryst_pre_zone = float(np.mean(np.abs(x[:, :, zone] - h[:, :, zone]) < 0.20))
    partner = x[::-1]
    aligned = partner * h
    if mode == "gated":
        impulse_field = np.maximum(aligned, 0.0) * h
    elif mode == "sham":
        shuf = aligned.copy()
        flat = shuf[:, :, zone].ravel()
        np.random.default_rng(seed + 999983).shuffle(flat)
        shuf[:, :, zone] = flat.reshape(shuf[:, :, zone].shape)
        impulse_field = np.maximum(shuf, 0.0) * h
    elif mode == "open":
        impulse_field = partner
    else:
        impulse_field = np.zeros_like(x)
    impulse = energy * impulse_field * zone[None, None]
    offered = float(energy ** 2 * np.mean(partner[:, :, zone] ** 2))
    deposited = float(np.mean(impulse[:, :, zone] ** 2))
    if mode in ("gated", "sham"):
        filtered = float(energy ** 2 *
                         np.mean(np.minimum(aligned[:, :, zone], 0.0) ** 2))
    else:
        filtered = 0.0
    x = np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + impulse)
    cryst_post = float(np.mean(np.abs(x - h) < 0.20))
    cryst_post_zone = float(np.mean(np.abs(x[:, :, zone] - h[:, :, zone]) < 0.20))
    if observer:
        obs.append(x.copy())
    for _ in range(post):
        x = _step(x, h, rng)
        if observer:
            obs.append(x.copy())
    cryst_final = float(np.mean(np.abs(x - h) < 0.20))
    kept = float(np.mean(np.maximum(x[:, :, zone] * h[:, :, zone], 0.0) ** 2))
    lost = float(np.mean(np.maximum(-x[:, :, zone] * h[:, :, zone], 0.0) ** 2))
    return {
        "mode": mode, "energy": energy,
        "loop_sites": int(loop.sum()), "zone_sites": int(zone.sum()),
        "cryst_pre_zone": cryst_pre_zone,
        "cryst_post": cryst_post, "cryst_post_zone": cryst_post_zone,
        "cryst_final": cryst_final,
        "damage_zone": cryst_pre_zone - cryst_post_zone,
        "offered": offered, "deposited": deposited, "filtered": filtered,
        "accounting_residual": abs(offered - deposited - filtered)
        if mode == "gated" else None,
        "kept": kept, "lost": lost,
        "efficiency_kept_per_offered": kept / offered if offered else 0.0,
        "observer_steps": len(obs),
        "x_final": x,
    }

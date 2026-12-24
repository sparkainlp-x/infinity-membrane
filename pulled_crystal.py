# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Pulled crystal collision in the infinity loop: classical toy ONLY.

A simulated 6-sector symmetric packet ("crystal", geometry only) is
pulled step by step along the lemniscate through the crossing,
colliding with two bubble membranes: gated vs open vs none vs
sign-shuffled sham. No claim about nature, real crystals, healing,
energy, particle collisions, or living systems. "Kept/lost" are
dimensionless mean-squared-amplitude proxies.
Design frozen in prereg_v2.0.0.md before any scored run.
"""
import numpy as np
from infinity import mirror_patterns, N
from energy_loop import loop_masks, _step

AMPLITUDE = 0.6
PULL_STEPS = 32


def crystal_offsets():
    """Disk radius 2.0, 6 alternating sectors sign(cos(3*theta))."""
    offs = []
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            if dx * dx + dy * dy <= 4:
                if dx == 0 and dy == 0:
                    val = 1.0
                else:
                    val = float(np.sign(np.cos(3 * np.arctan2(dy, dx))))
                    if val == 0.0:
                        val = 1.0
                offs.append((dy, dx, val))
    return offs


def pull_centres(steps=PULL_STEPS):
    """Lemniscate centres (float), t=2*pi*k/steps, a=6.5."""
    t = 2 * np.pi * np.arange(steps) / steps
    a = 6.5
    cx = a * np.cos(t) / (1 + np.sin(t) ** 2) + (N / 2 - 0.5)
    cy = a * np.sin(t) * np.cos(t) / (1 + np.sin(t) ** 2) + (N / 2 - 0.5)
    return cy, cx


def pull_crystal(seed, energy=1.0, mode="gated", observer=False,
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
    offs = crystal_offsets()
    cys, cxs = pull_centres()
    sham_rng = np.random.default_rng(seed + 999983)
    offered = deposited = filtered = 0.0
    packet_sites = []
    z = np.arctanh(np.clip(x, -0.999, 0.999))
    for cy, cx in zip(cys, cxs):
        c = np.zeros((N, N))
        for dy, dx, val in offs:
            yy, xx = int(round(cy)) + dy, int(round(cx)) + dx
            if 0 <= yy < N and 0 <= xx < N:
                c[yy, xx] = val
        packet_sites.append(int(np.count_nonzero(c)))
        aligned = c[None, None] * h             # broadcast (2,M,N,N)
        amp = energy * AMPLITUDE
        if mode == "gated":
            impulse = amp * np.maximum(aligned, 0.0) * h
        elif mode == "sham":
            signs = np.ones_like(h)
            flat = signs[:, :, c != 0]
            s = np.where(sham_rng.random(flat.shape) < 0.5, -1.0, 1.0)
            signs[:, :, c != 0] = s
            impulse = amp * np.maximum(aligned, 0.0) * signs
        elif mode == "open":
            impulse = amp * c[None, None] * np.ones_like(h)
        else:
            impulse = np.zeros_like(h)
        offered += float(np.mean((amp * c[zone]) ** 2))
        deposited += float(np.mean(
            (amp * np.maximum(aligned, 0.0)[:, :, zone]) ** 2))
        filtered += float(np.mean(
            (amp * np.minimum(aligned, 0.0)[:, :, zone]) ** 2))
        z = z + impulse
        if observer:
            obs.append(np.tanh(z).copy())
    x = np.tanh(z)
    cryst_impact = float(np.mean(np.abs(x - h) < 0.20))
    cryst_impact_zone = float(
        np.mean(np.abs(x[:, :, zone] - h[:, :, zone]) < 0.20))
    kept_impact = float(np.mean(
        np.maximum(x[:, :, zone] * h[:, :, zone], 0.0) ** 2))
    lost_impact = float(np.mean(
        np.maximum(-x[:, :, zone] * h[:, :, zone], 0.0) ** 2))
    for _ in range(post):
        x = _step(x, h, rng)
        if observer:
            obs.append(x.copy())
    cryst_final = float(np.mean(np.abs(x - h) < 0.20))
    kept_final = float(np.mean(
        np.maximum(x[:, :, zone] * h[:, :, zone], 0.0) ** 2))
    lost_final = float(np.mean(
        np.maximum(-x[:, :, zone] * h[:, :, zone], 0.0) ** 2))
    return {
        "mode": mode, "energy": energy,
        "loop_sites": int(loop.sum()), "zone_sites": int(zone.sum()),
        "cryst_pre_zone": cryst_pre_zone,
        "cryst_impact": cryst_impact,
        "cryst_impact_zone": cryst_impact_zone,
        "cryst_final": cryst_final,
        "damage_zone": cryst_pre_zone - cryst_impact_zone,
        "offered": offered, "deposited": deposited, "filtered": filtered,
        "accounting_residual": abs(offered - deposited - filtered)
        if mode == "gated" else None,
        "kept_impact": kept_impact, "lost_impact": lost_impact,
        "kept_final": kept_final, "lost_final": lost_final,
        "centre_x_min": float(cxs.min()), "centre_x_max": float(cxs.max()),
        "centre_min_dist": float(np.min(np.hypot(cxs - 7.5, cys - 7.5))),
        "packet_sites_min": int(min(packet_sites)),
        "observer_steps": len(obs),
        "x_final": x,
    }

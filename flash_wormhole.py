# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Synergy: sequential flash + wormhole portal, classical toy ONLY.

2 bubbles crystallize, an open partner impulse damages the
lemniscate crossing zone, then repair mechanisms act: a one-shot
wormhole-portal partner transfer through the crossing zone
(gated / open / sign-shuffled sham) and/or 6 sequential flashes
pulling x toward its own mirror-symmetric component on loop
sites (no target used by flash). Synergy scored as the factorial
interaction. No claim about nature, real wormholes, spacetime,
brains, or living systems. Design frozen in prereg_v2.2.0.md
before any scored run.
"""
import numpy as np
from infinity import mirror_patterns
from energy_loop import loop_masks, _step

E_DAMAGE = 1.5
W_GAIN = 1.5
FLASH_K = 6
FLASH_LAMBDA = 0.35
MODES = ("synergy_gated", "synergy_open", "flash_only",
         "wormhole_only", "none", "sham_synergy")


def _impulse(x, imp):
    return np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + imp)


def _metrics(x, h, mask):
    xm, hm = x[:, :, mask], h[:, :, mask]
    return {
        "cryst": float(np.mean(np.abs(xm - hm) < 0.20)),
        "kept": float(np.mean(np.maximum(xm * hm, 0.0) ** 2)),
        "lost": float(np.mean(np.maximum(-xm * hm, 0.0) ** 2)),
    }


def flash_wormhole(seed, mode="synergy_gated", observer=False, pre=10):
    if mode not in MODES:
        raise ValueError(mode)
    rng = np.random.default_rng(seed)
    hA = mirror_patterns(2, rng)
    h = np.stack([hA, np.flipud(hA)])          # (2,M,N,N)
    x = -0.85 * h + 0.10 * rng.standard_normal(h.shape)
    obs = []
    for _ in range(pre):
        x = _step(x, h, rng)
        if observer:
            obs.append(x.copy())                # read-only, ignored
    loop, zone = loop_masks()
    pre_zone = _metrics(x, h, zone)
    # Damage: open partner impulse through crossing zone (all modes)
    partner = x[::-1]
    x = _impulse(x, E_DAMAGE * partner * zone[None, None])
    dmg_zone = _metrics(x, h, zone)
    dmg_loop = _metrics(x, h, loop)
    # Wormhole portal factor
    partner = x[::-1]
    if mode in ("synergy_gated", "wormhole_only"):
        field = np.maximum(partner * h, 0.0) * h
        x = _impulse(x, W_GAIN * field * zone[None, None])
    elif mode == "synergy_open":
        x = _impulse(x, W_GAIN * partner * zone[None, None])
    elif mode == "sham_synergy":
        shuf = partner.copy()
        flat = shuf[:, :, zone].ravel().copy()
        signs = np.sign(flat)
        np.random.default_rng(seed + 999983).shuffle(signs)
        shuf[:, :, zone] = (signs * np.abs(flat)).reshape(
            shuf[:, :, zone].shape)
        field = np.maximum(shuf * h, 0.0) * h
        x = _impulse(x, W_GAIN * field * zone[None, None])
    # Sequential flash factor (no target h used)
    if mode in ("synergy_gated", "synergy_open", "flash_only",
                "sham_synergy"):
        for _ in range(FLASH_K):
            sym = 0.5 * (x + x[:, :, :, ::-1])
            pull = FLASH_LAMBDA * (sym - x) * loop[None, None]
            x = _impulse(x, pull)
            if observer:
                obs.append(x.copy())
    post_zone = _metrics(x, h, zone)
    post_loop = _metrics(x, h, loop)
    return {
        "mode": mode,
        "loop_sites": int(loop.sum()), "zone_sites": int(zone.sum()),
        "cryst_pre_zone": pre_zone["cryst"],
        "damage_none_zone": pre_zone["cryst"] - dmg_zone["cryst"],
        "kept_damaged_loop": dmg_loop["kept"],
        "kept_damaged_zone": dmg_zone["kept"],
        "kept_loop": post_loop["kept"], "lost_loop": post_loop["lost"],
        "kept_zone": post_zone["kept"], "lost_zone": post_zone["lost"],
        "cryst_loop": post_loop["cryst"],
        "cryst_zone": post_zone["cryst"],
        "damage_zone": pre_zone["cryst"] - post_zone["cryst"],
        "observer_steps": len(obs), "x_final": x,
    }

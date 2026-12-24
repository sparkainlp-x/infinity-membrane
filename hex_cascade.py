# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Multiple membrane cascades, hexagon sharp, superposition drive.

Classical toy ONLY. "Superposition" = weighted linear sum of
classical fields before tanh, a metaphor label; no quantum
mechanics simulated, no claim about nature. Four membranes
(same target, differing noise/damage) are repaired sequentially
on a sharp hexagonal ring; drive = mean hex_mean across
membranes, need-gated and confidence-gated (correct only where
membranes agree), gain capped/decaying. Targets the v1.9-v2.3
13-FAIL pattern; those FAILs stay. Frozen in prereg_v2.4.0.md.
"""
import numpy as np
from infinity import mirror_patterns, cross_mean, hex_mean, N
from energy_loop import _step

E_FLIP = (2.6, 2.2, 1.8, 1.4)
GAIN = 1.2
DECAY = 0.85
MODES = ("cascade", "sham", "single", "square", "overstrong",
         "open", "no_correction")


def hexagon_masks(radius=6.0, half_width=1.15):
    """Sharp hexagon ring + interior masks (16x16)."""
    yy, xx = np.mgrid[0:N, 0:N]
    px, py = xx - 7.5, yy - 7.5
    # Hexagon with flat top/bottom: constraints on 3 axes.
    # Distance-like coordinate: max of projected axes / cos30.
    a = np.abs(py)
    b = np.abs(0.8660254 * px + 0.5 * py)
    c = np.abs(0.8660254 * px - 0.5 * py)
    d = np.maximum(np.maximum(a, b), c) / 0.8660254
    ring = np.abs(d - radius) <= half_width
    interior = d < radius - half_width
    return ring, interior


def _impulse(x, imp):
    return np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + imp)


def _metrics(x, h, mask):
    xm, hm = x[:, mask], h[:, mask]
    return {
        "cryst": float(np.mean(np.abs(xm - hm) < 0.20)),
        "kept": float(np.mean(np.maximum(xm * hm, 0.0) ** 2)),
        "lost": float(np.mean(np.maximum(-xm * hm, 0.0) ** 2)),
    }


def hex_cascade(seed, mode="cascade", observer=False, pre=10):
    if mode not in MODES:
        raise ValueError(mode)
    rng = np.random.default_rng(seed)
    h1 = mirror_patterns(1, rng)[0]
    h = np.stack([h1] * 4)                       # (4,N,N) same target
    x = -0.85 * h + 0.10 * rng.standard_normal(h.shape)
    obs = []
    for _ in range(pre):
        x = _step(x, h, rng)
        if observer:
            obs.append(x.copy())
    ring, interior = hexagon_masks()
    pre_ring = _metrics(x, h, ring)
    e = np.array(E_FLIP)[:, None, None]
    x = _impulse(x, -e * h * ring[None])
    dmg = _metrics(x, h, ring)
    if mode != "no_correction":
        mean_fn = cross_mean if mode == "square" else hex_mean
        for stage in range(4):                   # cascade order
            gain = 3.5 if mode == "overstrong" else GAIN * DECAY ** stage
            for _ in range(2):                   # sweeps per stage
                fields = mean_fn(x)              # per membrane
                if mode == "single":
                    drive = fields[stage]
                    conf = np.ones((N, N))
                else:
                    drive = fields.mean(axis=0)  # superposition
                    conf = np.abs(np.sign(fields).mean(axis=0))
                if mode == "sham":
                    flat = drive[ring].ravel().copy()
                    signs = np.sign(flat)
                    np.random.default_rng(seed + 999983).shuffle(signs)
                    drive = drive.copy()
                    drive[ring] = signs * np.abs(flat)
                xk = x[stage]
                if mode in ("overstrong", "open"):
                    imp = gain * drive * ring
                else:
                    need = (0.5 * (1.0 - np.abs(xk))
                            + 0.5 * np.maximum(-xk * np.sign(drive), 0.0))
                    imp = gain * need * conf * drive * ring
                x[stage] = _impulse(xk, imp)
                if observer:
                    obs.append(x.copy())
    post = _metrics(x, h, ring)
    post_int = _metrics(x, h, interior)
    return {
        "mode": mode,
        "ring_sites": int(ring.sum()),
        "interior_sites": int(interior.sum()),
        "cryst_pre_ring": pre_ring["cryst"],
        "lost_damaged_ring": dmg["lost"],
        "kept_damaged_ring": dmg["kept"],
        "kept_ring": post["kept"], "lost_ring": post["lost"],
        "cryst_ring": post["cryst"],
        "kept_interior": post_int["kept"],
        "damage_ring": pre_ring["cryst"] - post["cryst"],
        "observer_steps": len(obs), "x_final": x,
    }

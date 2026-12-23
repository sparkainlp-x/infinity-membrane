# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Membrane collision: classical toy ONLY, CERN metaphor only.
Two bubble membranes collide: impulse exchange over an overlap
mask, gated/open/none portal, impact parameter, energy proxy,
scattering proxy, crystallization recovery, symmetry, observer.
No particle/nature claim."""
import numpy as np
from infinity import mirror_patterns, hex_mean, N

def _step(x, h, rng, sigma=0.03, project=False, strong=False):
    eta = sigma * rng.standard_normal(x.shape)
    if strong:  # v0.6.1 corrected pre-phase (prereg_v0.6.1.md)
        field = 0.8 * x + 1.2 * h
    else:
        field = 1.8 * hex_mean(x) - 0.2 * h + 0.3 * h
    # symmetry calibration pull
    field = field + 0.5 * (0.5 * (x + x[..., ::-1]) - x)
    x = np.tanh(field) + eta
    if project:
        x = 0.5 * (x + x[..., ::-1])
    return x

def collide(seed, b=0, energy=1.5, mode="gated", project=False,
            observer=False, pre=10, post=15, strong=False):
    if mode not in ("gated", "open", "none"):
        raise ValueError(mode)
    rng = np.random.default_rng(seed)
    hA = mirror_patterns(2, rng)
    hB = np.flipud(hA)
    h = np.stack([hA, hB])                      # (2,M,N,N)
    x = -0.85 * h + 0.10 * rng.standard_normal(h.shape)
    obs = []
    for t in range(pre):
        x = _step(x, h, rng, project=project, strong=strong)
        if observer: obs.append(x.copy())
    # overlap mask disc radius 6 shifted by impact parameter b
    yy, xx = np.mgrid[0:N, 0:N]
    mask = ((xx - (N/2 - 0.5 + b))**2 + (yy - (N/2 - 0.5))**2) <= 36
    partner = x[::-1]                            # other bubble
    aligned = partner * h                        # help if >0
    if mode == "gated":
        impulse_field = np.maximum(aligned, 0.0) * h
    elif mode == "open":
        impulse_field = partner
    else:
        impulse_field = np.zeros_like(x)
    impulse = energy * impulse_field * mask[None, None]
    deposited = float(np.mean(impulse[:, :, mask]**2)) if mask.any() else 0.0
    x = np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + impulse)
    cryst_post = float(np.mean(np.abs(x - h) < 0.20))
    hit = np.abs(x - h) < 0.20
    cryst_post_overlap = float(np.mean(hit[:, :, mask]))
    cryst_post_outside = float(np.mean(hit[:, :, ~mask]))
    if observer: obs.append(x.copy())
    for t in range(post):
        x = _step(x, h, rng, project=project, strong=strong)
        if observer: obs.append(x.copy())
    cryst = float(np.mean(np.abs(x - h) < 0.20))
    sym_err = float(np.mean(np.abs(x - x[..., ::-1])))
    overlap = float(np.mean(np.sign(x[0]) == np.sign(x[1])))
    return {"cryst": cryst, "cryst_post": cryst_post,
            "cryst_post_overlap": cryst_post_overlap,
            "cryst_post_outside": cryst_post_outside,
            "deposited": deposited, "sym_err": sym_err,
            "scattering": 1.0 - overlap,
            "observer_steps": len(obs)}

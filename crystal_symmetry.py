# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Crystal symmetry around brain-water electrode: classical toy ONLY.

A physical crystal here = symmetric shell geometry around the
electrode ring + anisotropic conductivity tensor. Quartz reference
(alpha-quartz, trigonal point group 32, chiral) is geometry only:
piezoelectricity is not modelled as signal/energy, no stress is
applied, no healing/energy/brain/medical claim. Passive only.
"""
import numpy as np
from brain_water import N, blur, source, validate_safety

CENTER = (N - 1) / 2.0


def rotate_img(img, deg):
    """Bilinear rotation about centre (periodic-free, edge clamp)."""
    th = np.deg2rad(deg)
    yy, xx = np.mgrid[0:N, 0:N]
    x = xx - CENTER; y = yy - CENTER
    sx = np.cos(th) * x + np.sin(th) * y + CENTER
    sy = -np.sin(th) * x + np.cos(th) * y + CENTER
    x0 = np.clip(np.floor(sx).astype(int), 0, N - 2)
    y0 = np.clip(np.floor(sy).astype(int), 0, N - 2)
    fx = np.clip(sx - x0, 0, 1); fy = np.clip(sy - y0, 0, 1)
    return ((img[y0, x0] * (1 - fx) + img[y0, x0 + 1] * fx) * (1 - fy)
            + (img[y0 + 1, x0] * (1 - fx) + img[y0 + 1, x0 + 1] * fx) * fy)


def symmetric_source(rng, order=6):
    s = source(rng)
    acc = np.zeros_like(s)
    for k in range(order):
        acc += rotate_img(s, k * 360.0 / order)
    acc /= order
    return acc / (np.std(acc) + 1e-9)


def ring_layout(order, rings=(6.0, 11.0)):
    """Electrode orbits: `order` sites per ring, C_order symmetric."""
    pos = []
    for r in rings:
        for k in range(order):
            th = 2 * np.pi * k / order
            pos.append((int(round(CENTER + r * np.sin(th))),
                        int(round(CENTER + r * np.cos(th)))))
    return pos


def square_layout(k=16):
    side = int(round(np.sqrt(k)))
    p = np.linspace(4, N - 5, side).round().astype(int)
    return [(int(y), int(x)) for y in p for x in p]


def hex_layout(k=16):
    pos = []
    rows = 4
    for i in range(rows):
        y = 4 + i * 7
        offset = 3.5 if i % 2 else 0.0
        for j in range(k // rows):
            pos.append((int(y), int(round(4 + offset + j * 7))))
    return pos


def random_layout(k=12, seed=7):
    rng = np.random.default_rng(seed)
    return [(int(y), int(x)) for y, x in
            rng.integers(3, N - 3, size=(k, 2))]


def aniso_blur(x, angle_deg, strength=0.55, iters=5, chirality=0):
    """Directional diffusion along crystal axis (tensor proxy).
    chirality +/-1 mirrors the axis (left/right quartz geometry)."""
    y = rotate_img(x, -angle_deg * (1 if chirality >= 0 else -1))
    for _ in range(iters):
        nb = 0.5 * (np.roll(y, 1, 1) + np.roll(y, -1, 1))
        y = (1 - strength) * y + strength * nb
    return rotate_img(y, angle_deg * (1 if chirality >= 0 else -1))


def project_orbit(vals, order, rings=2):
    """Symmetry projection: average values within each orbit ring."""
    v = np.asarray(vals, dtype=float).copy()
    per = len(v) // rings
    # orbit of a site = sites at same ring rotated by group steps;
    # ring_layout already groups by ring, step = per/order sites.
    step = max(1, per // order)
    out = v.copy()
    for r in range(rings):
        seg = v[r * per:(r + 1) * per]
        avg = np.zeros_like(seg)
        for k in range(order):
            avg += np.roll(seg, k * step)
        out[r * per:(r + 1) * per] = avg / order
    return out


def run(seed, symmetric=False, order=6, projection=False, proj_order=None,
        layout="ring", shell="iso", gated=False, observer_hook=None):
    rng = np.random.default_rng(seed)
    s = symmetric_source(rng, 6) if symmetric else source(rng)
    # saline water layer (v0.8 parameters, gated = aligned channels)
    alpha, iters = 0.34, 8
    if gated:
        alpha *= 0.45; iters //= 2
    field = blur(s, alpha, iters) / (1.0 + 0.18 * 1.6)
    # crystal shell around the array
    if shell == "aligned":
        field = aniso_blur(field, 0.0)
    elif shell == "misaligned":
        field = aniso_blur(field, 30.0)
    elif shell == "left":
        field = aniso_blur(field, 20.0, chirality=-1)
    elif shell == "right":
        field = aniso_blur(field, 20.0, chirality=+1)
    if layout == "ring":
        pos = (ring_layout(3, rings=(4.0, 7.0, 10.0, 13.0))
               if order == 3 else ring_layout(order))
    elif layout == "square":
        pos = square_layout(16)
    elif layout == "hex":
        pos = hex_layout(16)
    else:
        pos = random_layout(12)
    vals = np.array([field[y, x] for y, x in pos])
    noise_sd = 0.30 / np.sqrt(0.05 + 1.6)
    vals = vals + rng.normal(0, 0.8) + rng.normal(0, noise_sd, len(vals))
    if projection:
        vals = project_orbit(vals, proj_order or order, rings=2)
    if observer_hook is not None:
        view = vals.copy(); view.flags.writeable = False
        observer_hook(view)
    yy, xx = np.mgrid[0:N, 0:N]
    num = np.zeros((N, N)); den = np.zeros((N, N))
    for (y, x), v in zip(pos, vals):
        w = 1.0 / ((yy - y) ** 2 + (xx - x) ** 2 + 4.0)
        num += w * v; den += w
    rec = num / den
    corr = float(np.corrcoef(rec.ravel(), s.ravel())[0, 1])
    return {"corr": corr, "mse": float(np.mean((rec - s) ** 2))}


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    return {key: float(np.mean([r[key] for r in rs])) for key in rs[0]}


def validate_claim(cfg):
    ok, msg = validate_safety(cfg)
    if not ok:
        return ok, msg
    for bad in ("healing", "energy_claim", "crystal_signal_source",
                "consciousness_claim"):
        if cfg.get(bad):
            return False, f"{bad} claim not allowed: geometry only"
    return True, "geometry-only crystal symmetry config accepted"

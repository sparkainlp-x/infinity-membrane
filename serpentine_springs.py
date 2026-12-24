# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""23 serpentine springs propulsion, alignment-estimated gain.

Classical toy ONLY. "Ressort / spring propulsion" = sequential
segment-by-segment deposit along a serpentine path, a metaphor
label; no mechanics, no quantum, no claim about nature. Fixes
the v2.4 starvation FAIL: gain is estimated from drive/receiver
alignment on an undamaged calibration zone (no h), so aligned
help opens wide and unrelated help is throttled. Frozen in
prereg_v2.5.0.md.
"""
import numpy as np
from infinity import mirror_patterns, hex_mean, N
from energy_loop import _step

E_FLIP = (2.6, 2.2, 1.8, 1.4)
N_SPRINGS = 23
ROWS = range(3, 13)                      # serpentine band
MODES = ("adaptive", "gated_fixed", "open", "overstrong", "sham",
         "adaptive_misaligned", "overstrong_misaligned",
         "no_correction")


def serpentine_path():
    """Snake-ordered path sites (rows 3..12) + 23 springs."""
    path = []
    for j, r in enumerate(ROWS):
        cols = range(N) if j % 2 == 0 else range(N - 1, -1, -1)
        path += [(r, c) for c in cols]
    springs = [list(s) for s in np.array_split(np.arange(len(path)),
                                               N_SPRINGS)]
    mask = np.zeros((N, N), dtype=bool)
    for r, c in path:
        mask[r, c] = True
    return path, springs, mask


def _impulse(x, imp):
    return np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + imp)


def _metrics(x, h, mask):
    xm, hm = x[:, mask], h[:, mask]
    return {
        "cryst": float(np.mean(np.abs(xm - hm) < 0.20)),
        "kept": float(np.mean(np.maximum(xm * hm, 0.0) ** 2)),
        "lost": float(np.mean(np.maximum(-xm * hm, 0.0) ** 2)),
    }


def _build(h1, rng, path_mask):
    h = np.stack([h1] * 4)
    x = -0.85 * h + 0.10 * rng.standard_normal(h.shape)
    for _ in range(10):
        x = _step(x, h, rng)
    return h, x


def serpentine_springs(seed, mode="adaptive", observer=False):
    if mode not in MODES:
        raise ValueError(mode)
    rng = np.random.default_rng(seed)
    pats = mirror_patterns(2, rng)
    path, springs, path_mask = serpentine_path()
    outside = ~path_mask
    h, x = _build(pats[0], rng, path_mask)
    obs = [x.copy()] if observer else []
    pre = _metrics(x, h, path_mask)
    e = np.array(E_FLIP)[:, None, None]
    x = _impulse(x, -e * h * path_mask[None])
    dmg = _metrics(x, h, path_mask)

    # Drive source: own membranes, or donor membranes on h2.
    if mode in ("adaptive_misaligned", "overstrong_misaligned"):
        rng_d = np.random.default_rng(seed + 555001)
        hd, xd = _build(pats[1], rng_d, path_mask)
        xd = _impulse(xd, -e * hd * path_mask[None])
        fields = hex_mean(xd)
    else:
        fields = hex_mean(x)
    drive = fields.mean(axis=0)
    # Alignment estimate, no h: drive vs receiver undamaged field.
    calib = x.mean(axis=0)[outside]
    corr = float(np.mean(np.sign(drive[outside]) * np.sign(calib)))
    align = 0.5 * (1.0 + corr)
    gain_adaptive = 0.2 + 3.3 * align ** 3

    if mode == "sham":
        flat = drive[path_mask].ravel().copy()
        signs = np.sign(flat)
        np.random.default_rng(seed + 999983).shuffle(signs)
        drive = drive.copy()
        drive[path_mask] = signs * np.abs(flat)

    if mode != "no_correction":
        conf = np.abs(np.sign(fields).mean(axis=0))
        for k in range(4):                       # membranes in order
            for _ in range(2):                   # propulsion passes
                if mode == "gated_fixed":
                    gain = 1.2 * 0.85 ** k
                elif mode == "open":
                    gain = 1.2
                elif mode in ("overstrong", "overstrong_misaligned"):
                    gain = 3.5
                else:                            # adaptive / sham
                    gain = gain_adaptive
                for seg in springs:              # 23 springs, snake order
                    seg_mask = np.zeros((N, N), dtype=bool)
                    for idx in seg:
                        r, c = path[idx]
                        seg_mask[r, c] = True
                    if mode == "gated_fixed":
                        xk = x[k]
                        need = (0.5 * (1.0 - np.abs(xk))
                                + 0.5 * np.maximum(
                                    -xk * np.sign(drive), 0.0))
                        imp = gain * need * conf * drive * seg_mask
                    else:
                        imp = gain * drive * seg_mask
                    x[k] = _impulse(x[k], imp)
                if observer:
                    obs.append(x.copy())
    post = _metrics(x, h, path_mask)
    post_out = _metrics(x, h, outside)
    return {
        "mode": mode,
        "n_springs": len(springs),
        "path_sites": int(path_mask.sum()),
        "outside_sites": int(outside.sum()),
        "segment_sizes": [len(s) for s in springs],
        "alignment": align, "gain_adaptive": gain_adaptive,
        "cryst_pre_path": pre["cryst"],
        "lost_damaged_path": dmg["lost"],
        "kept_damaged_path": dmg["kept"],
        "kept_path": post["kept"], "lost_path": post["lost"],
        "cryst_path": post["cryst"],
        "kept_outside": post_out["kept"],
        "damage_path": pre["cryst"] - post["cryst"],
        "observer_steps": len(obs), "x_final": x,
    }

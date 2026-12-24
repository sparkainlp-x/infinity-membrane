# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Gate law v2.6.0: protection on lost, gain floor removed.

Classical toy ONLY, no nature claim. Same substrate as v2.5.0
(23 serpentine springs, sign-flip damage, calibration-zone
alignment estimate, no h in corrector/estimator); only the
gain law and scoring change. Law: g = 3.5*max(0, 2a-1) —
gain proportional to estimated signal correlation, shut at
chance alignment. Derivation in GATE_LAW_ANALYSIS_v2.6.md,
frozen in prereg_v2.6.0.md.
"""
import numpy as np
from infinity import mirror_patterns, hex_mean, N
from serpentine_springs import (serpentine_path, _build, _impulse,
                                _metrics, E_FLIP)

G_MAX = 3.5
MODES = ("law_aligned", "v25_aligned", "law_misaligned",
         "v25_misaligned", "overstrong_misaligned",
         "law_blend50", "v25_blend50", "overstrong_blend50",
         "sham_law", "no_correction")


def gain_law(a):
    return G_MAX * max(0.0, 2.0 * a - 1.0)


def gain_v25(a):
    return 0.2 + 3.3 * a ** 3


def gate_law(seed, mode="law_aligned", observer=False):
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

    drive_aligned = hex_mean(x).mean(axis=0)
    if "misaligned" in mode or "blend50" in mode:
        rng_d = np.random.default_rng(seed + 555001)
        hd, xd = _build(pats[1], rng_d, path_mask)
        xd = _impulse(xd, -e * hd * path_mask[None])
        drive_donor = hex_mean(xd).mean(axis=0)
    if "misaligned" in mode:
        drive = drive_donor
    elif "blend50" in mode:
        drive = 0.5 * drive_aligned + np.sqrt(0.75) * drive_donor
    else:
        drive = drive_aligned

    calib = x.mean(axis=0)[outside]
    corr = float(np.mean(np.sign(drive[outside]) * np.sign(calib)))
    align = 0.5 * (1.0 + corr)

    if mode.startswith("law") or mode == "sham_law":
        gain = gain_law(align)
    elif mode.startswith("v25"):
        gain = gain_v25(align)
    elif mode.startswith("overstrong"):
        gain = G_MAX
    else:
        gain = 0.0

    if mode == "sham_law":
        flat = drive[path_mask].ravel().copy()
        signs = np.sign(flat)
        np.random.default_rng(seed + 999983).shuffle(signs)
        drive = drive.copy()
        drive[path_mask] = signs * np.abs(flat)

    if mode != "no_correction":
        for k in range(4):
            for _ in range(2):
                for seg in springs:
                    seg_mask = np.zeros((N, N), dtype=bool)
                    for idx in seg:
                        r, c = path[idx]
                        seg_mask[r, c] = True
                    x[k] = _impulse(x[k], gain * drive * seg_mask)
                if observer:
                    obs.append(x.copy())
    post = _metrics(x, h, path_mask)
    post_out = _metrics(x, h, outside)
    return {
        "mode": mode,
        "n_springs": len(springs),
        "path_sites": int(path_mask.sum()),
        "outside_sites": int(outside.sum()),
        "alignment": align, "gain": gain,
        "lost_damaged_path": dmg["lost"],
        "kept_path": post["kept"], "lost_path": post["lost"],
        "net_path": post["kept"] - post["lost"],
        "cryst_path": post["cryst"],
        "kept_outside": post_out["kept"],
        "damage_path": pre["cryst"] - post["cryst"],
        "observer_steps": len(obs), "x_final": x,
    }

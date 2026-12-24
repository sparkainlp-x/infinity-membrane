# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Symmetry corrects the curve with a holographic crystal imprint,
3-way events: classical toy ONLY.

Three bubbles share one mirror-symmetric target. The loop curve is
bent (row-wise rolls). A reference "imprint" is stored as 3 noisy
distributed copies (one per crystal event), reconstructed by
majority vote and symmetrized; correction is gated to sites where
the bent curve disagrees with the imprint. Contrasts: no correction,
sign-shuffled sham imprint, symmetry-only projection, raw
(non-symmetrized) imprint, 1-event imprint. No claim about nature,
real crystals, physical holography, DNA, brains, or living systems.
Design frozen in prereg_v2.1.0.md before any scored run.
"""
import numpy as np
from infinity import mirror_patterns, N
from energy_loop import loop_masks, _step

ALPHA = 3.5
FLIP_P = 0.25
MODES = ("sym_imprint", "no_correction", "sham", "sym_only",
         "imprint_raw", "one_event")


def bend(x, bubble):
    """Roll each row by a sine-profile shift; sign/phase per bubble."""
    sign = 1.0 if bubble % 2 == 0 else -1.0
    out = np.empty_like(x)
    for y in range(N):
        s = int(round(sign * 2.0 * np.sin(
            np.pi * (y + 0.5) / N + bubble * np.pi / 3.0)))
        out[y] = np.roll(x[y], s)
    return out


def symmetrize_sign(r):
    s = np.sign(r + r[:, ::-1])
    return np.where(s == 0, r, s)


def imprints(seed, h, loop):
    """3 noisy event observations of h; majority + symmetrized."""
    obs = []
    for e in range(3):
        rng = np.random.default_rng(seed + 777000 + e)
        flip = np.where(rng.random(h.shape) < FLIP_P, -1.0, 1.0)
        obs.append(h * flip)
    recon = np.sign(obs[0] + obs[1] + obs[2])
    sym = symmetrize_sign(recon)
    one = symmetrize_sign(obs[0])
    sham_rng = np.random.default_rng(seed + 999983)
    sham = recon.copy()
    flat = sham[loop].ravel().copy()
    sham_rng.shuffle(flat)
    sham[loop] = flat.reshape(sham[loop].shape)
    sham = symmetrize_sign(sham)
    acc = lambda imp: float(np.mean(imp[loop] == h[loop]))
    return {"recon": recon, "sym": sym, "one": one, "sham": sham,
            "acc_3way": acc(sym), "acc_1event": acc(one),
            "acc_raw": acc(recon), "acc_sham": acc(sham)}


def _metrics(x, h, loop):
    xl, hl = x[:, loop], h[loop][None, :]
    return {
        "cryst": float(np.mean(np.abs(xl - hl) < 0.20)),
        "kept": float(np.mean(np.maximum(xl * hl, 0.0) ** 2)),
        "lost": float(np.mean(np.maximum(-xl * hl, 0.0) ** 2)),
        "sym_error": float(np.mean(np.abs(x - x[:, :, ::-1])[:, loop])),
    }


def correct_curve(seed, mode="sym_imprint", alpha=ALPHA,
                  observer=False, pre=10):
    if mode not in MODES:
        raise ValueError(mode)
    rng = np.random.default_rng(seed)
    h = mirror_patterns(1, rng)[0]              # bands, mirror-sym.
    x = np.stack([-0.85 * h + 0.10 * rng.standard_normal(h.shape)
                  for _ in range(3)])           # 3 bubbles
    obs = []
    for _ in range(pre):
        x = _step(x, h[None], rng)
        if observer:
            obs.append(x.copy())                # read-only, ignored
    loop, zone = loop_masks()
    cryst_pre = _metrics(x, h, loop)["cryst"]
    x = np.stack([bend(x[b], b) for b in range(3)])
    base = _metrics(x, h, loop)
    imp = imprints(seed, h, loop)
    if mode == "no_correction":
        pass
    elif mode == "sym_only":
        xsym = 0.5 * (x + x[:, :, ::-1])
        x = np.where(loop[None], xsym, x)
    else:
        ref = {"sym_imprint": imp["sym"], "sham": imp["sham"],
               "imprint_raw": imp["recon"],
               "one_event": imp["one"]}[mode]
        disagree = (np.sign(x) != ref[None]) & loop[None]
        z = np.arctanh(np.clip(x, -0.999, 0.999))
        z = z + alpha * ref[None] * disagree
        x = np.tanh(z)
    if observer:
        obs.append(x.copy())
    post = _metrics(x, h, loop)
    return {
        "mode": mode, "alpha": alpha, "bubbles": 3, "events": 3,
        "loop_sites": int(loop.sum()), "zone_sites": int(zone.sum()),
        "cryst_pre": cryst_pre,
        "cryst_distorted": base["cryst"],
        "kept_distorted": base["kept"], "lost_distorted": base["lost"],
        "sym_error_distorted": base["sym_error"],
        "cryst": post["cryst"], "kept": post["kept"],
        "lost": post["lost"], "sym_error": post["sym_error"],
        "damage": cryst_pre - post["cryst"],
        "acc_3way": imp["acc_3way"], "acc_1event": imp["acc_1event"],
        "acc_raw": imp["acc_raw"], "acc_sham": imp["acc_sham"],
        "observer_steps": len(obs), "x_final": x,
    }

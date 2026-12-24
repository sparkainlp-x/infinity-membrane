# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Serpentine hollow self-corrector, classical toy ONLY.

"Quantum" in Jean's direction is a metaphor label only: no
quantum mechanics is simulated. A sign-flip impulse damages the
shell of a serpentine (sine-curve) path; a self-corrector then
deposits neighbour-consensus field need-gated where sites are
weak or disagree with neighbours, shell only, hollow core
untouched. Controls: sign-shuffled sham, strength-gated
(v2.2-style), uniform need, filled core, no correction.
No claim about nature, quantum systems, spacetime, brains, or
living systems. Design frozen in prereg_v2.3.0.md before any
scored run.
"""
import numpy as np
from infinity import mirror_patterns, cross_mean, N
from energy_loop import _step

E_FLIP = 2.2
GAIN = 1.5
K_SWEEPS = 6
MODES = ("self_corrector", "sham", "strength_gated",
         "uniform_need", "filled_core", "no_correction")


def serpentine_masks():
    """Deterministic serpentine shell + hollow core masks."""
    xs = np.linspace(0, N - 1, 720)
    ys = 7.5 + 3.5 * np.sin(2 * np.pi * xs / N)
    yy, xx = np.mgrid[0:N, 0:N]
    d = np.sqrt(((xx[..., None] - xs) ** 2
                 + (yy[..., None] - ys) ** 2).min(axis=2))
    shell = (d >= 0.8) & (d <= 2.0)
    core = d < 0.8
    return shell, core


def _impulse(x, imp):
    return np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + imp)


def _metrics(x, h, mask):
    xm, hm = x[:, :, mask], h[:, :, mask]
    return {
        "cryst": float(np.mean(np.abs(xm - hm) < 0.20)),
        "kept": float(np.mean(np.maximum(xm * hm, 0.0) ** 2)),
        "lost": float(np.mean(np.maximum(-xm * hm, 0.0) ** 2)),
    }


def serpentine_corrector(seed, mode="self_corrector", observer=False,
                         pre=10):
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
    shell, core = serpentine_masks()
    pre_shell = _metrics(x, h, shell)
    # Damage: sign-flip impulse on shell only (all modes)
    x = _impulse(x, -E_FLIP * h * shell[None, None])
    dmg_shell = _metrics(x, h, shell)
    deposit_mask = shell | core if mode == "filled_core" else shell
    if mode != "no_correction":
        for _ in range(K_SWEEPS):
            f = cross_mean(x)                   # own neighbours, no h
            if mode == "sham":
                shuf = f.copy()
                flat = shuf[:, :, shell].ravel().copy()
                signs = np.sign(flat)
                np.random.default_rng(seed + 999983).shuffle(signs)
                shuf[:, :, shell] = (signs * np.abs(flat)).reshape(
                    shuf[:, :, shell].shape)
                f = shuf
            if mode == "strength_gated":
                need = (0.5 * np.abs(x)
                        + 0.5 * np.maximum(x * np.sign(f), 0.0))
            else:
                need = (0.5 * (1.0 - np.abs(x))
                        + 0.5 * np.maximum(-x * np.sign(f), 0.0))
            if mode == "uniform_need":
                need = np.full_like(
                    need, float(np.mean(need[:, :, shell])))
            x = _impulse(x, GAIN * need * f * deposit_mask[None, None])
            if observer:
                obs.append(x.copy())
    post_shell = _metrics(x, h, shell)
    post_core = _metrics(x, h, core)
    return {
        "mode": mode,
        "shell_sites": int(shell.sum()), "core_sites": int(core.sum()),
        "cryst_pre_shell": pre_shell["cryst"],
        "lost_damaged_shell": dmg_shell["lost"],
        "kept_damaged_shell": dmg_shell["kept"],
        "kept_shell": post_shell["kept"],
        "lost_shell": post_shell["lost"],
        "cryst_shell": post_shell["cryst"],
        "kept_core": post_core["kept"],
        "damage_shell": pre_shell["cryst"] - post_shell["cryst"],
        "observer_steps": len(obs), "x_final": x,
    }

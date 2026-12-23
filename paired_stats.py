# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Paired-difference uncertainty + multiplicity (v1.3.0).

Classical toy statistics only: bootstrap CIs and sign-flip
permutation p-values for paired per-seed differences, Holm
correction across a preregistered family. Deterministic given
the stated RNG seeds; no scipy dependency.
"""
import numpy as np


def bootstrap_ci(diffs, seed=13130000, n_boot=20000, level=0.95):
    """Percentile bootstrap CI for the mean paired difference."""
    d = np.asarray(diffs, dtype=float)
    if d.ndim != 1 or len(d) == 0 or not np.all(np.isfinite(d)):
        raise ValueError("diffs must be a non-empty finite 1-D array")
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), size=(n_boot, len(d)))
    means = d[idx].mean(axis=1)
    lo_q = (1.0 - level) / 2.0
    return (float(np.quantile(means, lo_q)),
            float(np.quantile(means, 1.0 - lo_q)))


def sign_flip_p(diffs, direction="greater", seed=13130001,
                n_flip=20000):
    """One-sided paired sign-flip permutation p-value.

    Null: differences are symmetric about 0. For a
    non-inferiority test against margin m, pass diffs - m.
    Add-one smoothing keeps p in (0, 1].
    """
    d = np.asarray(diffs, dtype=float)
    if d.ndim != 1 or len(d) == 0 or not np.all(np.isfinite(d)):
        raise ValueError("diffs must be a non-empty finite 1-D array")
    if direction not in ("greater", "less"):
        raise ValueError(direction)
    obs = float(d.mean())
    rng = np.random.default_rng(seed)
    signs = rng.choice([-1.0, 1.0], size=(n_flip, len(d)))
    null_means = (signs * d).mean(axis=1)
    if direction == "greater":
        extreme = int(np.sum(null_means >= obs))
    else:
        extreme = int(np.sum(null_means <= obs))
    return (extreme + 1) / (n_flip + 1)


def holm_adjust(pvals):
    """Holm step-down adjusted p-values, input order preserved."""
    p = [float(v) for v in pvals]
    if any(not (0.0 <= v <= 1.0) for v in p):
        raise ValueError("p-values must lie in [0, 1]")
    m = len(p)
    order = sorted(range(m), key=lambda i: p[i])
    adj = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, (m - rank) * p[i])
        adj[i] = min(1.0, running)
    return adj


def paired_summary(diffs, direction="greater",
                   boot_seed=13130000, flip_seed=13130001):
    d = np.asarray(diffs, dtype=float)
    lo, hi = bootstrap_ci(d, seed=boot_seed)
    return {
        "n": int(len(d)),
        "mean": float(d.mean()),
        "sd": float(d.std(ddof=1)) if len(d) > 1 else 0.0,
        "ci95_lo": lo,
        "ci95_hi": hi,
        "p_one_sided": sign_flip_p(d, direction, seed=flip_seed),
    }

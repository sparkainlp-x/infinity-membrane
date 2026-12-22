# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Checks 8/9 observables for Infinity Membrane v0.4.0.

Classical toy ONLY. Definitions frozen in prereg_v0.4.0.md BEFORE
any v0.4.0 arm ran. The source paste's module scored a cosine
"wave correlator" S > 2 as PASS; that statistic is not CHSH
(correlators are cosines of a phase difference, not products of
dichotomic outcomes under independent settings) and exceeds 2
for perfectly aligned classical phases. Here the proper CHSH
statistic is scored against its classical ceiling S <= 2, and
the paste's S_wave is reported unscored. The model state x is
real; there is no complex psi, gauge phase, or holonomy.
"""
import itertools
import numpy as np
import infinity as I

# v0.4.0 measurement protocol (prereg_v0.4.0.md): canonical
# dynamics, rotating ellipse (half-period shift must exist),
# recreate off (fixed bubble pairs). Identical in all arms.
V04_PROTOCOL = {**I.V03_CANONICAL, "ellipse": "rotating",
                "recreate": False}
ARMS = ("uncoupled", "open", "gated")
_PORTAL = {"uncoupled": "none", "open": "open", "gated": "gated"}
MI_EDGES = np.array([-np.inf, -0.1, 0.0, 0.1, np.inf])
N_SHUFFLE = 10


def pt_residual(snapshots, half_period=10, t_start=20):
    """Mean_t ||x_{t+half} - flip(x_t)|| / ||x_t||, mirror flip
    over the last axis. snapshots: list of arrays, one per step."""
    vals = []
    for t in range(t_start, len(snapshots) - half_period):
        a = np.asarray(snapshots[t], dtype=float)
        b = np.asarray(snapshots[t + half_period], dtype=float)
        vals.append(float(np.linalg.norm(b - np.flip(a, axis=-1))
                          / (np.linalg.norm(a) + 1e-12)))
    return float(np.mean(vals))


def mutual_info_binned(a, b, edges=MI_EDGES):
    """Binned mutual information I(A;B) in nats, fixed edges."""
    a = np.asarray(a, dtype=float).ravel()
    b = np.asarray(b, dtype=float).ravel()
    hist, _, _ = np.histogram2d(a, b, bins=[edges, edges])
    pxy = hist / (hist.sum() + 1e-12)
    px = pxy.sum(axis=1, keepdims=True)
    py = pxy.sum(axis=0, keepdims=True)
    nz = pxy > 0
    return float(np.sum(pxy[nz] * np.log(pxy[nz] / (px @ py)[nz])))


def residual_mi(x, h, rng, n_shuffle=N_SHUFFLE):
    """Mean over bubble pairs of shuffle-bias-corrected MI of
    final residuals r = x - h across sites. x, h: (B, M, N, N)."""
    r = (np.asarray(x, dtype=float) - np.asarray(h, dtype=float))
    B = r.shape[0]
    vals = []
    for i, j in itertools.combinations(range(B), 2):
        a, b = r[i].ravel(), r[j].ravel()
        mi = mutual_info_binned(a, b)
        null = np.mean([mutual_info_binned(a, rng.permutation(b))
                        for _ in range(n_shuffle)])
        vals.append(mi - float(null))
    return float(np.mean(vals))


def bubble_phases(x, h):
    """Per-bubble order-parameter phase phi = atan2(q, p),
    p = mean(x*h), q = mean(x*rot90(h)). x, h: (B, M, N, N)."""
    x = np.asarray(x, dtype=float)
    h = np.asarray(h, dtype=float)
    hq = np.rot90(h, axes=(-2, -1))
    p = np.mean(x * h, axis=(1, 2, 3))
    q = np.mean(x * hq, axis=(1, 2, 3))
    return np.arctan2(q, p), p, q


def phase_visibility(phi):
    """V = |mean exp(i phi)| over bubbles."""
    return float(np.abs(np.mean(np.exp(1j * np.asarray(phi)))))


def _sign(v):
    return np.where(np.asarray(v) >= 0, 1.0, -1.0)


def chsh_proper(phi_pairs):
    """Proper CHSH S from (phi_A, phi_B) trials. Outcomes
    sign(cos(phi - setting)) in {-1,+1}; settings a in {0, pi/2},
    b in {pi/4, -pi/4}. All outcomes derive from the same
    classical phase pair, so S <= 2 exactly (local hidden
    variable by construction)."""
    phi = np.asarray(phi_pairs, dtype=float)
    pa, pb = phi[:, 0], phi[:, 1]
    A = [_sign(np.cos(pa - a)) for a in (0.0, np.pi / 2)]
    B = [_sign(np.cos(pb - b)) for b in (np.pi / 4, -np.pi / 4)]
    E = [[float(np.mean(A[i] * B[j])) for j in range(2)]
         for i in range(2)]
    return float(abs(E[0][0] + E[0][1] + E[1][0] - E[1][1]))


def wave_correlator_paste(phi_pairs):
    """The paste's S_wave (UNScored): cosine correlators, not
    dichotomic outcomes. Reaches 2*sqrt(2) for aligned classical
    phases; S > 2 here proves nothing nonlocal."""
    phi = np.asarray(phi_pairs, dtype=float)
    pa, pb = phi[:, 0], phi[:, 1]
    ang = (0.0, np.pi / 4, np.pi / 2, 3 * np.pi / 4)
    e = lambda a, b: float(np.mean(np.cos((pa - a) - (pb - b))))
    return float(abs(e(ang[0], ang[1]) - e(ang[0], ang[3])
                     + e(ang[2], ang[1]) + e(ang[2], ang[3])))


def analyze_run(seed, arm_name):
    """One v0.4.0 protocol run + frozen observables."""
    if arm_name not in _PORTAL:
        raise ValueError(arm_name)
    kw = {k: v for k, v in V04_PROTOCOL.items()
          if k != "portal_mode"}
    snapshots = []
    out = I.run(seed, portal_mode=_PORTAL[arm_name], observer=True,
                observer_hook=lambda t, v: snapshots.append(
                    np.array(v, dtype=float)),
                return_state=True, **kw)
    x, h = out["x"], out["h"]
    rng = np.random.default_rng(
        np.random.SeedSequence([seed, 4400000]))
    phi, p, q = bubble_phases(x, h)
    pairs = [(phi[i], phi[j])
             for i, j in itertools.combinations(range(len(phi)), 2)]
    return {
        "crystallized": out["crystallized"],
        "symmetry_error": out["symmetry_error"],
        "pt_residual": pt_residual(snapshots),
        "residual_mi": residual_mi(x, h, rng),
        "visibility": phase_visibility(phi),
        "phi": [float(v) for v in phi],
        "phi_pairs": [[float(a), float(b)] for a, b in pairs],
        "bubbles_final": out["bubbles_final"],
    }

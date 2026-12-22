# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Infinity Membrane v0.5.0 observables: legitimate repair arms
for the v0.4.0 PT (H2) and residual-MI (H3) FAILs.

Classical toy ONLY; no entanglement/nature claim. Definitions
frozen in prereg_v0.5.0.md BEFORE any v0.5.0 scored arm ran
(pilot seeds 990000s, excluded from scoring, were used only to
sanity-check the implementation; bars are the v0.4.0 bars,
unchanged: residual <= 0.10, MI contrast >= +0.010 nats).

Why the v0.4.0 observables could not succeed, mechanically:
- Half-period PT: ellipse weights at t+T/2 are
  total*(1-ecc*cos(phi-phi_k))/sum, which is NOT a permutation
  of the weights at t, so the forcing itself is not invariant
  under half-period shift + mirror flip. Comparing x_{t+T/2}
  to flip(x_t) tests a symmetry the drive does not have.
  The drive IS exactly invariant under a full period, so
  v0.5.0 scores full-cycle return in a stationary window.
- Final residual MI: at saturation, crystallization suppresses
  residual variance and the shared target template + shared
  noise correlate uncoupled residuals (common cause), so
  gated < uncoupled. Portal coupling is a directed, transient
  effect: v0.5.0 scores lag-1 transfer entropy in the
  transient window (before saturation), conditioning on the
  target bubble's own residual, which removes the template
  common cause by construction.
"""
import itertools
import numpy as np
import infinity as I
import checks_8_9 as C

# v0.5.0 protocol: canonical dynamics, steps=80, recreate off
# (fixed 4 bubbles), portals 0.30, ellipse locked (rotating one
# cycle, then stationary equal thirds), symmetry projection on.
# Identical in all three portal arms; only portal_mode differs.
V05_PROTOCOL = {**I.V03_CANONICAL, "ellipse": "locked",
                "recreate": False, "steps": 80,
                "symmetry_project": True, "anneal_at": 20}
# Ablation protocol: same, mechanisms off (rotating, no
# projection) -- isolates the mechanism effect at steps=80.
V05_ABLATION = {**V05_PROTOCOL, "ellipse": "rotating",
                "symmetry_project": False}
ARMS = C.ARMS
_PORTAL = {"uncoupled": "none", "open": "open", "gated": "gated"}
TE_T = range(4, 20)          # transient window, pre-saturation
CMI_T = (8, 12, 16)
R_EDGES = np.array([-np.inf, -0.5, 0.0, 0.5, np.inf])
D_EDGES = np.array([-np.inf, -0.2, 0.0, 0.2, np.inf])
N_SHUFFLE = 5


def full_cycle_residual(snapshots, period=20, t_start=40):
    """Mean_t ||x_{t+period} - x_t|| / ||x_t|| in the stationary
    window. The ellipse drive is exactly period-invariant, so
    this tests state return / no secular drift, at the same
    0.10 bar as v0.4.0 H2."""
    vals = []
    for t in range(t_start, len(snapshots) - period):
        a = np.asarray(snapshots[t], dtype=float)
        b = np.asarray(snapshots[t + period], dtype=float)
        vals.append(float(np.linalg.norm(b - a)
                          / (np.linalg.norm(a) + 1e-12)))
    return float(np.mean(vals))


def _cmi(a_bin, b_bin, c_bin, na, nb, nc):
    """I(A;B|C) in nats from integer bin labels."""
    idx = (a_bin * nb + b_bin) * nc + c_bin
    hist = np.bincount(idx, minlength=na * nb * nc).astype(float)
    p = hist.reshape(na, nb, nc)
    p /= p.sum()
    pc = np.broadcast_to(p.sum(axis=(0, 1), keepdims=True), p.shape)
    pac = np.broadcast_to(p.sum(axis=1, keepdims=True), p.shape)
    pbc = np.broadcast_to(p.sum(axis=0, keepdims=True), p.shape)
    nz = p > 0
    return float(np.sum(p[nz] * np.log(
        p[nz] * pc[nz] / (pac[nz] * pbc[nz]))))


def transfer_entropy(snapshots, h, rng):
    """Mean lag-1 transfer entropy I(dr_B(t+1); r_A(t) | r_B(t))
    over ordered bubble pairs, transient window TE_T, pooled
    sites x times, shuffle-bias-corrected (A shuffled)."""
    r = [np.asarray(s, dtype=float) - h for s in snapshots]
    B = h.shape[0]
    vals = []
    for i, j in itertools.permutations(range(B), 2):
        A = np.concatenate([r[t][i].ravel() for t in TE_T])
        Bj = np.concatenate([r[t][j].ravel() for t in TE_T])
        dB = np.concatenate([(r[t + 1][j] - r[t][j]).ravel()
                             for t in TE_T])
        a = np.digitize(A, R_EDGES[1:-1])
        b = np.digitize(Bj, R_EDGES[1:-1])
        d = np.digitize(dB, D_EDGES[1:-1])
        te = _cmi(d, a, b, 4, 4, 4)
        null = np.mean([_cmi(d, rng.permutation(a), b, 4, 4, 4)
                        for _ in range(N_SHUFFLE)])
        vals.append(te - float(null))
    return float(np.mean(vals))


def conditional_mi_transient(snapshots, h, rng):
    """Mean over pairs and CMI_T of residual MI conditioned on
    target-sign strata (sign h_i, sign h_j): removes the shared
    template common cause that dominated v0.4.0 final MI.
    Shuffle-bias-corrected within strata."""
    B = h.shape[0]
    vals = []
    for t in CMI_T:
        r = np.asarray(snapshots[t], dtype=float) - h
        for i, j in itertools.combinations(range(B), 2):
            a, b = r[i].ravel(), r[j].ravel()
            strata = ((h[i].ravel() > 0).astype(int) * 2
                      + (h[j].ravel() > 0).astype(int))
            tot, null_tot = 0.0, 0.0
            for s in range(4):
                m = strata == s
                if m.sum() < 32:
                    continue
                w = m.mean()
                tot += w * C.mutual_info_binned(a[m], b[m])
                null_tot += w * np.mean([
                    C.mutual_info_binned(a[m], rng.permutation(b[m]))
                    for _ in range(N_SHUFFLE)])
            vals.append(tot - null_tot)
    return float(np.mean(vals))


def analyze_run(seed, arm_name, protocol=V05_PROTOCOL):
    if arm_name not in _PORTAL:
        raise ValueError(arm_name)
    kw = {k: v for k, v in protocol.items() if k != "portal_mode"}
    snapshots = []
    out = I.run(seed, portal_mode=_PORTAL[arm_name], observer=True,
                observer_hook=lambda t, v: snapshots.append(
                    np.array(v, dtype=float)),
                return_state=True, **kw)
    x, h = out["x"], out["h"]
    rng = np.random.default_rng(
        np.random.SeedSequence([seed, 5400000]))
    phi, p, q = C.bubble_phases(x, h)
    pairs = [(phi[i], phi[j])
             for i, j in itertools.combinations(range(len(phi)), 2)]
    return {
        "crystallized": out["crystallized"],
        "symmetry_error": out["symmetry_error"],
        "full_cycle_residual": full_cycle_residual(snapshots),
        "pt_half_residual": C.pt_residual(snapshots, 10, 40),
        "transfer_entropy": transfer_entropy(snapshots, h, rng),
        "conditional_mi": conditional_mi_transient(
            snapshots, h, rng),
        "final_residual_mi": C.residual_mi(x, h, rng),
        "visibility": C.phase_visibility(phi),
        "phi_pairs": [[float(a), float(b)] for a, b in pairs],
        "bubbles_final": out["bubbles_final"],
    }

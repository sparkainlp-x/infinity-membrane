# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Infinity Membrane: classical toy ONLY.

Jean's concept, modelled literally as simulation mechanics:
duplicate SETIE-like membranes -> bubble universes (groups of
membranes) -> wormhole portals between bubbles -> a time ellipse
(past / present / future weights rotating on an ellipse) ->
symmetry calibration -> a self-knowing determinative factor
(carrier knowing feeds back into broadcast/portal gain) ->
self-recreation (a crystallized bubble spawns a mutated child
bubble, recursively, capped -- "infinity" is the recursion rule,
the cap is honest).

No claim about nature, real universes, wormholes, spacetime,
gravity, quantum mechanics, brains, consciousness, or living
systems. "Bubble universe", "wormhole", "self-knowing" and
"future" are metaphor labels for: a group of arrays, a coupling
mask, a carrier statistic, and the target pattern h.
Core update follows the SETIE locked equation form:
  x(t+1) = tanh(beta*mean(x) + G*f*V*u(t-age) - 4*c_res*h
                + portal + reward + ellipse + calibration) + eta
"""
import numpy as np

N = 16          # sites per membrane side
STEPS = 40
EVENT_THETA = 0.55

# Frozen canonical configurations. v0.1.0 = run() defaults.
# v0.2.0 candidate per prereg_v0.2.0.md (written before any
# v0.2.0 arm ran): membranes=2, fixed ellipse, portals=0.30
# gated, calib=3.0, cap 24. Dynamics unchanged from v0.1.0.
V01_CANONICAL = {}
V02_CANONICAL = {"membranes": 2, "ellipse": "fixed",
                 "portals": 0.30, "portal_mode": "gated",
                 "calib": 3.0, "bmax": 24}
# v0.3.0 audit adjudication (prereg_v0.3.0.md): canonical dynamics
# unchanged; new controls default off / read-only.
V03_CANONICAL = dict(V02_CANONICAL)


def cross_mean(x):
    return 0.25 * (np.roll(x, 1, -2) + np.roll(x, -1, -2)
                   + np.roll(x, 1, -1) + np.roll(x, -1, -1))


def hex_mean(x):
    return (np.roll(x, 1, -2) + np.roll(x, -1, -2)
            + np.roll(x, 1, -1) + np.roll(x, -1, -1)
            + np.roll(np.roll(x, 1, -2), -1, -1)
            + np.roll(np.roll(x, -1, -2), 1, -1)) / 6.0


def mirror_patterns(m, rng):
    """m target patterns, each exactly mirror-symmetric (fliplr),
    so symmetry calibration and the target agree by construction.
    Variants: half-split, stripes, disc, rings (all mirrored)."""
    yy, xx = np.mgrid[0:N, 0:N]
    base = []
    h = np.ones((N, N)); h[:, N // 2:] = -1.0
    base.append(np.where(xx < N // 2, 1.0, -1.0) * 0 + np.sign(
        np.abs(xx - N / 2 + 0.5) - N / 4))          # symmetric bands
    base.append(np.where((np.abs(xx - N / 2 + 0.5) // 2) % 2 == 0,
                         1.0, -1.0))                # symmetric stripes
    r2 = (xx - N / 2 + 0.5) ** 2 + (yy - N / 2 + 0.5) ** 2
    base.append(np.where(r2 < (N / 3) ** 2, 1.0, -1.0))   # disc
    base.append(np.where((np.sqrt(r2) // 2) % 2 == 0, 1.0, -1.0))  # rings
    out = []
    for i in range(m):
        p = base[i % len(base)].copy()
        if (i // len(base)) % 2:
            p = np.flipud(p)          # duplicate, transformed
        out.append(p)
    return np.array(out)


def ellipse_weights(t, period=20.0, total=0.9, ecc=0.8):
    """Past/present/future weights on a rotating ellipse.
    Phase phi = 2*pi*t/period; the three foci sit 120 deg apart.
    w_k proportional to (1 + ecc*cos(phi - phi_k)); sum = total.
    ecc=0 -> equal thirds (fixed allocation control)."""
    phi = 2 * np.pi * t / period
    raw = np.array([1 + ecc * np.cos(phi - k * 2 * np.pi / 3)
                    for k in range(3)])     # past, present, future
    return total * raw / raw.sum()


def run(seed, bubbles=4, membranes=4, steps=STEPS, f=0.11, G=3.0,
        k_pin=3.0, c_res=0.05, sigma=0.03, rho=0.5, depth=0.85,
        portal_mode="gated", portals=0.10, portal_gain=1.5,
        ellipse="rotating", ellipse_total=0.9, ellipse_ecc=0.8,
        ellipse_period=20.0, calib=0.6, alpha=1.0,
        recreate=True, bmax=12, spawn_theta=0.60, spawn_cooldown=6,
        geometry="hex", observer=False, observer_hook=None,
        return_state=False, cull_at=None, cull_frac=0.5,
        symmetry_project=False, ellipse_lock_at=20,
        inertia=2.0, relax=1.0, anneal_at=None):
    """One infinity-membrane run. Ablations:
    portal_mode none/gated/open; ellipse rotating/fixed/present/
    scrambled (matched null: rotating weights permuted among
    past/present/future each step, same multiset/total/noise)/
    locked (v0.5.0: rotating for ellipse_lock_at steps, then
    phase-locked stationary equal-thirds allocation);
    symmetry_project (v0.5.0, default off): hard symmetry
    calibration limit -- after each update x is projected onto
    its mirror-symmetric component, so random pin/portal masks
    cannot break mirror symmetry of the state;
    calib=0 off; alpha=0 self-knowing determinative factor off;
    recreate=False no self-recreation; cull_at=t deactivates the
    top cull_frac of active bubbles by crystallized at start of
    step t (audit G6 resilience control)."""
    if portal_mode not in ("none", "gated", "open"):
        raise ValueError(portal_mode)
    if ellipse not in ("rotating", "fixed", "present", "scrambled",
                       "locked"):
        raise ValueError(ellipse)
    if not 0.0 <= rho <= 1.0:
        raise ValueError("rho must be in [0, 1]")
    r_scramble = np.random.default_rng(
        np.random.SeedSequence([seed, 3400000]))
    ss = np.random.SeedSequence(seed).spawn(6)
    r_init, r_weak, r_car, r_noise, r_portal, r_spawn = (
        np.random.default_rng(s) for s in ss)
    B, M = bmax, membranes
    h1 = mirror_patterns(M, r_init)
    h = np.tile(h1[None], (B, 1, 1, 1)).astype(float)
    # each initial bubble is a transformed duplicate of the template
    for b in range(bubbles):
        if b % 2:
            h[b] = np.flipud(h[b])
    x = -depth * h + 0.10 * r_init.standard_normal((B, M, N, N))
    weak = r_weak.random((B, M, N, N)) < 0.20
    beta = np.where(weak, 1.8, 1.8)      # repaired weak sites (SETIE)
    pin = np.zeros((B, M, N, N), dtype=bool)
    n_car = int(round(f * N * N))
    for b in range(B):
        for m in range(M):
            pin[b, m].flat[r_car.choice(N * N, size=n_car,
                                        replace=False)] = True
    portal = r_portal.random((M, N, N)) < portals
    active = np.zeros(B, dtype=bool); active[:bubbles] = True
    generation = np.zeros(B, dtype=int)
    last_spawn = np.full(B, -10 ** 9)
    spawns = 0
    u = np.zeros_like(x)
    memory = x.copy()                    # past: exponential memory
    x_prev = x.copy()
    traj, sym_traj, d_traj = [], [], []
    spawn_deltas = []
    culled = 0
    observer_errors = 0
    pre_cull_cryst = post_cull_cryst = None
    portal_flux = 0.0
    mean_fn = hex_mean if geometry == "hex" else cross_mean
    for t in range(steps):
        if cull_at is not None and t == cull_at and active.sum() > 1:
            cryst_now = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
            pre_cull_cryst = float(cryst_now[active].mean())
            order = np.flatnonzero(active)[
                np.argsort(-cryst_now[active])]
            n_cull = int(round(cull_frac * len(order)))
            active[order[:n_cull]] = False
            culled = int(n_cull)
            post_cull_cryst = float(cryst_now[active].mean())
        eta = sigma * (np.sqrt(rho) * r_noise.standard_normal()
                       + np.sqrt(1 - rho)
                       * r_noise.standard_normal(x.shape))
        # carrier-only broadcast buffer (carriers emit own state)
        u = cross_mean(u); u[pin] = x[pin]
        # self-knowing determinative factor per bubble:
        # D = fraction of carriers crystallized on target
        car_hit = (np.abs(x - h) < 0.20) & pin
        D = car_hit.sum(axis=(1, 2, 3)) / np.maximum(
            pin.sum(axis=(1, 2, 3)), 1)          # (B,)
        gain = (1.0 + alpha * D)[:, None, None, None]
        bcast = G * f * u * gain
        # wormhole portals between bubbles (same membrane/site)
        aligned = x * h
        act = active.astype(float)[:, None, None, None]
        denom = np.maximum(act.sum() - 1.0, 1.0)
        partner = ((aligned * act).sum(0, keepdims=True)
                   - aligned * act) / denom
        if portal_mode == "gated":
            partner = np.maximum(partner, 0.0)
        elif portal_mode == "none":
            partner = np.zeros_like(partner)
        portal_field = np.where(portal[None], portal_gain * partner * h,
                                0.0) * gain
        # time ellipse: past (memory) / present (x) / future (h)
        if ellipse == "present":
            w = np.array([0.0, ellipse_total, 0.0])
        elif ellipse == "fixed":
            w = ellipse_weights(t, ellipse_period, ellipse_total, 0.0)
        elif ellipse == "scrambled":
            w = ellipse_weights(t, ellipse_period, ellipse_total,
                                ellipse_ecc)[r_scramble.permutation(3)]
        elif ellipse == "locked" and t >= ellipse_lock_at:
            # phase-locked stationary ellipse: allocation locked
            # to equal thirds after one rotating cycle
            w = ellipse_weights(t, ellipse_period, ellipse_total, 0.0)
        else:
            w = ellipse_weights(t, ellipse_period, ellipse_total,
                                ellipse_ecc)
        portal_flux = float(np.abs(
            portal_field[active]).mean()) if active.any() else 0.0
        ellipse_field = w[0] * memory + w[1] * x + w[2] * h
        # symmetry calibration: pull toward mirror-symmetric part
        sym = 0.5 * (x + np.flip(x, axis=-1))
        calib_field = calib * (sym - x)
        field = (beta * mean_fn(x)
                 + np.where(pin, k_pin * h, 0.0)
                 + bcast + portal_field + 0.5 * portal_field
                 + ellipse_field + calib_field
                 - 4.0 * c_res * h
                 + (inertia * (0.85 ** max(t - anneal_at, 0))
                    if anneal_at is not None and t >= anneal_at
                    else inertia) * (x - x_prev))
        # inertia 2 (SETIE); v0.5.0 anneal_at cools inertia
        # exponentially after the ellipse locks (stationary
        # regime), relax<1 is under-relaxation toward the
        # fixed point. Both default off / canonical.
        x_new = (1.0 - relax) * x + relax * (np.tanh(field) + eta)
        if symmetry_project:
            x_new = 0.5 * (x_new + np.flip(x_new, axis=-1))
        x_prev, x = x, x_new
        memory = 0.85 * memory + 0.15 * x         # past buffer
        if observer and observer_hook is not None:
            view = x[active].copy(); view.flags.writeable = False
            try:
                observer_hook(t, view)  # return ignored, no feedback
            except Exception:
                observer_errors += 1    # isolated; dynamics unchanged
        cryst_b = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
        traj.append(float(cryst_b[active].mean()))
        sym_traj.append(float(np.mean(
            np.abs(x[active] - np.flip(x[active], axis=-1)) / 2)))
        d_traj.append(float(D[active].mean()))
        # self-recreation: crystallized bubble spawns a child
        if recreate and t >= 4:
            for b in range(B):
                if not active[b] or cryst_b[b] < spawn_theta:
                    continue
                if t - last_spawn[b] < spawn_cooldown:
                    continue
                free = np.flatnonzero(~active)
                if len(free) == 0:
                    break
                c = int(free[0])
                active[c] = True
                generation[c] = generation[b] + 1
                h[c] = np.flipud(h[b])            # transformed duplicate
                x[c] = np.flipud(x[b]) + 0.15 * r_spawn.standard_normal(
                    x[c].shape)                   # mutation noise
                memory[c] = x[c]; x_prev[c] = x[c]; u[c] = 0.0
                last_spawn[b] = t; last_spawn[c] = t
                spawns += 1
                child_cryst = float(np.mean(np.abs(x[c] - h[c]) < 0.20))
                spawn_deltas.append(child_cryst - float(cryst_b[b]))
    cryst_b = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
    car_hit_f = (np.abs(x - h) < 0.20) & pin
    D_final = car_hit_f.sum(axis=(1, 2, 3)) / np.maximum(
        pin.sum(axis=(1, 2, 3)), 1)
    # diversity between active bubbles (mean pairwise state distance)
    means = x[active].mean(axis=(1, 2, 3))
    div = float(np.mean(np.abs(means[:, None] - means[None, :]))) \
        if active.sum() > 1 else 0.0
    out = {
        "crystallized": float(cryst_b[active].mean()),
        "cryst_min_bubble": float(cryst_b[active].min()),
        "symmetry_error": sym_traj[-1],
        "self_knowing_D": d_traj[-1],
        "D_final": float(D_final[active].mean()),
        "inheritance_delta": (float(np.mean(spawn_deltas))
                              if spawn_deltas else 0.0),
        "spawn_deltas": spawn_deltas,
        "culled": culled,
        "observer_errors": observer_errors,
        "pre_cull_cryst": pre_cull_cryst,
        "post_cull_cryst": post_cull_cryst,
        "portal_flux": portal_flux,
        "bubbles_final": int(active.sum()),
        "spawns": int(spawns),
        "max_generation": int(generation[active].max()),
        "diversity": div,
        "event": bool(traj[-1] >= EVENT_THETA),
        "traj": traj, "sym_traj": sym_traj, "d_traj": d_traj,
    }
    if return_state:
        out["x"] = x[active]; out["h"] = h[active]
        out["generation"] = generation[active]
    return out


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    keys = ("crystallized", "cryst_min_bubble", "symmetry_error",
            "self_knowing_D", "D_final", "inheritance_delta",
            "portal_flux", "bubbles_final", "spawns",
            "max_generation", "diversity", "event")
    out = {k: float(np.mean([r[k] for r in rs])) for k in keys}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    out["spawns_per_seed"] = [r["spawns"] for r in rs]
    out["gen_per_seed"] = [r["max_generation"] for r in rs]
    return out

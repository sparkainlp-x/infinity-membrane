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
        inertia=2.0, relax=1.0, anneal_at=None,
        spawn_mode="legacy", spawn_mutation=0.15,
        spawn_sharpen_tau=0.35, spawn_pin_inherit=False,
        spawn_flash_lambda=0.35, spawn_flash_kmax=6,
        spawn_flash_margin=0.02, symmetry_correction=0.0,
        sync_kappa=0.0, sync_gated=True,
        suppress_interval=0, suppress_frac=0.25, suppress_start=12,
        relink_mode="mean", relink_power=8.0, relink_gated=True,
        suppress_times=None, suppress_min_age=0,
        wormhole_observer=False, wormhole_observer_hook=None,
        interval_sync_kappa=0.0, interval_gate_eps=0.30,
        interval_gated=True, interval_classes=4,
        interval_sham=False):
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
    step t (audit G6 resilience control).
    v1.3.0 spawn modes (prereg_v1.3.0.md, default legacy):
    symmetry / consensus / consensus_symmetry average the spawn
    base; consensus_symmetry_sharpen additionally restores
    saturation via tanh(A_sym/tau). spawn_mutation is the child
    mutation sd (legacy 0.15); spawn_pin_inherit copies the
    parent carrier mask (flipud) instead of the slot mask.
    v1.4.0 flash modes (prereg_v1.4.0.md): CS base+mutation,
    then sequential gated repair flashes toward a frozen
    reference, auto-stopping when child crystallized reaches
    parent_cryst-spawn_flash_margin, at most spawn_flash_kmax
    cycles of partial projection spawn_flash_lambda. Variants:
    flash_fixed6 / flash1 (no auto stop), flash_open (ungated
    reference), flash_no_symmetry, flash_no_sharpen,
    flash_sham (self-sharpening reference, no consensus).
    v1.5.0 (prereg_v1.5.0.md, defaults off): symmetry_correction
    s in [0,1] partial mirror projection after each update;
    sync_kappa k>=0 crystallization-synchronization coupling
    pulling active bubbles' aligned amplitude toward the gated
    consensus (sync_gated: misaligned/borderline consensus
    passes 0). Order: update -> symmetry correction -> sync.
    Read-only sync metrics (dispersion/phase/lag) never feed
    back into dynamics.
    v1.6.0 (prereg_v1.6.0.md, defaults off): suppress_interval>0
    deactivates the bottom suppress_frac of active bubbles by
    crystallized fraction at steps suppress_start, +interval, ...
    (never below half the active population, never when <4
    active); freed slots refill by self-recreation.
    relink_mode best weights portal partners by eff**relink_power
    (eff = crystallized fraction, self excluded); sham rotates
    the same weights by one active slot; mean is legacy.
    relink_gated clips the relinked partner at 0 (formal-spec
    gate). No RNG consumed by either mechanism.
    v1.7.0 (prereg_v1.7.0.md, defaults off): suppress_times
    tuple schedules suppression events at exactly those steps
    (overrides interval/start); suppress_min_age>0 protects
    bubbles younger than that many steps (initial born_at=-12,
    child born_at=spawn step) from eligibility.
    wormhole_observer samples through the wormhole: read-only
    copy of active state with non-portal sites zeroed, hook
    return ignored, exceptions isolated/counted, interior
    portal-site statistics accumulated read-only. Dynamics
    never branch on observer output. No RNG consumed.
    v1.8.0 (prereg_v1.8.0.md, defaults off): interval-class
    sync -- bubbles partitioned into interval_classes classes
    by slot (unison/fourth/fifth/octave names), each pulled
    toward its class consensus only, gated by a borderline
    band (class consensus <= interval_gate_eps passes 0 when
    interval_gated). interval_sham rotates class assignment
    by one slot (attribution control). Order: update ->
    symmetry correction -> global sync -> interval sync.
    Read-only gate pass fraction never feeds back."""
    if portal_mode not in ("none", "gated", "open"):
        raise ValueError(portal_mode)
    if spawn_mode not in ("legacy", "symmetry", "consensus",
                          "consensus_symmetry",
                          "consensus_symmetry_sharpen",
                          "flash_auto", "flash_fixed6", "flash1",
                          "flash_open", "flash_no_symmetry",
                          "flash_no_sharpen", "flash_sham"):
        raise ValueError(spawn_mode)
    if not np.isfinite(spawn_flash_lambda) \
            or not 0.0 < spawn_flash_lambda <= 1.0:
        raise ValueError("spawn_flash_lambda must be in (0, 1]")
    if not isinstance(spawn_flash_kmax, (int, np.integer)) \
            or spawn_flash_kmax < 0:
        raise ValueError("spawn_flash_kmax must be an int >= 0")
    if not np.isfinite(spawn_flash_margin) \
            or spawn_flash_margin < 0:
        raise ValueError("spawn_flash_margin must be finite >= 0")
    if not np.isfinite(spawn_mutation) or spawn_mutation < 0:
        raise ValueError("spawn_mutation must be finite and >= 0")
    if not np.isfinite(spawn_sharpen_tau) or spawn_sharpen_tau <= 0:
        raise ValueError("spawn_sharpen_tau must be finite and > 0")
    if not np.isfinite(symmetry_correction) \
            or not 0.0 <= symmetry_correction <= 1.0:
        raise ValueError("symmetry_correction must be in [0, 1]")
    if not np.isfinite(sync_kappa) or sync_kappa < 0:
        raise ValueError("sync_kappa must be finite and >= 0")
    if not isinstance(suppress_interval, (int, np.integer)) \
            or suppress_interval < 0:
        raise ValueError("suppress_interval must be an int >= 0")
    if not np.isfinite(suppress_frac) \
            or not 0.0 <= suppress_frac <= 0.5:
        raise ValueError("suppress_frac must be in [0, 0.5]")
    if not isinstance(suppress_start, (int, np.integer)) \
            or suppress_start < 0:
        raise ValueError("suppress_start must be an int >= 0")
    if relink_mode not in ("mean", "best", "sham"):
        raise ValueError(relink_mode)
    if not np.isfinite(relink_power) or relink_power < 0:
        raise ValueError("relink_power must be finite and >= 0")
    if suppress_times is not None:
        if not isinstance(suppress_times, (tuple, list)) \
                or any(not isinstance(t, (int, np.integer))
                       or isinstance(t, bool) for t in suppress_times) \
                or list(suppress_times) != sorted(set(suppress_times)) \
                or any(t < 0 or t >= steps for t in suppress_times):
            raise ValueError(
                "suppress_times must be sorted unique ints in [0, steps)")
        suppress_times = tuple(int(t) for t in suppress_times)
    if not isinstance(suppress_min_age, (int, np.integer)) \
            or isinstance(suppress_min_age, bool) \
            or suppress_min_age < 0:
        raise ValueError("suppress_min_age must be an int >= 0")
    if not np.isfinite(interval_sync_kappa) \
            or interval_sync_kappa < 0:
        raise ValueError("interval_sync_kappa must be finite >= 0")
    if not np.isfinite(interval_gate_eps) \
            or not -1.0 <= interval_gate_eps <= 1.0:
        raise ValueError("interval_gate_eps must be in [-1, 1]")
    if not isinstance(interval_classes, (int, np.integer)) \
            or isinstance(interval_classes, bool) \
            or not 2 <= interval_classes <= 8:
        raise ValueError("interval_classes must be an int in [2, 8]")
    if not isinstance(interval_gated, bool) \
            or not isinstance(interval_sham, bool):
        raise ValueError("interval_gated/interval_sham must be bool")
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
    born_at = np.full(B, -12, dtype=int)   # v1.7.0 age protection
    last_spawn = np.full(B, -10 ** 9)
    spawns = 0
    u = np.zeros_like(x)
    memory = x.copy()                    # past: exponential memory
    x_prev = x.copy()
    traj, sym_traj, d_traj = [], [], []
    spawn_deltas = []
    spawn_raw_deltas = []
    spawn_novelty = []
    flash_used_list = []
    flash_success_list = []
    spawn_mse_deltas = []
    spawn_events = []      # (child, parent_cryst, spawn_step)
    child_deltas_6 = []
    culled = 0
    suppressed_total = 0
    suppress_events = 0
    suppressed_young_protected = 0
    active_steps = 0
    observer_errors = 0
    wormhole_steps = 0
    wormhole_errors = 0
    wormhole_cryst_sum = 0.0
    wormhole_aligned_sum = 0.0
    interval_gate_pass = 0        # v1.8.0 read-only gate metric
    interval_gate_total = 0
    interval_sync_steps = 0
    crossing = np.full(bubbles, -1, dtype=int)  # v1.5.0 sync lag
    pre_cull_cryst = post_cull_cryst = None
    portal_flux = 0.0
    mean_fn = hex_mean if geometry == "hex" else cross_mean
    for t in range(steps):
        suppress_event = (
            t in suppress_times if suppress_times is not None
            else suppress_interval > 0 and t >= suppress_start
            and (t - suppress_start) % suppress_interval == 0)
        if suppress_event and active.sum() >= 4:
            # v1.6.0: suppress inefficient (lowest crystallized)
            # bubbles; slots refill by self-recreation. Ties:
            # lower index ranked less efficient (stable sort).
            # v1.7.0: scheduled times + age protection (eligible
            # only if age >= suppress_min_age; default 0 keeps
            # v1.6.0 behaviour bit-identical).
            cryst_now = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
            act_idx = np.flatnonzero(active)
            order = act_idx[np.argsort(cryst_now[act_idx],
                                       kind="stable")]
            n_act = len(order)
            k_bottom = int(suppress_frac * n_act)
            if suppress_min_age > 0:
                young = (t - born_at[order[:k_bottom]]
                         < suppress_min_age)
                suppressed_young_protected += int(young.sum())
            eligible = order[t - born_at[order] >= suppress_min_age]
            n_sup = min(k_bottom, len(eligible),
                        n_act - int(np.ceil(n_act / 2)))
            if n_sup > 0:
                active[eligible[:n_sup]] = False
                suppressed_total += int(n_sup)
                suppress_events += 1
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
        if relink_mode != "mean" and portal_mode != "none":
            # v1.6.0 relink: partner weighted toward efficient
            # bubbles (best) or same weights rotated (sham).
            eff = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
            w = np.where(active, eff ** relink_power, 0.0)
            if relink_mode == "sham" and active.sum() > 1:
                w_act = np.roll(w[active], 1)
                w = np.zeros_like(w); w[active] = w_act
            wsum = w.sum()
            numer = (aligned * w[:, None, None, None]).sum(
                0, keepdims=True) - aligned * w[:, None, None, None]
            wdenom = wsum - w
            partner = np.where(
                wdenom[:, None, None, None] > 0.0,
                numer / np.maximum(wdenom, 1e-300)[:, None, None, None],
                0.0)
            if relink_gated:
                partner = np.maximum(partner, 0.0)
        else:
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
        if symmetry_correction > 0.0:
            sym_new = 0.5 * (x_new + np.flip(x_new, axis=-1))
            x_new = ((1.0 - symmetry_correction) * x_new
                     + symmetry_correction * sym_new)
        if sync_kappa > 0.0 and active.any():
            aligned_new = x_new * h
            abar = aligned_new[active].mean(axis=0, keepdims=True)
            corr = sync_kappa * h * (abar - aligned_new)
            if sync_gated:
                corr = np.where(abar > 0.0, corr, 0.0)
            x_new = x_new + np.where(active[:, None, None, None],
                                     corr, 0.0)
        if interval_sync_kappa > 0.0 and active.any():
            # v1.8.0 interval-class sync: class-local consensus,
            # borderline band gate (abar_c <= eps passes 0).
            aligned_new = x_new * h
            shift = 1 if interval_sham else 0
            cls = (np.arange(B) + shift) % interval_classes
            corr = np.zeros_like(x_new)
            for c in range(interval_classes):
                members = active & (cls == c)
                if not members.any():
                    continue
                abar_c = aligned_new[members].mean(
                    axis=0, keepdims=True)
                passes = abar_c > interval_gate_eps
                interval_gate_pass += int(passes.sum())
                interval_gate_total += int(passes.size)
                cc = interval_sync_kappa * h * (abar_c - aligned_new)
                if interval_gated:
                    cc = np.where(passes, cc, 0.0)
                corr = corr + np.where(
                    members[:, None, None, None], cc, 0.0)
            x_new = x_new + corr
            interval_sync_steps += 1
        x_prev, x = x, x_new
        memory = 0.85 * memory + 0.15 * x         # past buffer
        if observer and observer_hook is not None:
            view = x[active].copy(); view.flags.writeable = False
            try:
                observer_hook(t, view)  # return ignored, no feedback
            except Exception:
                observer_errors += 1    # isolated; dynamics unchanged
        if wormhole_observer and active.any() and portal.any():
            # v1.7.0 wormhole-inside observer: sample only
            # portal-mask sites, read-only, no feedback.
            diff = np.abs(x[active] - h[active])
            wormhole_cryst_sum += float(
                np.mean(diff[:, portal] < 0.20))
            wormhole_aligned_sum += float(
                np.mean((x[active] * h[active])[:, portal]))
            wormhole_steps += 1
            if wormhole_observer_hook is not None:
                view = np.where(portal[None], x[active], 0.0)
                view.flags.writeable = False
                try:
                    wormhole_observer_hook(t, view)
                except Exception:
                    wormhole_errors += 1  # isolated, counted
        cryst_b = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
        for b0 in range(bubbles):
            if crossing[b0] < 0 and cryst_b[b0] >= 0.60:
                crossing[b0] = t
        active_steps += int(active.sum())
        traj.append(float(cryst_b[active].mean()))
        sym_traj.append(float(np.mean(
            np.abs(x[active] - np.flip(x[active], axis=-1)) / 2)))
        d_traj.append(float(D[active].mean()))
        # v1.3.0 delayed inheritance: child after exactly 6
        # further updates, vs parent crystallized at spawn
        for child, parent_cryst, spawn_t in spawn_events:
            if t == spawn_t + 6 and active[child]:
                child_deltas_6.append(
                    float(cryst_b[child]) - parent_cryst)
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
                generation[c] = generation[b] + 1
                born_at[c] = t
                h[c] = np.flipud(h[b])            # transformed duplicate
                flash_ref = None
                if spawn_mode == "legacy":
                    base = np.flipud(x[b])
                elif spawn_mode == "symmetry":
                    base = np.flipud(0.5 * (x[b]
                                            + np.flip(x[b], axis=-1)))
                else:
                    # aligned amplitude across active bubbles;
                    # x_j*h_j removes each bubble's target sign
                    amp = (x[active] * h[active]).mean(axis=0)
                    amp_raw = amp
                    if spawn_mode in ("consensus_symmetry",
                                      "consensus_symmetry_sharpen") \
                            or spawn_mode.startswith("flash"):
                        amp = 0.5 * (amp + np.flip(amp, axis=-1))
                    amp = np.flipud(amp)
                    if spawn_mode == "consensus_symmetry_sharpen" \
                            or spawn_mode.startswith("flash"):
                        amp = np.tanh(amp / spawn_sharpen_tau)
                    base = h[c] * amp
                    if spawn_mode.startswith("flash") \
                            and spawn_mode != "flash_sham":
                        # gated reference: formal-spec gate eps=0,
                        # misaligned/borderline sites pass 0
                        ref_amp = amp_raw if spawn_mode == "flash_open" \
                            else np.maximum(amp_raw, 0.0)
                        if spawn_mode != "flash_no_symmetry":
                            ref_amp = 0.5 * (
                                ref_amp + np.flip(ref_amp, axis=-1))
                        ref_amp = np.flipud(ref_amp)
                        if spawn_mode != "flash_no_sharpen":
                            ref_amp = np.tanh(
                                ref_amp / spawn_sharpen_tau)
                        flash_ref = h[c] * ref_amp
                active[c] = True   # born now; excluded from consensus
                x[c] = base + spawn_mutation * r_spawn.standard_normal(
                    x[c].shape)                   # mutation noise
                raw_cryst = float(np.mean(np.abs(x[c] - h[c]) < 0.20))
                spawn_raw_deltas.append(raw_cryst - float(cryst_b[b]))
                flashes = 0
                threshold = float(cryst_b[b]) - spawn_flash_margin
                success = raw_cryst >= threshold
                if spawn_mode.startswith("flash"):
                    if spawn_mode == "flash_fixed6":
                        n_cycles = spawn_flash_kmax
                    elif spawn_mode == "flash1":
                        n_cycles = min(1, spawn_flash_kmax)
                    else:
                        n_cycles = spawn_flash_kmax
                    auto = spawn_mode not in ("flash_fixed6", "flash1")
                    for _ in range(n_cycles):
                        if auto and success:
                            break
                        if spawn_mode == "flash_sham":
                            a_c = x[c] * h[c]
                            a_c = 0.5 * (a_c + np.flip(a_c, axis=-1))
                            flash_ref = h[c] * np.tanh(
                                a_c / spawn_sharpen_tau)
                        x[c] = ((1.0 - spawn_flash_lambda) * x[c]
                                + spawn_flash_lambda * flash_ref)
                        flashes += 1
                        success = float(np.mean(
                            np.abs(x[c] - h[c]) < 0.20)) >= threshold
                flash_used_list.append(float(flashes))
                flash_success_list.append(1.0 if success else 0.0)
                spawn_novelty.append(float(np.sqrt(
                    np.mean((x[c] - base) ** 2))))
                if spawn_pin_inherit:
                    pin[c] = np.flipud(pin[b])
                memory[c] = x[c]; x_prev[c] = x[c]; u[c] = 0.0
                last_spawn[b] = t; last_spawn[c] = t
                spawns += 1
                child_cryst = float(np.mean(np.abs(x[c] - h[c]) < 0.20))
                spawn_deltas.append(child_cryst - float(cryst_b[b]))
                spawn_mse_deltas.append(
                    float(np.mean((x[c] - h[c]) ** 2))
                    - float(np.mean((x[b] - h[b]) ** 2)))
                spawn_events.append((c, float(cryst_b[b]), t))
    cryst_b = np.mean(np.abs(x - h) < 0.20, axis=(1, 2, 3))
    car_hit_f = (np.abs(x - h) < 0.20) & pin
    D_final = car_hit_f.sum(axis=(1, 2, 3)) / np.maximum(
        pin.sum(axis=(1, 2, 3)), 1)
    # diversity between active bubbles (mean pairwise state distance)
    means = x[active].mean(axis=(1, 2, 3))
    div = float(np.mean(np.abs(means[:, None] - means[None, :]))) \
        if active.sum() > 1 else 0.0
    # v1.3.0 pairwise state RMS: sqrt(mean pairwise squared
    # per-element distance) = sqrt(2 * mean per-element variance)
    pairwise_rms = float(np.sqrt(
        2.0 * np.mean(np.var(x[active], axis=0)))) \
        if active.sum() > 1 else 0.0
    # v1.5.0 read-only synchronization metrics (no feedback)
    hq = np.rot90(h[active], axes=(-2, -1))
    phi = np.arctan2(np.mean(x[active] * hq, axis=(1, 2, 3)),
                     np.mean(x[active] * h[active], axis=(1, 2, 3)))
    visibility = float(np.abs(np.mean(np.exp(1j * phi)))) \
        if active.any() else 0.0
    censored = int(np.sum(crossing < 0))
    cross_t = np.where(crossing < 0, steps, crossing).astype(float)
    out = {
        "crystallized": float(cryst_b[active].mean()),
        "cryst_dispersion": float(cryst_b[active].std())
        if active.any() else 0.0,
        "phase_visibility": visibility,
        "phase_spread": float(np.sqrt(
            -2.0 * np.log(max(visibility, 1e-12)))),
        "sync_lag_spread": float(cross_t.max() - cross_t.min())
        if bubbles else 0.0,
        "mean_crossing_time": float(cross_t.mean())
        if bubbles else 0.0,
        "sync_censored": censored,
        "cryst_min_bubble": float(cryst_b[active].min()),
        "symmetry_error": sym_traj[-1],
        "self_knowing_D": d_traj[-1],
        "D_final": float(D_final[active].mean()),
        "inheritance_delta": (float(np.mean(spawn_deltas))
                              if spawn_deltas else 0.0),
        "spawn_deltas": spawn_deltas,
        "raw_inheritance_delta": (
            float(np.mean(spawn_raw_deltas))
            if spawn_raw_deltas else 0.0),
        "spawn_novelty_rms": (float(np.mean(spawn_novelty))
                              if spawn_novelty else 0.0),
        "flashes_used": (float(np.mean(flash_used_list))
                         if flash_used_list else 0.0),
        "flash_success_frac": (
            float(np.mean(flash_success_list))
            if flash_success_list else 0.0),
        "spawn_mse_delta": (float(np.mean(spawn_mse_deltas))
                            if spawn_mse_deltas else 0.0),
        "child_delta_6": (float(np.mean(child_deltas_6))
                          if child_deltas_6 else 0.0),
        "child_delta_6_n": len(child_deltas_6),
        "pairwise_state_rms": pairwise_rms,
        "cryst_mass": float(cryst_b[active].sum())
        if active.any() else 0.0,
        "active_steps": int(active_steps),
        "efficiency": float(np.mean(traj)
                            / max(active_steps / max(steps, 1), 1e-300)),
        "suppressed_total": int(suppressed_total),
        "suppress_events": int(suppress_events),
        "suppressed_young_protected": int(suppressed_young_protected),
        "wormhole_steps": int(wormhole_steps),
        "wormhole_observer_errors": int(wormhole_errors),
        "wormhole_portal_cryst": (wormhole_cryst_sum / wormhole_steps
                                  if wormhole_steps else 0.0),
        "wormhole_portal_aligned": (
            wormhole_aligned_sum / wormhole_steps
            if wormhole_steps else 0.0),
        "wormhole_coverage": (float(portal.mean())
                              if wormhole_observer else 0.0),
        "interval_gate_pass_frac": (
            interval_gate_pass / interval_gate_total
            if interval_gate_total else 0.0),
        "interval_sync_steps": int(interval_sync_steps),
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
            "spawn_mse_delta", "child_delta_6", "pairwise_state_rms",
            "raw_inheritance_delta", "spawn_novelty_rms",
            "flashes_used", "flash_success_frac",
            "portal_flux", "bubbles_final", "spawns",
            "max_generation", "diversity", "event")
    out = {k: float(np.mean([r[k] for r in rs])) for k in keys}
    out["cryst_per_seed"] = [r["crystallized"] for r in rs]
    out["spawns_per_seed"] = [r["spawns"] for r in rs]
    out["gen_per_seed"] = [r["max_generation"] for r in rs]
    return out

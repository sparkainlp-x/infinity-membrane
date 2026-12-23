# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Binaural beat + membrane phase locking: classical toy ONLY.

Left/right carriers fc -/+ delta/2. Their sum is an amplitude-
modulated carrier whose envelope oscillates at delta (the beat).
A Kuramoto membrane of phase oscillators can phase-lock to that
envelope in software; a C6 crystal ring senses a beat-modulated
microvolt pattern through the v1.0 passive voltage chain noise
floor. No brain entrainment, EEG, medical, healing, consciousness
or stimulation claim. Audio demo is volume-capped; nothing is
applied to a human beyond ordinary headphone sound the listener
starts and stops.
"""
import numpy as np
from crystal_symmetry import project_orbit, ring_layout, symmetric_source
from brain_water import N, blur, source, validate_safety

FS = 8000.0
DUR = 2.0


def carriers(delta_hz=10.0, fc_hz=200.0, fs=FS, dur=DUR, swap=False):
    t = np.arange(int(fs * dur)) / fs
    d = -delta_hz if swap else delta_hz
    left = np.sin(2 * np.pi * (fc_hz - d / 2) * t)
    right = np.sin(2 * np.pi * (fc_hz + d / 2) * t)
    return t, left, right


def envelope(t, left, right, fc_hz=200.0):
    """Demodulate sum at carrier: low-pass by block averaging."""
    s = left + right
    mixed = s * np.exp(-2j * np.pi * fc_hz * t)
    block = 80  # 10 ms at 8 kHz, kills 2*fc term
    n = len(mixed) // block
    env = mixed[:n * block].reshape(n, block).mean(axis=1)
    return np.arange(n) * block / FS, env


def beat_estimate(delta_hz=10.0, fc_hz=200.0, noise=0.0, seed=0,
                  swap=False):
    rng = np.random.default_rng(seed)
    t, l, r = carriers(delta_hz, fc_hz, swap=swap)
    if noise:
        l = l + rng.normal(0, noise, len(l))
        r = r + rng.normal(0, noise, len(r))
    te, env = envelope(t, l, r, fc_hz)
    # env ~ cos(pi*delta*t) * phase: spectrum peak at delta/2 in
    # complex demodulate; beat = 2 * peak freq, sign from rotation
    spec = np.fft.fft(env - env.mean())
    freqs = np.fft.fftfreq(len(env), d=te[1] - te[0])
    half = len(env) // 2
    k = int(np.argmax(np.abs(spec[1:half])) + 1)
    power = float(np.abs(spec[k]) ** 2 / (np.sum(np.abs(spec) ** 2) + 1e-12))
    return {"beat_hz": float(2 * freqs[k]), "peak_power_frac": power,
            "env_rms": float(np.sqrt(np.mean(np.abs(env) ** 2)))}


def membrane_plv(seed, delta_hz=10.0, coupling=2.0, n_osc=64,
                 steps=2000, dt=0.002, spread_hz=1.5):
    """Kuramoto phases driven by beat envelope phase. PLV of mean
    phase vs drive phase over second half. Drive phase advances at
    delta (envelope), oscillators centred at 10 Hz."""
    rng = np.random.default_rng(seed)
    omega = 2 * np.pi * (10.0 + rng.normal(0, spread_hz, n_osc))
    theta = rng.uniform(0, 2 * np.pi, n_osc)
    drive = 0.0
    plvs = []
    for i in range(steps):
        drive += 2 * np.pi * delta_hz * dt
        mean = np.angle(np.mean(np.exp(1j * theta)))
        dtheta = omega + coupling * np.sin(drive - theta) \
            + 0.5 * np.sin(mean - theta)
        theta = theta + dtheta * dt
        if i >= steps // 2 and i % 10 == 0:
            plvs.append(np.exp(1j * (mean - drive)))
    return float(np.abs(np.mean(plvs)))


def ring_voltage_corr(seed, source_uv=50.0, symmetric=True,
                      projection=False, noise_uv=1.0, observer_hook=None):
    """Beat-modulated pattern sensed on C6 ring, v1.0 noise floor.
    Modulation depth fixed; metric corr with source pattern."""
    rng = np.random.default_rng(seed)
    s = symmetric_source(rng, 6) if symmetric else source(rng)
    field = blur(s, 0.34, 8) / (1.0 + 0.18 * 1.6)
    pos = ring_layout(6)
    vals = np.array([field[y, x] for y, x in pos]) * source_uv
    vals = vals + rng.normal(0, noise_uv, len(pos))
    if projection:
        vals = project_orbit(vals, 6, rings=2)
    if observer_hook is not None:
        view = vals.copy(); view.flags.writeable = False
        observer_hook(view)
    rec_uv = vals / source_uv
    yy, xx = np.mgrid[0:N, 0:N]
    num = np.zeros((N, N)); den = np.zeros((N, N))
    for (y, x), v in zip(pos, rec_uv):
        w = 1.0 / ((yy - y) ** 2 + (xx - x) ** 2 + 4.0)
        num += w * v; den += w
    rec = num / den
    return float(np.corrcoef(rec.ravel(), s.ravel())[0, 1])


def validate_binaural(cfg):
    ok, msg = validate_safety(cfg)
    if not ok:
        return ok, msg
    for bad in ("entrainment_claim", "medical_claim", "healing",
                "consciousness_claim", "stimulation",
                "applied_voltage_v", "crystal_signal_source"):
        if cfg.get(bad):
            return False, f"{bad} not allowed: toy audio/sensing only"
    if cfg.get("volume_dbfs", -20.0) > -12.0:
        return False, "demo volume cap -12 dBFS"
    if cfg.get("flash_hz", 0.0) > 3.0:
        return False, "flash above 3 Hz rejected (WCAG 2.3.1)"
    if cfg.get("mode", "passive_sensing") != "passive_sensing":
        return False, "mode must be passive_sensing"
    return True, "binaural toy config accepted"

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Voltage signal chain, crystal brain-water electrode: toy ONLY.

Passive sensing voltage only: synthetic source pattern scaled in
microvolts -> saline water -> C6 crystal ring electrodes ->
impedance divider -> analog noise (amplifier + Johnson-Nyquist
+ common-mode mismatch conversion) -> gain/offset -> ADC clip
and quantization -> reconstruction. No voltage or current is
applied to a human. No stimulation, brain, EEG, medical,
healing, or energy claim. Not a medical device design.
"""
import numpy as np
from brain_water import N, blur, source, validate_safety
from crystal_symmetry import project_orbit, ring_layout, symmetric_source

K_B = 1.380649e-23  # J/K exact SI


def johnson_uv(re_z_ohm, bw_hz=100.0, temp_k=310.0):
    """Johnson-Nyquist rms noise voltage, microvolts."""
    return float(np.sqrt(4 * K_B * temp_k * re_z_ohm * bw_hz) * 1e6)


def divider(z_in_ohm, z_e_ohm):
    return z_in_ohm / (z_in_ohm + z_e_ohm)


def adc_lsb_uv(bits, gain, v_span=9.0):
    """Input-referred ADC step, microvolts."""
    return v_span / (gain * 2 ** bits) * 1e6


def quantize_uv(vals_uv, bits, gain, offset_mv=0.0, v_rail=4.5):
    """Gain + DC offset, clip at rail, quantize, back to uV in."""
    v_out = gain * (np.asarray(vals_uv) * 1e-6 + offset_mv * 1e-3)
    clipped = np.abs(v_out) >= v_rail
    v_out = np.clip(v_out, -v_rail, v_rail)
    q = 2 * v_rail / 2 ** bits
    v_q = np.round(v_out / q) * q
    return (v_q / gain - offset_mv * 1e-3) * 1e6, clipped


def run(seed, source_uv=50.0, symmetric=False, projection=False,
        z_e=5e3, z_in=1e9, gain=100.0, bits=24, cmrr_db=110.0,
        offset_mv=0.0, v_cm=1.0, bw_hz=100.0,
        amp_noise_nv_sqrt_hz=100.0, observer_hook=None):
    rng = np.random.default_rng(seed)
    s = symmetric_source(rng, 6) if symmetric else source(rng)
    # saline water layer, v0.8/v0.9 parameters
    field = blur(s, 0.34, 8) / (1.0 + 0.18 * 1.6)
    pos = ring_layout(6)  # C6 crystal ring, 12 electrodes
    sig_uv = np.array([field[y, x] for y, x in pos]) * source_uv
    sig_uv = sig_uv * divider(z_in, z_e)
    # analog noise floor, input-referred microvolts rms
    amp_uv = amp_noise_nv_sqrt_hz * np.sqrt(bw_hz) / 1000.0
    john_uv = johnson_uv(z_e, bw_hz)
    noise_uv = float(np.hypot(amp_uv, john_uv))
    vals = sig_uv + rng.normal(0, noise_uv, len(pos))
    # common-mode converted to differential by impedance mismatch:
    # per-electrode fraction of Vcm/10^(CMRR/20), random sign/scale
    cm_uv = v_cm * 1e6 / 10 ** (cmrr_db / 20.0)
    mismatch = rng.normal(0, 1, len(pos))
    mismatch = mismatch / (np.std(mismatch) + 1e-9)
    vals = vals + cm_uv * mismatch
    if projection:
        vals = project_orbit(vals, 6, rings=2)
    vals_q, clipped = quantize_uv(vals, bits, gain, offset_mv)
    if observer_hook is not None:
        view = vals_q.copy(); view.flags.writeable = False
        observer_hook(view)
    # inverse-distance reconstruction, back to pattern units
    rec_uv = vals_q / source_uv
    yy, xx = np.mgrid[0:N, 0:N]
    num = np.zeros((N, N)); den = np.zeros((N, N))
    for (y, x), v in zip(pos, rec_uv):
        w = 1.0 / ((yy - y) ** 2 + (xx - x) ** 2 + 4.0)
        num += w * v; den += w
    rec = num / den
    if np.std(rec) < 1e-12:
        corr = 0.0
    else:
        corr = float(np.corrcoef(rec.ravel(), s.ravel())[0, 1])
    return {"corr": corr,
            "electrode_rms_uv": float(np.sqrt(np.mean(sig_uv ** 2))),
            "noise_floor_uv": noise_uv,
            "johnson_uv": john_uv,
            "lsb_uv": adc_lsb_uv(bits, gain),
            "clip_frac": float(np.mean(clipped))}


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    return {key: float(np.mean([r[key] for r in rs])) for key in rs[0]}


def validate_voltage(cfg):
    """Passive sensing only. Any applied voltage/current to a
    human, or stimulation of any kind, is rejected."""
    ok, msg = validate_safety(cfg)
    if not ok:
        return ok, msg
    for bad in ("applied_voltage_v", "applied_voltage_mv",
                "stimulation_voltage_v", "stimulation_current_ma",
                "injected_current_ua", "healing", "energy_claim",
                "crystal_signal_source", "consciousness_claim"):
        if cfg.get(bad):
            return False, f"{bad} not allowed: passive sensing only"
    if cfg.get("mode", "passive_sensing") != "passive_sensing":
        return False, "mode must be passive_sensing"
    return True, "passive sensing voltage config accepted"

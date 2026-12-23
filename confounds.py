# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Synthetic confounding controls, brain-water/voltage/crystal/
binaural chain: classical toy ONLY, passive sensing only.

Time-series model (microvolts, seconds) of the confounds that can
imitate or bury a passive microvolt signal, and of the controls
that remove them:

  mains hum 50/60 Hz (+3rd harmonic) common-mode, converted to
    differential by electrode-impedance mismatch and finite CMRR;
  electrode polarization: half-cell offset + exponential settling,
    material-dependent, clipping a DC-coupled front end;
  leakage: amplifier input bias current through electrode
    impedance (offset) and insulation leakage resistance lowering
    the effective input impedance (more hum conversion);
  drift: per-electrode linear + slow-sine drift over the epoch,
    impedance growth (drying) making bias/hum terms grow;
  reference/ground: reference-electrode noise and drift appear,
    inverted, in every channel; a mixed-metal reference adds a
    galvanic offset; ground-loop voltage is common-mode and only
    becomes differential through mismatch;
  sampling: aliasing of mains / binaural-carrier crosstalk into
    the signal band, anti-alias filtering before sampling, a
    post-sampling notch that cannot touch an alias;
  electrode material: Ag/AgCl vs Pt/Au/stainless/dry-carbon
    parameter sets (offset, drift, impedance, settling).

Controls modelled: correct vs wrong notch, AC coupling /
detrending before gain, average re-referencing, impedance
balancing, shielding (lower common-mode), anti-alias filter,
matched reference material, sham (zero source).

HONEST LIMITS. All parameters are illustrative synthetic orders
of magnitude chosen to expose mechanisms, NOT datasheet values,
NOT measurements, and NOT evidence about real electrodes, brains,
EEG, or any living system. A synthetic PASS means the pipeline
detects/removes a confound that was injected by construction;
it validates the control logic, never the biology. No voltage
or current is applied to a human. No stimulation, entrainment,
medical, healing, consciousness, or energy claim. Not a device
design and not instructions to build or wear anything. Any real
phantom work belongs to a credentialed lab with ethics approval
and certified equipment; none exists here.
"""
import numpy as np
from brain_water import N, blur, source, validate_safety
from crystal_symmetry import project_orbit, ring_layout
from voltage import johnson_uv, quantize_uv

# Illustrative synthetic material parameters (orders of magnitude
# only; see module docstring). offset/drift/polarization grow and
# impedance rises as electrodes become more polarizable / drier.
# half_cell_mv is relative to Ag/AgCl, for mixed-metal reference
# galvanic offset only.
MATERIALS = {
    "ag_agcl":    dict(offset_sd_mv=0.3, drift_uv=20.0,
                       ze_ohm=5e3, pol_sd_mv=0.2, pol_tau_s=2.0,
                       half_cell_mv=0.0),
    "platinum":   dict(offset_sd_mv=5.0, drift_uv=200.0,
                       ze_ohm=30e3, pol_sd_mv=3.0, pol_tau_s=5.0,
                       half_cell_mv=80.0),
    "gold":       dict(offset_sd_mv=10.0, drift_uv=400.0,
                       ze_ohm=20e3, pol_sd_mv=6.0, pol_tau_s=5.0,
                       half_cell_mv=120.0),
    "stainless":  dict(offset_sd_mv=40.0, drift_uv=1500.0,
                       ze_ohm=100e3, pol_sd_mv=25.0, pol_tau_s=8.0,
                       half_cell_mv=200.0),
    "dry_carbon": dict(offset_sd_mv=15.0, drift_uv=800.0,
                       ze_ohm=500e3, pol_sd_mv=10.0, pol_tau_s=8.0,
                       half_cell_mv=100.0),
}

SIGNAL_HZ = 10.0  # beat / pattern modulation frequency of the toy


def alias_hz(freq_hz, fs_hz):
    """Frequency a tone folds to when sampled at fs_hz."""
    f = abs(freq_hz) % fs_hz
    return float(min(f, fs_hz - f))


def aa_attenuation(freq_hz, fs_hz, order=4):
    """Analog anti-alias low-pass magnitude (Butterworth proxy,
    corner at 0.8 * Nyquist) applied BEFORE sampling."""
    fc = 0.8 * fs_hz / 2.0
    return float(1.0 / np.sqrt(1.0 + (freq_hz / fc) ** (2 * order)))


def bias_offset_uv(bias_current_na, ze_ohm):
    """Leakage/bias-current offset: V = I_b * Z_e, microvolts.
    1 nA through 1 kohm = 1 uV."""
    return float(bias_current_na * ze_ohm / 1000.0)


def hum_conversion(ze_ohm, ze_ref_ohm, z_in_eff_ohm, cmrr_db):
    """Fraction of common-mode voltage appearing differentially:
    impedance-mismatch term plus finite-CMRR term."""
    return float((ze_ohm - ze_ref_ohm) / z_in_eff_ohm
                 + 10 ** (-cmrr_db / 20.0))


def _highpass(x, fs, fc=0.5):
    """Causal 1-pole high-pass (AC coupling proxy) by FFT
    convolution with its exponential kernel. A constant offset
    gives a decaying power-on transient (tau = 1/(2*pi*fc));
    discarding the first seconds is part of the control."""
    rc = 1.0 / (2 * np.pi * fc)
    a = rc / (rc + 1.0 / fs)
    m = int(min(x.shape[1], 12 * rc * fs))
    kernel = np.empty(m)
    kernel[0] = a
    if m > 1:
        kernel[1:] = a * (a - 1.0) * a ** np.arange(m - 1)
    size = 1 << int(np.ceil(np.log2(x.shape[1] + m)))
    spec = np.fft.rfft(x, n=size, axis=1)
    kspec = np.fft.rfft(kernel, n=size)
    return np.fft.irfft(spec * kspec[None, :], n=size,
                         axis=1)[:, :x.shape[1]]


def _notch(x, fs, notch_hz):
    """FFT notch at fundamental + 3rd harmonic. A notch at or
    above Nyquist is a no-op: it cannot remove an alias."""
    if notch_hz is None or notch_hz >= fs / 2.0:
        return x
    spec = np.fft.rfft(x, axis=1)
    freqs = np.fft.rfftfreq(x.shape[1], d=1.0 / fs)
    for f0 in (notch_hz, 3.0 * notch_hz):
        if f0 < fs / 2.0:
            spec[:, np.abs(freqs - f0) <= freqs[1]] = 0.0
    return np.fft.irfft(spec, n=x.shape[1], axis=1)


def run(seed, material="ag_agcl", ref_material=None,
        source_uv=50.0, signal_hz=SIGNAL_HZ, fs=500.0, dur=20.0,
        mains_hz=60.0, v_cm_v=1.0, shield=1.0, cmrr_db=110.0,
        mismatch_sd=0.10, polarization=1.0, drift_scale=1.0,
        bias_current_na=0.05, r_leak_ohm=1e12, z_in_ohm=1e9,
        drying_frac=0.0, ref_noise_uv=0.0, ref_drift_uv=0.0,
        ground_loop_v=0.0, carrier_hz=200.0, carrier_xtalk_uv=0.0,
        bad_electrode_uv=0.0, projection=False,
        notch_hz=None, ac_couple=False, average_reference=False,
        anti_alias=False, discard_s=0.0, gain=200.0, bits=24,
        observer_hook=None):
    """One synthetic epoch. Returns pattern-reconstruction corr
    (lock-in amplitude at signal_hz), amplitude error, broadband
    residual, hum-band RMS, clip fraction, offset RMS.

    Front end is DC-coupled by default (worst case for offsets);
    ac_couple=True high-passes each channel (<0.5 Hz) before gain,
    modelling AC coupling / offset servo. gain 200, rail +-4.5 V (v1.0).
    """
    rng = np.random.default_rng(seed)
    mat = MATERIALS[material]
    ref_mat = MATERIALS[ref_material or material]
    pos = ring_layout(6)  # C6 crystal ring, 12 electrodes
    k = len(pos)
    s = source(rng)
    field = blur(s, 0.34, 8) / (1.0 + 0.18 * 1.6)  # saline, v0.8+
    amp_true = np.array([field[y, x] for y, x in pos]) * source_uv

    n = int(round(fs * dur))
    t = np.arange(n) / fs
    ze = mat["ze_ohm"] * np.exp(rng.normal(0, mismatch_sd, k))
    ze_ref = ref_mat["ze_ohm"] * float(np.exp(rng.normal(0, mismatch_sd)))
    z_in_eff = 1.0 / (1.0 / z_in_ohm + 1.0 / r_leak_ohm)
    divider = z_in_eff / (z_in_eff + ze)
    grow = 1.0 + drying_frac * (t / dur)  # impedance growth, drying

    def aa(freq):
        return aa_attenuation(freq, fs) if anti_alias else 1.0

    # --- true signal (signed pattern amplitude, sine modulation)
    sig = np.outer(amp_true * divider,
                   np.sin(2 * np.pi * signal_hz * t))
    x = sig.copy()

    # --- mains hum + ground loop: common-mode, mismatch-converted
    v_cm_uv = (v_cm_v * shield + ground_loop_v) * 1e6
    conv = np.array([hum_conversion(z, ze_ref, z_in_eff, cmrr_db)
                     for z in ze])
    hum_wave = (np.sin(2 * np.pi * mains_hz * t) * aa(mains_hz)
                + 0.3 * np.sin(2 * np.pi * 3 * mains_hz * t)
                * aa(3 * mains_hz))
    x = x + np.outer(conv * v_cm_uv, hum_wave * grow)

    # --- binaural carrier crosstalk pickup (common, random scale)
    if carrier_xtalk_uv:
        scale = rng.normal(1.0, 0.3, k)
        x = x + np.outer(scale * carrier_xtalk_uv * aa(carrier_hz),
                         np.sin(2 * np.pi * carrier_hz * t))

    # --- polarization offset + settling, leakage bias offset
    offset_uv = (rng.normal(0, mat["offset_sd_mv"], k) * 1000.0
                 * polarization)
    pol_uv = (rng.normal(0, mat["pol_sd_mv"], k) * 1000.0
              * polarization)
    settle = 1.0 - np.exp(-t / mat["pol_tau_s"])
    x = x + offset_uv[:, None] + np.outer(pol_uv, settle)
    bias_uv = np.array([bias_offset_uv(bias_current_na, z)
                        for z in ze])
    x = x + np.outer(bias_uv, grow)

    # --- drift: linear ramp + slow sine, per electrode
    ramp = rng.normal(0, mat["drift_uv"], k) * drift_scale
    slow_amp = rng.normal(0, mat["drift_uv"] / 2.0, k) * drift_scale
    slow_ph = rng.uniform(0, 2 * np.pi, k)
    x = x + np.outer(ramp, t / dur - 0.5) \
        + slow_amp[:, None] * np.sin(2 * np.pi * 0.05 * t
                                     + slow_ph[:, None])
    if bad_electrode_uv:  # one failing contact, drift-like ramp
        x[0] = x[0] + bad_electrode_uv * (t / dur - 0.5)

    # --- reference electrode: noise + drift + galvanic offset,
    #     subtracted from every channel (common, inverted)
    ref = np.zeros(n)
    if ref_noise_uv:
        ref = ref + rng.normal(0, ref_noise_uv, n)
    if ref_drift_uv:
        ref = ref + rng.normal(0, ref_drift_uv) * (t / dur - 0.5)
    galvanic_uv = (ref_mat["half_cell_mv"]
                   - mat["half_cell_mv"]) * 1000.0
    ref = ref + galvanic_uv
    x = x - ref[None, :]

    # --- amplifier + Johnson noise (input-referred)
    amp_uv = 100.0 * np.sqrt(100.0) / 1000.0  # 100 nV/rtHz, 100 Hz
    noise_sd = np.array([np.hypot(amp_uv, johnson_uv(z))
                         for z in ze])
    x = x + rng.normal(0, 1, (k, n)) * noise_sd[:, None]

    offset_rms_mv = float(np.sqrt(np.mean(
        (offset_uv + bias_uv - galvanic_uv) ** 2)) / 1000.0)

    # --- controls, in signal-chain order
    sig_cmp = sig
    amp_cmp = amp_true
    if average_reference:
        x = x - x.mean(axis=0, keepdims=True)
        sig_cmp = sig - sig.mean(axis=0, keepdims=True)
        amp_cmp = amp_true - amp_true.mean()
    if ac_couple:  # causal 1-pole high-pass fc=0.5 Hz before
        # gain: removes offset, most settling and drift -- and
        # attenuates any true signal below ~0.5 Hz (the cost)
        x = _highpass(x, fs)
    vals_q, clipped = quantize_uv(x, bits, gain, offset_mv=0.0)
    x = _notch(vals_q, fs, notch_hz)
    if discard_s:  # settling wait: estimators see retained part
        keep = t >= discard_s
        x, sig_cmp, clipped, t = x[:, keep], sig_cmp[:, keep], \
            clipped[:, keep], t[keep]
        n = x.shape[1]

    if observer_hook is not None:
        view = x.copy(); view.flags.writeable = False
        observer_hook(view)

    # --- estimators: lock-in amplitude at signal_hz + broadband
    ref_sin = np.sin(2 * np.pi * signal_hz * t)
    amp_est = 2.0 * (x @ ref_sin) / n
    if projection:  # C6 orbit projection (crystal prior, v0.9)
        amp_est = project_orbit(amp_est, 6, rings=2)
    broadband_err = float(np.sqrt(np.mean((x - sig_cmp) ** 2)))
    # hum-band RMS: FFT power at the (possibly aliased) mains bin;
    # when the alias lands on signal_hz this bin also holds signal
    spec = np.fft.rfft(x, axis=1)
    freqs = np.fft.rfftfreq(n, d=1.0 / fs)
    f_alias = alias_hz(mains_hz, fs)
    band = np.abs(freqs - f_alias) <= freqs[1]
    hum_rms = float(np.sqrt(np.sum(np.abs(spec[:, band]) ** 2)
                            / (k * (n / 2.0) ** 2) / 2.0))

    if source_uv > 0:
        rec_amp = amp_est / source_uv
        yy, xx = np.mgrid[0:N, 0:N]
        num = np.zeros((N, N)); den = np.zeros((N, N))
        for (y, xx_), v in zip(pos, rec_amp):
            w = 1.0 / ((yy - y) ** 2 + (xx - xx_) ** 2 + 4.0)
            num += w * v; den += w
        rec = num / den
        corr = (float(np.corrcoef(rec.ravel(), s.ravel())[0, 1])
                if np.std(rec) > 1e-12 else 0.0)
    else:
        corr = 0.0  # sham: no source, corr undefined by design
    return {"corr": corr,
            "amp_err_rms_uv": float(np.sqrt(
                np.mean((amp_est - amp_cmp) ** 2))),
            "amp_rms_uv": float(np.sqrt(np.mean(amp_est ** 2))),
            "broadband_err_uv": broadband_err,
            "hum_rms_uv": hum_rms,
            "clip_frac": float(np.mean(clipped)),
            "offset_rms_mv": offset_rms_mv}


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    return {key: float(np.mean([r[key] for r in rs])) for key in rs[0]}


def validate_confounds(cfg):
    """Passive sensing only. Any applied voltage/current,
    stimulation, entrainment, or claim config is rejected;
    demo caps from v1.1 carry over."""
    ok, msg = validate_safety(cfg)
    if not ok:
        return ok, msg
    for bad in ("applied_voltage_v", "applied_voltage_mv",
                "stimulation_voltage_v", "stimulation_current_ma",
                "injected_current_ua", "stimulation", "healing",
                "energy_claim", "crystal_signal_source",
                "consciousness_claim", "entrainment_claim",
                "medical_claim", "human_subject",
                "ground_current_injection_ma"):
        if cfg.get(bad):
            return False, f"{bad} not allowed: passive sensing only"
    if cfg.get("mode", "passive_sensing") != "passive_sensing":
        return False, "mode must be passive_sensing"
    for k in ("volume_dbfs", "flash_hz"):
        v = cfg.get(k, 0.0)
        if not isinstance(v,(int,float)) or v != v:
            return False, f"{k} must be a finite number"
    if cfg.get("volume_dbfs", -20.0) > -12.0:
        return False, "demo volume cap -12 dBFS"
    if cfg.get("flash_hz", 0.0) > 3.0:
        return False, "flash above 3 Hz rejected (WCAG 2.3.1)"
    return True, "passive confound-control config accepted"

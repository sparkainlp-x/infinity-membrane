# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Interval (phonetic) binaural arithmetic: classical toy ONLY.

Math calls it a rotation number, physics a frequency ratio,
music an interval (syntonate post, 3:2 figure). Here all three
are the same arithmetic object: a ratio p/q. Intervals carry
phonetic/solfege names and cents = 1200*log2(ratio). The
binaural part is signal arithmetic on synthetic tones: left
carrier at base, right carrier at base*ratio, difference
(beat) frequency |fR - fL| recovered by FFT peak per channel.
Rotation locking is a simulated phase oscillator pulled to a
p:q phase-advance ratio by harmonic coupling. No hearing
perception, brain entrainment, EEG, medical, healing,
consciousness or stimulation claim; 3:2 is a ratio, not a
place. Nothing is applied to a human.
"""
import math
from fractions import Fraction

import numpy as np

from binaural import validate_binaural

# name, ratio, phonetic/solfege label
_INTERVAL_DEFS = (
    ("unison", Fraction(1, 1), "do"),
    ("minor_third", Fraction(6, 5), "me"),
    ("major_third", Fraction(5, 4), "mi"),
    ("fourth", Fraction(4, 3), "fa"),
    ("fifth", Fraction(3, 2), "sol"),
    ("octave", Fraction(2, 1), "do'"),
)


def cents(ratio):
    """Interval size in cents: 1200*log2(ratio)."""
    ratio = float(ratio)
    if not math.isfinite(ratio) or ratio <= 0:
        raise ValueError("ratio must be finite and > 0")
    return 1200.0 * math.log2(ratio)


def rotation_number(ratio):
    """Phase turns per drive turn, fractional part (rho mod 1)."""
    ratio = float(ratio)
    if not math.isfinite(ratio) or ratio <= 0:
        raise ValueError("ratio must be finite and > 0")
    return ratio - math.floor(ratio)


def interval_table():
    """Phonetic interval table: name, ratio, cents, rho."""
    out = []
    for name, frac, phonetic in _INTERVAL_DEFS:
        r = float(frac)
        out.append({
            "name": name,
            "phonetic": phonetic,
            "ratio": r,
            "fraction": f"{frac.numerator}:{frac.denominator}",
            "cents": cents(r),
            "rotation_number": rotation_number(r),
        })
    return out


def interval_by_name(name):
    for row in interval_table():
        if row["name"] == name:
            return row
    raise ValueError(f"unknown interval {name!r}")


def _fft_peak_hz(signal, fs):
    spec = np.abs(np.fft.rfft(signal - signal.mean()))
    freqs = np.fft.rfftfreq(len(signal), d=1.0 / fs)
    k = int(np.argmax(spec[1:]) + 1)
    return float(freqs[k])


def binaural_interval(base_hz=100.0, ratio=1.5, fs=8000.0, dur=2.0):
    """Stereo carriers at base and base*ratio; recover each
    channel frequency by FFT peak. Beat = |fR - fL| (signal
    arithmetic only, no perception claim)."""
    if not (math.isfinite(base_hz) and base_hz > 0):
        raise ValueError("base_hz must be finite and > 0")
    if not (math.isfinite(ratio) and ratio > 0):
        raise ValueError("ratio must be finite and > 0")
    t = np.arange(int(fs * dur)) / fs
    left = np.sin(2 * np.pi * base_hz * t)
    right = np.sin(2 * np.pi * base_hz * ratio * t)
    f_left = _fft_peak_hz(left, fs)
    f_right = _fft_peak_hz(right, fs)
    return {
        "base_hz": float(base_hz),
        "ratio": float(ratio),
        "f_left_hz": f_left,
        "f_right_hz": f_right,
        "recovered_ratio": f_right / f_left,
        "beat_hz": abs(f_right - f_left),
        "cents": cents(ratio),
    }


def rotation_locking(ratio=1.5, coupling=60.0, detune_hz=0.7,
                     drive_hz=2.0, steps=20000, dt=0.001):
    """Follower phase oscillator, natural frequency detuned
    from ratio*drive, harmonic coupling sin(p*theta_drive -
    q*theta_follower) for ratio p/q (locks follower advance at
    p/q of drive; prereg_v1.8.0.md wrote the inverse form,
    disclosed in results_v1.8.0.md). Measured rotation ratio =
    follower phase advance / drive phase advance, second half.
    coupling=0 is the uncoupled detuned control."""
    frac = Fraction(ratio).limit_denominator(16)
    p, q = frac.numerator, frac.denominator
    omega_drive = 2 * np.pi * drive_hz
    omega_nat = 2 * np.pi * (ratio * drive_hz + detune_hz)
    theta_d = 0.0
    theta_f = 0.3
    adv_d = 0.0
    adv_f = 0.0
    for i in range(steps):
        d_f = omega_nat + coupling * math.sin(
            p * theta_d - q * theta_f)
        theta_d += omega_drive * dt
        theta_f += d_f * dt
        if i >= steps // 2:
            adv_d += omega_drive * dt
            adv_f += d_f * dt
    return {
        "ratio_target": float(ratio),
        "fraction": f"{p}:{q}",
        "coupling": float(coupling),
        "measured_ratio": adv_f / adv_d,
    }


def validate_interval_config(cfg):
    """Reuse binaural safety: no entrainment/medical/healing/
    consciousness/stimulation claim, volume/flash caps."""
    ok, msg = validate_binaural(cfg)
    if not ok:
        return ok, msg
    ratio = cfg.get("ratio", 1.5)
    if not (isinstance(ratio, (int, float))
            and math.isfinite(ratio) and ratio > 0):
        return False, "ratio must be finite and > 0"
    return True, "interval toy config accepted"

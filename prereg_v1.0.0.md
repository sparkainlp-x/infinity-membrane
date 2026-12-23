<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.0.0 — Voltage, crystal brain-water electrode (classical toy)
Frozen 2026-12-22 before v1.0 runs. Jean: "Add voltage."
Passive sensing voltage ONLY. No voltage or current is applied
to a human, no stimulation, no brain/EEG/medical/healing/energy
claim. "Brain" remains a synthetic source-pattern metaphor;
crystal remains symmetric shell geometry (v0.9). This is a
signal-chain arithmetic toy, not a medical device design.
Fresh paired seeds 10110000+i / 10120000+i, n=96+96. FAILs kept.

Literature scale anchors (order of magnitude, not design specs):
scalp EEG-like signals ~1-100 uV, electrode DC offsets can be
hundreds of mV, wet electrode impedance ~1-50 kohm (dry higher),
amplifier input impedance >> electrode impedance, 24-bit ADCs
common in research front ends. Johnson-Nyquist noise
v_rms = sqrt(4 k_B T Re(Z) BW). ADC quantization step
q = V_span/(gain * 2^bits) input-referred, rms q/sqrt(12),
ideal SNR 6.02*bits + 1.76 dB full-scale sine.

Model: synthetic source pattern (std 1) scaled to source_uv RMS
(10 / 50 / 100 uV, plus 1 mV arm) -> saline water blur (v0.8)
-> C6 crystal ring layout, 12 electrodes (v0.9), optional C6
orbit projection -> impedance divider Zin/(Zin+Ze) -> noise:
amplifier 100 nV/sqrt(Hz) over BW=100 Hz (=1 uV rms),
Johnson noise at T=310 K from Re(Z)=Ze, common-mode residual
Vcm=1 V converted per-electrode by mismatch (CMRR arm) ->
gain + residual DC offset -> ADC clip at +-4.5 V, quantize
(bits, V_span=9 V) -> input-referred volts -> inverse-distance
reconstruction. Metrics: corr with source, electrode signal
RMS uV, total input-referred noise floor uV rms, clipping
fraction. Canonical: source 50 uV, Ze=5 kohm, Zin=1 Gohm,
gain=100, bits=24, CMRR=110 dB, offset residual 0 (AC-coupled).

- H1 source scaling: corr(50 uV) > corr(10 uV) + 0.02
  (fixed analog noise floor bites at 10 uV)
- H2 ceiling: corr(1 mV) - corr(100 uV) < 0.01 in absolute
  value (spatial reconstruction, not voltage, limits corr)
- H3 impedance divider: at Ze=200 kohm, corr(Zin=1 Gohm) >
  corr(Zin=1 Mohm) + 0.02
- H4 electrode impedance: at Zin=1 Mohm, corr(Ze=200 kohm) <
  corr(Ze=5 kohm) - 0.02 (divider + Johnson + mismatch)
- H5 ADC bits: corr(24-bit) > corr(12-bit) + 0.02 at gain=100
  (12-bit input-referred LSB ~22 uV swamps the signal)
- H6 ADC plateau: |corr(24-bit) - corr(16-bit)| < 0.01 at
  gain=100 (analog noise floor dominates past 16 bits)
- H7 offset clipping: gain=1000 with 100 mV DC offset (not
  AC-coupled) clipping fraction > 0.90 and corr < canonical
  gain=100 AC-coupled corr - 0.02, despite finer LSB
- H8 crystal projection in volts: C6 projection on C6-symmetric
  source at 50 uV corr > no projection + 0.02; and on
  asymmetric source corr < no projection - 0.02 (both required)
- H9 common-mode: corr(CMRR=60 dB) < corr(CMRR=110 dB) - 0.02
  at Vcm=1 V (mismatch conversion dominates)
- H10 observer shadow diff exact 0.0, write raises; safety
  validator rejects any stimulation / applied-voltage-to-human
  config and accepts passive-sensing-only config

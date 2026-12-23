<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.2.0 — Confounding controls (toy, passive only)
Frozen 2026-12-22 before v1.2 fresh runs. Pilot on excluded
seeds 900000s (n=24) disclosed; bars below frozen after pilot,
before fresh runs. Fresh paired seeds 12110000+i / 12120000+i,
n=96+96. FAILs kept, bars not moved after fresh runs.

Synthetic time-series confound model (`confounds.py`, controls
catalogue `CONTROLS.md`): C6 crystal ring, saline water layer,
50 uV pattern modulated at 10 Hz, 20 s epoch, DC-coupled gain
200 / rail +-4.5 V unless a control says otherwise. Confounds:
mains hum 50/60 Hz + 3rd harmonic converted by impedance
mismatch / finite CMRR, electrode polarization offset+settling,
leakage (bias current x impedance; insulation leakage lowering
effective input impedance), drift, reference noise/drift and
mixed-metal galvanic offset, ground-loop common-mode, sampling
aliasing of mains and of 200 Hz binaural-carrier crosstalk,
electrode material parameter sets. Controls: correct vs wrong
notch, AC coupling (1-pole HP 0.5 Hz) + settling discard,
average re-reference, impedance balancing, shielding, anti-alias
filter before sampling, matched reference, sham zero source.

Classical toy ONLY. Parameters are illustrative synthetic orders
of magnitude, not datasheet values or measurements. A PASS means
the pipeline removes a confound injected by construction; it is
not evidence about real electrodes, brains, EEG, medicine, or
living systems. No stimulation, entrainment, healing, or energy
claim; nothing applied to a human. Isolated arms switch the
other confounds off (polarization=0 / drift_scale=0) so each
mechanism is measured alone; H16 recombines them.

Metrics: corr = lock-in (10 Hz) amplitude pattern reconstruction
corr (geometry ceiling ~0.69); ampErr = lock-in amplitude RMS
error uV; bb = broadband residual RMS uV; hum = mains-band RMS
uV; clip = clipped sample fraction. Note preregistered
expectation: hum orthogonal to the 10 Hz lock-in hurts bb/hum,
not ampErr, unless it aliases into band or clips.

- H1 mismatch hum (stainless iso): hum(mismatch_sd=0.5) >=
  10x hum(0.02) and bb ratio >= 5
- H2 notch 60 Hz mains (iso): hum(notch60) <= 0.1x hum(none)
  and hum(notch50, wrong) >= 0.8x hum(none)
- H3 notch 50 Hz mains (iso): hum(notch50) <= 0.1x hum(none)
  and hum(notch60, wrong) >= 0.8x hum(none)
- H4 shielding/CMRR (iso): hum(shield=0.01) <= 0.1x hum(none);
  balanced Ag/AgCl hum(CMRR 60 dB) >= 50x hum(CMRR 110 dB)
- H5 material polarization, DC-coupled: clip(stainless) >=
  0.30, clip(Ag/AgCl) <= 0.01, clip(gold) strictly between,
  corr(stainless) <= corr(Ag/AgCl) - 0.10
- H6 AC rescue: stainless AC+discard2s clip <= 0.01,
  corr >= corr(Ag/AgCl AC) - 0.02, ampErr <= 2 uV,
  bb <= 0.1x bb(stainless DC)
- H7 leakage bias (dry iso): bias 50 nA corr <= bias 0.05 nA
  corr - 0.20 and clip >= 0.50; AC+discard2s corr >= 0.65
- H8 leakage resistance (stainless iso): hum(R_leak=10 Mohm)
  >= 20x hum(R_leak=1 Tohm)
- H9 drift (pol=0): bb(stainless) >= 20x bb(Ag/AgCl);
  AC+discard2s bb <= 0.2x bb(stainless raw); lock-in ampErr
  (stainless raw) <= 3 uV (narrowband drift rejection)
- H10 reference (AC+discard2s): ref noise 20 uV + drift
  500 uV bb >= 3x clean bb; average-reference bb <= 0.5x
  contaminated bb and <= 1.5x clean bb
- H11 mixed-metal reference: stainless ref / Ag/AgCl
  electrodes clip >= 0.90 and corr <= 0.10; matched ref
  clip <= 0.01; AC+discard5s+notch60 rescue corr >= 0.65
- H12 ground loop (iso, Vcm=0, ground 0.5 V): hum(mismatch
  0.5) >= 10x hum(balanced 0.02) — ground voltage alone is
  common-mode, mismatch makes it differential
- H13 sampling alias mains (iso stainless mismatch 0.5,
  fs=70 Hz, 60 Hz folds to 10 Hz): ampErr >= 20 uV and
  corr <= 0.60; anti-alias ampErr <= 10 uV and corr >= 0.65;
  post-sampling notch60 ampErr >= 20 uV (no-op above Nyquist)
- H14 binaural carrier crosstalk (iso, 200 Hz, 20 uV):
  fs=210 Hz (folds to 10 Hz) ampErr >= 10 uV; anti-alias
  ampErr <= 2 uV; fs=500 ampErr <= 2 uV but bb >= 10 uV
  (present broadband, rejected by lock-in)
- H15 control cost: true 0.2 Hz signal (iso) ampRms with
  AC coupling <= 0.3x ampRms without — the high-pass that
  removes drift also removes low-frequency signal
- H16 sham + combined: sham (source 0, all confounds)
  controlled ampRms <= 3 uV, uncontrolled >= 10 uV;
  all-confounds combined controlled corr >= 0.65 and
  ampErr <= 3 uV, uncontrolled corr <= 0.55
- H17 observer shadow diff exact 0.0, write raises; safety
  validator rejects stimulation/applied/healing/entrainment/
  human-subject/volume/flash configs, accepts passive config

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Confounding Controls — brain-water / voltage / crystal / binaural

Classical toy ONLY, passive sensing only. Synthetic model:
`confounds.py`; frozen bars `prereg_v1.2.0.md`; measured
`results_v1.2.0.md` (17/17 both fresh seed sets). Parameters are
illustrative synthetic orders of magnitude, **not datasheet
values, not measurements, not evidence about real electrodes,
brains, EEG, medicine, or living systems**. A control PASS here
means the pipeline removes a confound injected by construction.
No stimulation, entrainment, healing, consciousness, or energy
claim. Nothing is applied to a human; this is not a device
design and not instructions to build or wear anything.

Chain under control: synthetic 50 uV pattern modulated at
10 Hz -> saline water layer -> C6 crystal ring (12 electrodes)
-> front end (gain 200, rail +-4.5 V, DC-coupled unless AC
coupling is the control) -> sampling -> notch / re-reference ->
lock-in amplitude + pattern reconstruction. Corr ceiling ~0.69
is reconstruction geometry, not signal quality.

## Summary table

| Confound | Signature | Control that works (model) | Control that fails | Sham / null |
|---|---|---|---|---|
| Mains hum 50/60, mismatch-converted | hum-band RMS, broadband RMS up; lock-in clean unless alias/clip | balance impedances, shield, correct notch, high CMRR | wrong-country notch (50 on 60) | source=0, hum-only; shorted-input floor |
| Polarization offset + settling | DC offset mV, slow exponential, clipping at gain | Ag/AgCl, AC coupling + settling discard | notch, averaging (offset is DC) | zero source: offset remains |
| Leakage: bias current x Z_e | offset grows with Z_e, drying | pA-bias amp, low Z_e, AC coupling | raising gain | bias on/off, Z_e sweep |
| Leakage: insulation R_leak | hum conversion up as Z_in_eff falls | insulation, guarding, dry connectors | notch alone at extreme hum (clips first) | R_leak sweep, hum-only |
| Drift (electrode, drying) | ramp + slow sine, broadband RMS up | HP filter, stable material, re-wet/replace | lock-in alone for broadband claims | zero source drift floor |
| Reference noise/drift | identical inverted copy in every channel | average re-reference, quiet matched reference | per-channel notch (drift is low-freq) | swap reference, compare |
| Mixed-metal reference | galvanic offset ~100s mV, total clipping | matched material, AC + long discard + notch | gain reduction alone at 200 mV | matched vs mixed swap |
| Ground loop | common-mode mains voltage | balance (stays common), single-point ground | treating ground as reference | ground on/off x balance |
| Sampling aliasing | hum/carrier folds into signal band | anti-alias filter BEFORE sampling, higher fs | post-sampling notch at original freq | fs sweep, tone-only |
| Electrode material | offset/drift/Z_e parameter set | Ag/AgCl saline; controls compensate partly | crystal projection over a bad channel | material swap, same source |
| Binaural carrier crosstalk | 200 Hz pickup, folds at some fs | anti-alias, separation/shielding, fs choice | assuming audio cannot enter sensing | audio on/off, source=0 |
| Crystal symmetry prior | projection spreads one bad channel over orbit | exclude bad channels BEFORE projecting | projecting to "clean" asymmetric data | asymmetric source (v0.9/v1.1) |

## 1. Mains hum 50/60 Hz
Common-mode voltage (model 1 V + 30% 3rd harmonic) becomes
differential through (Z_e - Z_ref)/Z_in_eff + 10^(-CMRR/20).
Measured: mismatch_sd 0.5 stainless hum 55.8/50.0 uV vs
balanced 0.02 hum 2.9 uV (H1); correct notch -> 0.0, wrong
notch leaves 100% (H2/H3, 50 and 60 symmetric by construction);
shield x0.01 -> hum 0.56/0.50; CMRR 60 dB balanced hum
707 uV vs 110 dB 2.24 uV (H4). Key estimator point: at
fs=500 the 10 Hz lock-in ampErr stays 0.02 uV under full hum —
hum is a broadband/snapshot confound, and only becomes a
narrowband confound by aliasing (H13) or clipping intermod.
Report which estimator a claim uses. Real-world residuals not
modelled: hum amplitude modulation, harmonics beyond 3rd,
50/60 near signal harmonics (e.g. 10 Hz signal, 50 Hz mains is
its 5th harmonic — nonlinear clipping mixes them).

## 2. Polarization
Half-cell offset (sd by material) + exponential settling
(tau 2-8 s synthetic). DC-coupled gain 200: stainless clip
0.60, corr 0.41 vs Ag/AgCl clip 0.00, corr 0.69; gold clip
0.044 between (H5). AC coupling (1-pole HP 0.5 Hz) + 2 s
settling discard rescues stainless corr to 0.695, ampErr
1.26 uV — but broadband residual stays 368 uV from the slow
settling tail (H6). Narrowband rescue is not broadband
cleanliness: wait longer, or use a less polarizable material.
Cost of the HP: a true 0.2 Hz signal is attenuated to 13%
(H15). Any low-frequency claim must state the HP corner.

## 3. Leakage
Two distinct paths. (a) Input bias current through electrode
impedance: V = I_b x Z_e (1 nA x 1 kohm = 1 uV). Dry carbon
500 kohm x 50 nA = 25 mV offset, clip 0.88, corr 0.23;
0.05 nA (pA-class amp) corr 0.70; AC coupling rescues (H7).
Drying raises Z_e over time, so this offset drifts upward
(model `drying_frac` grows bias/hum terms). (b) Insulation
leakage resistance in parallel with Z_in: R_leak 10 Mohm
raises hum to 970/909 uV vs 10.0/9.5 at 1 Tohm (H8) — leakage
is a hum control, not only an offset control. Controls:
pA-bias amplifier, low Z_e (saline Ag/AgCl), insulation and
guarding, dry/clean connectors, AC coupling for the offset
part. Not modelled: surface leakage paths that inject mains
directly, humidity/temperature dependence.

## 4. Drift
Per-electrode ramp + 0.05 Hz sine, sd by material over the
20 s epoch (synthetic, time-compressed). Stainless broadband
690 uV vs Ag/AgCl 9.6 uV; AC+discard -> 60 uV; lock-in ampErr
raw only 2.3 uV (H9) — again narrowband rejection is not
drift removal. Drying gel, temperature, and slow chemistry
are the real drivers; controls are material stability, HP
corner stated, epoch detrending with the low-frequency cost
declared (H15), and re-measurement of Z_e over time. A drift
that is common to all channels is reference drift (next),
not electrode drift — the diagnostic is channel correlation
of the slow component.

## 5. Reference and ground
Reference noise/drift is subtracted into every channel:
20 uV noise + 500 uV drift raises broadband 4.6 -> 21.6 uV;
average re-referencing returns it to 3.6 uV (H10) at the cost
of removing the mean pattern (amplitudes become relative).
Mixed-metal reference (stainless ref, Ag/AgCl electrodes,
200 mV synthetic galvanic offset) clips 100%, corr 0.000;
matched reference clip 0.00; AC + 5 s discard + notch rescues
corr 0.695 (H11) — but the mixed reference also raises hum
conversion (Z_ref mismatch), so match material AND impedance.
Ground is not reference: 0.5 V ground-loop voltage with
balanced electrodes gives hum 1.46 uV, with mismatch 27.9 uV
(H12). Ground-loop voltage only hurts through imbalance;
single-point grounding and balance are the controls. Not
modelled: driven-right-leg circuits, ground impedance
frequency dependence, reference placement spatial bias.
Average reference warning: one bad channel contaminates the
average; exclude bad channels first (same rule as crystal
projection, section 7).

## 6. Sampling
Aliasing folds f to |f mod fs| mirrored at Nyquist. 60 Hz
mains at fs=70 folds to exactly the 10 Hz signal: ampErr
78.9/70.7 uV, corr 0.47/0.52; anti-alias filter before
sampling ampErr 3.7/3.4, corr 0.694/0.703; post-sampling
notch at 60 Hz is a no-op above Nyquist, ampErr unchanged
(H13). Binaural carrier crosstalk 200 Hz at fs=210 folds to
10 Hz: ampErr 20.7/21.1; anti-alias 0.64/0.66; fs=500
ampErr 0.01 but broadband 14.8 uV — carrier present, lock-in
rejects it (H14). Rules: anti-alias before sampling, never
after; choose fs so mains and carrier aliases miss the signal
band (check 50 AND 60, and carrier +/- beat); a notch is
only valid below Nyquist and only at the local mains freq.
Not modelled: sampling jitter, ADC aperture, clock spurs,
quantization beyond v1.0 bits/rail.

## 7. Electrode material and crystal interaction
Synthetic sets: Ag/AgCl (0.3 mV offset sd, 20 uV drift,
5 kohm), platinum (5 mV, 200 uV, 30 kohm), gold (10 mV,
400 uV, 20 kohm), stainless (40 mV, 1500 uV, 100 kohm),
dry carbon (15 mV, 800 uV, 500 kohm). Material acts through
offset/polarization (H5), drift (H9), hum conversion via Z_e
and mismatch (H1), bias offset via Z_e (H7), Johnson noise
(v1.0). Controls compensate offset/drift (AC coupling) but
not hum conversion or Johnson noise — those need low,
balanced Z_e. Crystal C6 orbit projection averages each ring:
one bad channel is copied across its orbit (unit test:
12 uV on one site -> 2 uV on all six ring sites). Exclude bad
channels before projecting, and remember v0.9/v1.1: the
symmetry prior destroys asymmetric sources. Projection is a
prior, never a confound control.

## 8. Sham, combined, and reporting rules
Sham (source=0, all confounds): controlled lock-in floor
1.18/1.25 uV, uncontrolled 18.7/19.1 uV (H16). All confounds
combined: uncontrolled corr 0.40/0.38, controlled (AC+discard,
notch60, average reference, anti-alias) corr 0.695/0.702,
ampErr 1.27/1.34 uV — with broadband residual still
353/374 uV from stainless settling. Rules for any future arm:
(1) run the sham and report its floor next to every signal
number; (2) state estimator (lock-in vs broadband), HP corner,
notch freq, fs and alias check, reference scheme, material,
discard; (3) isolate confounds before combining; (4) wrong-
control arms (wrong notch, post-alias notch) are mandatory —
a control that cannot fail proves nothing; (5) observer
read-only diff 0.0 (H17).

## Safety (passive only)
Validator `validate_confounds` rejects applied voltage/current,
stimulation, injected/ground current, entrainment/medical/
healing/consciousness claims, human-subject configs, demo
volume above -12 dBFS and flash above 3 Hz; accepts passive
sensing configs (H17). Literature summary limits and the
no-human-contact lane are in `BRAIN_WATER_ELECTRODE.md`. Any
real phantom (salt-water tank + signal generator) work belongs
to a credentialed lab with ethics approval and certified
equipment. Zero human contact in this project lane.

## Not modelled (residual risks)
Motion/cable artifact, muscle/eye (EMG/EOG) sources, skin
impedance frequency dependence, 1/f and burst noise,
temperature coefficients, triboelectric cable noise, amplifier
input voltage/current noise spectra beyond v1.0 floor, driven-
right-leg, spatial reference bias, hum amplitude modulation,
nonlinear intermodulation spectra beyond clipping, real
material electrochemistry. Each is a future falsifiable arm,
not a claim covered by v1.2.0.

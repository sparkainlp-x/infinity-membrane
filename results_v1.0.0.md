<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.0.0 — Voltage, crystal brain-water electrode (toy)
Frozen prereg `prereg_v1.0.0.md`, fresh paired seeds
10110000+i / 10120000+i, n=96+96. **7/10 both seed sets,
FAILs kept.** Passive sensing voltage ONLY: no voltage/current
applied to a human, no stimulation, no brain/EEG/medical claim.

Canonical chain measured: electrode signal RMS ~51 uV
(source 50 uV RMS pattern through saline), analog noise floor
1.004 uV rms (amplifier 1.000 + Johnson 0.093 at 5 kohm,
root-sum-square), ADC input-referred LSB at gain 100:
12-bit 21.97 uV, 16-bit 1.373 uV, 24-bit 0.005 uV.

| arm | corr A | corr B |
|---|---|---|
| source 10 uV | .660 | .651 |
| canonical 50 uV | .689 | .681 |
| source 100 uV | .690 | .682 |
| source 1 mV | .690 | .682 |
| Ze 200k, Zin 1G | .689 | .681 |
| Ze 200k, Zin 1M | .688 | .680 |
| Ze 5k, Zin 1M | .689 | .681 |
| ADC 12-bit | .687 | .679 |
| ADC 16-bit | .689 | .681 |
| ADC 24-bit | .689 | .681 |
| gain 1000 + 100 mV offset | .000 (clip 1.00) | .000 (clip 1.00) |
| symmetric, no projection | .644 | .551 |
| symmetric + C6 projection | .666 | .576 |
| asymmetric, no projection | .689 | .681 |
| asymmetric + C6 projection | .308 | .283 |
| CMRR 60 dB, Vcm 1 V | .018 | .023 |
| CMRR 110 dB, Vcm 1 V | .689 | .681 |

- H1 PASS source scaling 50 vs 10 uV (+.029/+.030): the fixed
  1 uV analog floor bites at 10 uV.
- H2 PASS ceiling: 1 mV vs 100 uV corr identical; spatial
  reconstruction limits corr, not voltage, once SNR is high.
- H3 FAIL divider: Zin 1G vs 1M at Ze 200k (+.001/+.001, bar
  +.02). 17% attenuation still leaves ~43 uV signal against a
  ~1.2 uV floor; divider loss is a scale factor, corr barely
  notices at this amplitude.
- H4 FAIL electrode impedance: Ze 200k vs 5k at Zin 1M
  (-.001/-.001, bar -.02). Johnson noise rises 0.093 -> 0.585
  uV but amplifier noise (1 uV) dominates the floor here.
- H5 FAIL ADC bits: 24 vs 12-bit (+.002/+.002, bar +.02).
  12-bit quantization rms ~6.3 uV input-referred still sits
  well under the ~51 uV electrode signal; bits are not the
  bottleneck at 50 uV source / gain 100.
- H6 PASS ADC plateau 24 vs 16-bit (<.001): analog floor
  dominates past 16 bits, as predicted.
- H7 PASS offset clipping: gain 1000 x 100 mV offset = 100 V
  demanded, rail 4.5 V, clip fraction 1.00, corr 0. Finer LSB
  is worthless without AC coupling / offset handling.
- H8 PASS crystal projection in volts: helps symmetric source
  (+.022/+.025), destroys asymmetric (-.381/-.398). Same prior
  cost as v0.9, now in microvolts.
- H9 PASS common-mode: CMRR 60 dB at Vcm 1 V converts ~1 mV
  differential by mismatch, corr collapses to .018/.023;
  110 dB (~3 uV) leaves corr intact. CMRR/mismatch is the
  real voltage bottleneck in this chain.
- H10 PASS observer diff 0.0, write raises; safety validator
  rejects applied-voltage/stimulation configs, accepts
  passive-sensing only.

Reading: at EEG-like 50 uV scale with a 1 uV analog floor, the
chain is robust to divider loss, electrode impedance, and even
12-bit quantization — those FAILs are the measurement, bars not
moved. Voltage kills you three other ways: DC offset x gain
clipping, common-mode mismatch conversion, and a symmetry
prior applied to an asymmetric pattern. Next falsifiable:
repeat H3/H4/H5 at 5-10 uV source and lower gain, where the
same bars should bite; amplifier noise density sweep to find
where Johnson noise takes over the floor.

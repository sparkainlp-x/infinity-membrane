<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.2.0 — Confounding controls (toy, passive only)
Frozen prereg `prereg_v1.2.0.md` (pilot on excluded 900000s
disclosed), fresh paired seeds 12110000+i / 12120000+i,
n=96+96. **17/17 both seed sets.** Classical toy ONLY:
parameters are illustrative synthetic orders, not datasheet
values or measurements; PASS = pipeline removes a confound
injected by construction, not evidence about real electrodes,
brains, EEG, medicine, or living systems. Catalogue and
residual risks: `CONTROLS.md`. Raw: `results_v1.2.0.json`.

| arm | A | B |
|---|---|---|
| hum mismatch 0.5 / 0.02 (uV) | 55.8/2.9 | 50.0/2.9 |
| hum notch60 / notch50-wrong | 0.0/55.8 | 0.0/50.0 |
| hum50 notch50 / notch60-wrong | 0.0/55.8 | 0.0/50.0 |
| shield x0.01 hum; CMRR60/110 hum | 0.56; 707/2.24 | 0.50; 707/2.24 |
| clip Ag/AgCl / gold / stainless DC | .000/.044/.596 | .000/.042/.609 |
| corr stainless DC / AC+discard | .407/.695 | .416/.702 |
| bias50nA dry corr/clip; AC corr | .230/.878; .695 | .238/.875; .703 |
| hum R_leak 10Mohm / 1Tohm | 970/10.0 | 909/9.5 |
| drift bb stainless / Ag/AgCl / ss AC | 690/9.6/60 | 689/9.6/59 |
| ref bad bb / avg-ref bb / clean bb | 21.6/3.6/4.6 | 22.2/3.7/4.6 |
| mixed ref clip/corr; rescue corr | 1.00/.000; .695 | 1.00/.000; .703 |
| ground hum balanced / mismatch | 1.46/27.9 | 1.47/25.0 |
| alias fs70 ampErr / AA / notch60 | 78.9/3.7/78.9 | 70.7/3.4/70.7 |
| carrier fs210 ampErr / AA / fs500 | 20.7/0.64/0.01 | 21.1/0.66/0.01 |
| lowfreq 0.2Hz ampRms noHP / HP | 50.7/6.6 | 51.4/6.7 |
| sham ampRms controlled / uncontrolled | 1.18/18.7 | 1.25/19.1 |
| all-confound corr uncontrolled / controlled | .396/.695 | .375/.702 |

- H1-H4 PASS hum is mismatch/CMRR-converted common-mode;
  correct notch (50 or 60) removes it, wrong notch leaves
  100%; shielding and CMRR act at the source. Lock-in ampErr
  under full hum at fs=500 is 0.02 uV: hum hurts broadband,
  not narrowband, unless it aliases or clips.
- H5/H6 PASS polarization: stainless DC clip .60 corr .41,
  Ag/AgCl clip 0 corr .69, gold between; AC+discard rescues
  corr/ampErr but broadband residual 368 uV settling tail
  remains — narrowband rescue, not broadband cleanliness.
- H7/H8 PASS leakage both paths: bias x Z_e offset clips dry
  electrodes (AC rescues); insulation leakage raises hum
  conversion ~100x.
- H9 PASS drift broadband 690 vs 9.6 uV by material, HP
  cuts to 60, lock-in ampErr raw 2.3 uV (rejection, not
  removal). H15 PASS the HP cost: true 0.2 Hz signal -> 13%.
- H10-H12 PASS reference/ground: reference noise/drift is
  common inverted contamination, average re-reference fixes
  it; mixed-metal reference clips 100% (matched/AC rescue);
  ground-loop voltage hurts only through imbalance.
- H13/H14 PASS sampling: 60 Hz at fs=70 and 200 Hz carrier
  at fs=210 both fold onto the 10 Hz signal; anti-alias
  before sampling fixes both, post-sampling notch is a no-op.
- H16 PASS sham floor controlled 1.2 uV vs uncontrolled
  19 uV; all confounds combined controlled corr .695/.702
  ampErr 1.3 uV, broadband residual 353/374 uV settling.
- H17 PASS observer diff 0.0, write raises; validator
  rejects stimulation/applied/entrainment/healing/human/
  volume/flash, accepts passive.

Reading: every confound has a signature, a control that
works, and a plausible control that fails (wrong notch,
post-alias notch, projection over a bad channel, gain against
offset). The chain's real bottlenecks are now settling-tail
broadband residual, alias placement, and reference/material
matching — not signal amplitude. Next falsifiable: motion
artifact arm, 1/f noise, hum amplitude modulation, longer
settling-wait sweep, phantom-only design under credentialed
lab (zero human contact here).

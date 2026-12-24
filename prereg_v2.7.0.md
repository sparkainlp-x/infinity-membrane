<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.7.0 — why missing: sqrt slope + estimator-noise deadband

Frozen 2026-12-24 before implementing/running v2.7.0. Jean:
"Find solutions why missing make report." Target v2.6.0 H4/H9
(10/12) and the 20 FAILs v1.9–v2.6. Prior FAILs stay.
Fresh seeds A 20010000+i, B 20020000+i, i=0..63 (n=128).
Local only; not pushed; no Zenodo. Classical toy ONLY.

## Why missing (analytic, pre-run)
- H4: bar 0.02 exceeded ceiling. Law lost cannot go below
  no_correction lost 0.0996; v2.5 floor harm total was
  0.1111-0.0996=0.0115. Max possible improvement 0.0115 < bar.
  Solution: ceiling-bound every bar (rule 8).
- H9: linear slope too shallow at blend rho=0.476, gain 1.66,
  net 0.1646 vs overstrong 0.2083. Sqrt slope raises blend
  gain to ~2.42. BUT pure sqrt amplifies estimator noise at
  chance: per-seed rho fluctuates (96 calibration sites), and
  E[sqrt(rho+)] >> E[rho+], so misaligned gain/harm may rise.
  Solution candidate: deadband sqrt
  g = 3.5*sqrt(max(0, rho-0.10)/0.90), rho=2a-1.
  Blend gain ~2.26, aligned ~3.45, chance shut unless rho>0.10.

## Design
Same substrate v2.5/v2.6. Modes (11): sqrt_aligned,
sqrt_misaligned, sqrt_blend50, pure_sqrt_misaligned,
pure_sqrt_blend50, linear_blend50, linear_misaligned,
overstrong_blend50, overstrong_misaligned, sham_sqrt,
no_correction. Pure sqrt g=3.5*sqrt(max(0,rho)).

## Hypotheses (ceiling-bounded bars frozen)
- H1 sqrt_aligned kept >= no_correction + 0.05
- H2 sqrt_blend50 net >= linear_blend50 net + 0.01
- H3 sqrt_blend50 net >= overstrong_blend50 net - 0.04
- H4 sqrt_blend50 lost <= overstrong_blend50 lost - 0.01
- H5 sqrt_misaligned lost <= no_correction lost + 0.01 (do-no-harm)
- H6 sqrt_misaligned lost <= pure_sqrt_misaligned lost - 0.005
  (deadband beats pure sqrt on estimator noise)
- H7 sqrt_misaligned net >= overstrong_misaligned net + 0.02
- H8 sqrt_misaligned kept >= no_correction kept - 0.02
- H9 pure_sqrt_blend50 net >= linear_blend50 net + 0.01
- H10 sham_sqrt kept <= sqrt_aligned kept - 0.02
- H11 observer diff exactly 0.0
- H12 geometry 23/160/96 and outside untouched exact
FAILs stay; no bar moves.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.5.0 — 23 serpentine springs propulsion, alignment-estimated gain

Frozen 2026-12-24 before implementing v2.5.0 and before any
v2.5.0 scored arm ran. No pilot arm. Jean's direction:
"23 serpentine ressort propulsion". Target: the v2.4.0 FAIL
pattern (8/12) — need×confidence gating starved repair when
the drive was aligned (overstrong 0.8693, open 0.4792, gated
cascade 0.2456 kept). Those FAILs stay in record. Fresh
paired seeds A `19810000+i`, B `19820000+i`, i=0..63
(n=128), disjoint from prior splits. Local only; not pushed.

Classical toy ONLY. "Ressort / spring propulsion" is a metaphor
label for sequential segment-by-segment deposit along a
serpentine path — no mechanics, no quantum, no nature claim.
Kept/lost are dimensionless mean-squared-amplitude proxies.

## Frozen design

- 4 membranes, same target pattern h (mirror_patterns first),
  x0 = -0.85h + 0.10 noise per membrane, 10 pre-steps (_step
  form per membrane), as v2.4.
- Serpentine path: rows 3..12 inclusive, snake order
  (alternating direction per row), 160 path sites. The path is
  split into exactly 23 contiguous springs (segments, sizes
  differ by at most 1). Outside-path sites (96) are the
  calibration / untouched zone. Deposit/damage on path only.
- Damage (all modes, identical): sign-flip impulse on path,
  z += -E_k * h * path, E_k = [2.6, 2.2, 1.8, 1.4] per
  membrane. lost > 0 by design. No recovery phase; impact
  metrics primary and final.
- Drive: d = mean over membranes of hex_mean(x_k), computed
  once after damage (frozen drive, disclosed). Corrector
  uses no h.
- Alignment estimate (no h): a = (1 + corr_sign) / 2 where
  corr_sign = mean over calibration sites of
  sign(d) * sign(mean_k hex_mean(x_k) restricted there is
  d itself — so instead calibration compares d against the
  receiver's own undamaged field: mean_k x_k on calibration
  sites). a in [0,1]; a≈1 aligned, a≈0.5 unrelated.
- Alignment-estimated gain (the v2.4 fix):
  gain = 0.2 + 3.3 * a^3. Aligned help opens wide
  (toward overstrong 3.5), unrelated help is throttled
  (toward 0.61 at a=0.5).
- Propulsion: membranes repaired sequentially k=0..3; within
  each membrane the 23 springs fire in serpentine order,
  each depositing imp = gain * d on its segment sites only,
  2 propulsion passes per membrane.
- Controls, same damage/drive unless stated:
  - adaptive: alignment-estimated gain, no need/conf gate.
  - gated_fixed: v2.4-style need×confidence gate, gain 1.2
    decaying x0.85 per membrane, 2 passes.
  - open: gain 1.2, no gate.
  - overstrong: gain 3.5, no gate.
  - sham: adaptive gain, drive signs shuffled across path
    sites (seed+999983, magnitudes kept).
  - adaptive_misaligned: drive from 4 donor membranes built
    on an independent target h2 (mirror_patterns second,
    same pre-steps/damage form), alignment estimated the
    same way against receiver calibration field.
  - overstrong_misaligned: same donor drive, gain 3.5.
  - no_correction: damage only.
- Metrics: path kept/lost/cryst, damage = cryst_pre -
  cryst_post, outside kept (untouched check), damaged path
  lost, alignment estimate a per mode.
- Observer: read-only copies, ignored; diff exactly 0.0.

## Hypotheses (bars frozen)

- H1 adaptive path kept >= no_correction + 0.05.
- H2 adaptive path lost <= no_correction - 0.02.
- H3 adaptive damage <= no_correction - 0.05.
- H4 sham kept <= adaptive - 0.02 (sign sham loses).
- H5 adaptive kept >= gated_fixed + 0.05 (v2.4 starvation
  fixed: aligned help no longer throttled).
- H6 adaptive kept >= open + 0.05.
- H7 adaptive kept >= overstrong - 0.05 (adaptive nearly
  matches overstrong when help is aligned; bounded claim).
- H8 adaptive_misaligned kept >= overstrong_misaligned
  + 0.02 (throttle protects when help is unrelated).
- H9 alignment estimate: a_aligned - a_misaligned >= 0.20
  (estimator discriminates without h).
- H10 observer diff exactly 0.0.
- H11 geometry: exactly 23 springs, path sites = 160,
  outside sites = 96, segment sizes differ by at most 1.
- H12 adaptive outside kept == no_correction outside kept
  (path-only deposit, calibration zone untouched, exact).

FAILs stay. No bar moves after results; fix = new version,
fresh seeds. Disclosed: damage uses h as adversary; corrector
and alignment estimator use no h; calibration zone is
undamaged by construction, which is what makes alignment
estimable — mechanism under test, not a claim about nature.
Donor h2 is independent of h by construction. Prior FAILs
(v1.9–v2.4) untouched.

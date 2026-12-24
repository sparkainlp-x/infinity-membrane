<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.6.0 — gate law: protection on lost, gain floor removed

Frozen 2026-12-24 before implementing v2.6.0 and before any
v2.6.0 scored arm ran. No pilot arm. Jean's direction:
"11/12. Deep think analytic. Do all logic for maximum
scientific outcomes." Derivation: `GATE_LAW_ANALYSIS_v2.6.md`
(FAIL taxonomy v1.9–v2.5, 66/84, 18 FAILs kept). Target: the
v2.5.0 H8 FAIL — throttling unrelated help lost on kept
(0.1910 < 0.2369) because kept rewards the aligned half of a
random strong deposit, and the v2.5 gain floor g(0.5)=0.6125
itself did harm (misaligned lost 0.1135 > no_correction
0.1007). Those FAILs stay. Fresh paired seeds A `19910000+i`,
B `19920000+i`, i=0..63 (n=128), disjoint from prior splits.
Local only; not pushed; no Zenodo.

Classical toy ONLY. No mechanics, quantum, or nature claim.
Kept/lost/net are dimensionless mean-squared-amplitude
proxies; net = kept − lost.

## Frozen design

Identical substrate to v2.5.0 (same geometry, damage, drive,
calibration estimator, 23 serpentine springs, 2 passes,
4 membranes sequential, impact metrics, outside untouched),
so the *only* changes are the gain law and the scoring:

- Gate law gain: `g = 3.5 * max(0, 2a - 1)`, a = sign
  agreement of drive vs receiver undamaged calibration field
  (no h), exactly as v2.5.
- v2.5 control gain: `g = 0.2 + 3.3 * a^3` (replication arm on
  fresh seeds).
- Blend drive (new discriminating regime):
  `drive = 0.5 * drive_aligned + sqrt(0.75) * drive_donor`,
  donor = independent-target membranes as v2.5 misaligned.
  Alignment estimated on the blended drive the same way.
- Modes (10): law_aligned, v25_aligned, law_misaligned,
  v25_misaligned, overstrong_misaligned (g=3.5),
  law_blend50, v25_blend50, overstrong_blend50,
  sham_law (law gain, drive signs shuffled on path,
  seed+999983, magnitudes kept), no_correction.
- Metrics: path kept/lost/net/cryst/damage, outside kept,
  alignment a, applied gain per mode. Observer read-only,
  diff exactly 0.0.

## Hypotheses (bars frozen)

- H1 law_aligned kept >= v25_aligned kept - 0.02
  (aligned repair preserved under the law).
- H2 law_aligned kept >= no_correction kept + 0.05.
- H3 law_misaligned lost <= overstrong_misaligned lost - 0.05
  (protection on lost — primary endpoint, v2.5 H8 rescored
  on the observable where protection lives).
- H4 law_misaligned lost <= v25_misaligned lost - 0.02
  (removing the gain floor reduces harm).
- H5 law_misaligned kept >= no_correction kept - 0.02
  (do-no-harm bound, not superiority).
- H6 law_misaligned net >= overstrong_misaligned net + 0.02.
- H7 law_misaligned net >= v25_misaligned net + 0.01.
- H8 applied gain: law_aligned gain - law_misaligned gain
  >= 2.0 (law discriminates; per-seed a variance disclosed).
- H9 law_blend50 net >= overstrong_blend50 net - 0.02
  (intermediate alignment: law's slope, genuinely uncertain).
- H10 sham_law kept <= law_aligned kept - 0.02.
- H11 observer diff exactly 0.0.
- H12 geometry 23 springs / path 160 / outside 96, and
  law_aligned outside kept == no_correction outside kept
  exactly.

FAILs stay. No bar moves after results; fix = new version,
fresh seeds. Disclosed: damage uses h as adversary; corrector
and estimator use no h; calibration zone undamaged by
construction makes alignment estimable; donor independent by
construction; blend weights frozen above. Prior FAILs
(v1.9–v2.5) untouched.

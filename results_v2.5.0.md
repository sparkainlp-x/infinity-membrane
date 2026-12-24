<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.5.0 — 23 serpentine springs propulsion, alignment-estimated gain

Classical toy only. "Ressort / spring propulsion" = sequential
segment-by-segment deposit along a serpentine path (metaphor
label), no mechanics, no quantum, no nature claim. Prereg
frozen before run; seeds 19810000+i / 19820000+i, n=128.
Local only, not pushed. Prior FAILs (v1.9–v2.4) stay.

**Score 11/12, observer diff exactly 0.0.** Path 160 sites,
23 springs (22×7 + 1×6), outside/calibration 96 sites,
damaged path lost 0.1007. Alignment estimate: aligned
a=0.9883 (gain 3.3861), misaligned donor a=0.4906
(gain 0.5908) — estimator discriminates without h (H9).

| mode | kept | lost | damage | cryst |
|---|---|---|---|---|
| adaptive (alignment gain) | 0.4856 | 0.0474 | 0.5656 | 0.4344 |
| gated_fixed (v2.4-style) | 0.2039 | 0.0832 | 0.8557 | 0.1443 |
| open (gain 1.2) | 0.2997 | 0.0568 | 0.7789 | 0.2211 |
| overstrong (gain 3.5) | 0.4926 | 0.0476 | 0.5581 | 0.4419 |
| sham (signs shuffled) | 0.2979 | 0.2213 | 0.7435 | 0.2565 |
| adaptive_misaligned | 0.1910 | 0.1135 | 0.8635 | 0.1365 |
| overstrong_misaligned | 0.2369 | 0.2279 | 0.8090 | 0.1910 |
| no_correction | 0.1936 | 0.1007 | 0.8570 | 0.1430 |

## FAIL kept (1)

- H8 adaptive_misaligned kept 0.1910 < overstrong_misaligned
  0.2369 (bar +0.02). Throttling unrelated help does not win
  on kept: a strong random deposit is half-aligned by chance
  and kept rewards the aligned half. Protection is real but
  lives in lost: adaptive_misaligned lost 0.1135 vs
  overstrong_misaligned 0.2279, and adaptive_misaligned kept
  ≈ no_correction 0.1936 (nearly no harm done). Next
  candidate: protection hypothesis scored on lost, or gain
  floor lower / exponent sharper — new version, fresh seeds,
  no bar move here.

## What holds

v2.4 starvation fixed (H5/H6/H7): adaptive 0.4856 crushes
gated_fixed 0.2039 and open 0.2997, nearly matches
overstrong 0.4926 when help is aligned — because the
estimator opened the gain to 3.3861 on its own. Sign sham
loses (H4). Outside/calibration zone untouched exactly
(H12). Observer 0.0.

Disclosed: calibration zone undamaged by construction is
what makes alignment estimable; corrector/estimator use no
h, damage uses h as adversary; donor target independent by
construction.

Plain words: 23 ressorts serpentine, la porte mesure
l'alignement avant d'ouvrir — aide alignée, porte grande
ouverte; aide étrangère, porte presque fermée. Bubble +
gate + keep good stuff, dosed by alignment. 🫧🐍

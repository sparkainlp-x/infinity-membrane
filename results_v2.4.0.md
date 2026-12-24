<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.4.0 — Multiple membrane cascades, hexagon sharp, superposition drive

Classical toy only. "Superposition" = linear sum of classical
fields (metaphor label), no quantum mechanics, no nature claim.
Prereg frozen before run; seeds 19710000+i / 19720000+i, n=128.
Local only, not pushed. Prior 13 FAILs (v1.9–v2.3, 47/60) stay.

**Score 8/12, tests 197/197, observer diff exactly 0.0.**
Ring 72 sites, interior 60, damaged ring lost 0.0998.

| mode | kept | lost | damage | cryst |
|---|---|---|---|---|
| cascade (need+confidence gated) | 0.2456 | 0.0430 | 0.8506 | 0.1494 |
| sham (signs shuffled) | 0.1907 | 0.0967 | 0.8736 | 0.1264 |
| single (no superposition) | 0.2509 | 0.0646 | 0.8535 | 0.1465 |
| square (cross_mean) | 0.2375 | 0.0503 | 0.8514 | 0.1486 |
| overstrong (gain 3.5, no gate) | **0.8693** | 0.0156 | 0.1289 | 0.8711 |
| open (gain 1.2, no gate) | 0.4792 | 0.0228 | 0.5992 | 0.4008 |
| no_correction | 0.1927 | 0.0998 | 0.8570 | 0.1430 |

## FAILs kept (4)

- H3 damage: cascade improves damage by only 0.0064 (bar 0.05)
  — kept/lost move, cryst threshold barely crossed.
- H5 single beats cascade by 0.0053 — superposition averaging
  across same-target copies adds nothing over own field here.
- H6/H7 overstrong and open crush the gated cascade. Lesson,
  the mirror of v2.1/v2.2: gating protects when help is
  misaligned, but when the drive is aligned (same-target
  copies), need×confidence×drive under-delivers and the gate
  starves repair. Gate strength must match drive alignment —
  an alignment-estimated gain is the next falsifiable candidate
  (new version, fresh seeds), not a bar move here.

## What holds

Sign sham loses (H4, fixing v1.9 sham); sign-flip damage
lost 0.0998 (H9, fixing v2.2); impact metrics, no recovery
saturation (v1.9 lesson); hex not worse than square (H8,
bounded claim); interior untouched exactly (H12); observer 0.0.

Plain words: four membranes in cascade on a sharp hexagon,
help summed together — but the good door was too careful.
When help is truly aligned, open the door wider. Bubble +
gate + keep good stuff, dosed by alignment. 🫧⬡

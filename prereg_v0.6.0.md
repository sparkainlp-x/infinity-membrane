<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.6.0 — Membrane Collision (CERN metaphor only)

Frozen 2026-12-22 before any v0.6.0 arm ran. Classical toy ONLY.
"CERN", "collision", "energy", "scattering" are metaphor labels for
array coupling, an impulse amplitude, and pattern-overlap change.
No claim about particles, nature, spacetime, gravity, quantum
mechanics, brains, consciousness, or living systems.

## Design
Two bubble membranes (M=2, 16x16 each), targets hA and flipud(hA).
10 pre-collision crystallization steps, 1 collision impulse,
15 recovery steps. Impact parameter b = horizontal roll offset of
bubble B (0 head-on, 4 off-axis, 8 grazing). Overlap mask = disc
radius 6 shifted by b. Energy proxy E = impulse amplitude
(0.5 low, 1.5 canonical, 3.0 high); deposited = mean(impulse^2)
over overlap. Portal mode at collision: gated (only aligned help
passes, max(partner_aligned,0)), open (all partner field passes),
none (no exchange). Symmetry projection arm projects state onto
mirror-symmetric component each step. Observer arm: read-only hook
copies state each step, return ignored, no RNG consumed.

Fresh paired seeds: primary 6410000+i, robustness 6420000+i,
n=96+96, disjoint from all prior versions. Same seed across arms.

## Frozen hypotheses (both seed sets must pass)
- H1 gated - open cryst >= +0.020 (canonical b=0, E=1.5)
- H2 gated - none cryst >= -0.005 (gated collision not harmful)
- H3 off-axis b=4 cryst - head-on b=0 cryst >= +0.005 (gated)
- H4 deposited energy proxy strictly increasing E=0.5<1.5<3.0
- H5 high E=3.0 cryst - low E=0.5 cryst <= -0.010 (open mode)
- H6 symmetry projection reduces symmetry error >= 30% vs none
- H7 scattering proxy (1 - pattern overlap A/B post) at b=4
  exceeds b=0 by >= +0.020 (gated)
- H8 recovery: cryst final - cryst immediately post-collision
  >= +0.020 (gated canonical)
- H9 observer diff = 0.0 exact

FAILs kept forever. Bars never moved after running.

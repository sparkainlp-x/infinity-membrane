<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.6.1 — Collision, corrected pre-phase

Frozen 2026-12-22 after v0.6.0 measured 6/9 (FAILs kept forever
in results_v0.6.0). Diagnosis disclosed: v0.6.0 pre-collision
field was too weak, bubbles sat at cryst 0.125, so the collision
impulse itself was the main crystallization driver (energy helped,
head-on helped, gated=open after recovery). That is a design flaw,
not a finding about collisions between crystallized membranes.

Correction, one change only: strong future-anchor field
(0.8*x + 1.2*h) in pre/post steps so bubbles crystallize before
colliding. Collision impulse, mask, modes, metrics unchanged.
Bars H1-H9 identical to prereg_v0.6.0.md, unchanged.
Fresh paired seeds primary 6510000+i, robustness 6520000+i, n=96+96.
Classical toy ONLY, CERN metaphor only, no nature claim.

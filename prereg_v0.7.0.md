<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.7.0 — Collision deep sweep + observer calibrator
Frozen 2026-12-22 before v0.7 runs. Classical toy ONLY, CERN metaphor only.
Fresh paired seeds 7710000+i / 7720000+i, n=96+96. FAILs kept.
Arms via collision_v070.collide2 strong pre-phase.
- H1 energy threshold: open damage(E=3)-damage(E=0.25) >=0.10, monotone mean damage over E .25,.5,1,1.5,3,6 (allow 1 inversion <=.005)
- H2 impact: open damage b=12 < damage b=0 -0.03 (near-miss protects; b=4 known FAIL v0.6.2)
- H3 gated dose: gated cryst_post dose1 >= open+0.05; dose0.25 between open-0.005 and gated1+0.005
- H4 gate threshold tau0.5 cryst_post >= tau0 -0.005 (stricter gate no harm)
- H5 recovery half-life open E3 median <=5 steps to recover half damage
- H6 repeated x5 open final cryst <= single -0.02 OR cryst_post5 <= cryst_post1-0.02 (fatigue)
- H7 asymmetry independent partner: gated asym cryst_post <= gated sym -0.02 (alignment matters)
- H8 noise sigma0.15 open cryst_post <= sigma0.03 -0.02
- H9 scaling radius3 damage < radius6 damage -0.02; radius9 > radius6 (allow -.005)
- H10 observer shadow diff exact 0.0 all metrics; write attempt raises
- H11 calibrator: protocol validator accepts v0.7 record, rejects acceptance claim / moved bar
- H12 scattering proxy open > gated +0.02

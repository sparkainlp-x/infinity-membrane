<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.6.2 — Collision, immediate endpoint

Frozen 2026-12-22. v0.6.0 (6/9) and v0.6.1 (4/9) FAILs kept.
Disclosed pilot lesson from v0.6.1: final cryst saturates at 1.0
in every arm after 15 recovery steps; the collision effect lives
in cryst_post (immediately after impulse: gated 1.000, open
0.849, open E=3.0 0.813). v0.6.2 therefore freezes cryst_post as
primary endpoint. Dynamics identical to v0.6.1 (strong=True).
Fresh paired seeds primary 6610000+i, robustness 6620000+i, n=96+96.
Classical toy ONLY, CERN metaphor only, no nature claim.

## Frozen hypotheses (both seed sets)
- H1 gated - open cryst_post >= +0.050 (b=0, E=1.5)
- H2 gated - none cryst_post >= -0.005
- H3 open b=4 cryst_post - open b=0 cryst_post >= +0.020
- H4 deposited proxy strictly increasing E=0.5<1.5<3.0
- H5 open E=3.0 cryst_post - open E=0.5 cryst_post <= -0.050
- H6 symmetry projection sym error reduction >= 30%
- H7 open overlap damage (1-cryst_post_overlap) minus outside
  damage (1-cryst_post_outside) >= +0.050
- H8 open recovery final - cryst_post >= +0.050
- H9 observer diff = 0.0 exact

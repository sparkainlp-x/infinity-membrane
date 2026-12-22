# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Infinity Membrane v0.1.0 — frozen preregistration

Classical toy ONLY. No claim about nature, real universes,
wormholes, spacetime, gravity, quantum mechanics, brains,
consciousness, or living systems. "Bubble universe" = a group of
arrays. "Wormhole portal" = a coupling mask between groups.
"Self-knowing" = a carrier statistic. "Future" = the target
pattern h. "Infinity" = a recursion rule with an honest cap.

## Concept (Jean, 2026-12-22)

Duplicate SETIE-like membranes, interconnect them into bubble
universes, crystallize, rotate past/present/future weights on a
time ellipse, interconnect bubbles through wormhole portals,
calibrate symmetry, let a self-knowing determinative factor feed
back into gain, and let crystallized bubbles self-recreate child
bubbles recursively. Explore the maximum of the concept, honestly.

## Canonical configuration (frozen)

N=16, membranes/bubble M=4, initial bubbles=4, cap Bmax=12,
steps=40, f=0.11 carriers, G=3, k_pin=3, c_res=0.05,
sigma=0.03, rho=0.5, depth=0.85, hex geometry, inertia 2,
portals=0.10 gated, portal_gain=1.5 (+0.5 reward share),
ellipse total=0.9, ecc=0.8, period=20, calib=0.6, alpha=1.0,
recreate on, spawn_theta=0.60, cooldown=6.
Crystallized = mean(|x-h| < 0.20) over active bubbles.

Pilot seeds 990000-990031 were used to design mechanisms and bars
and are EXCLUDED from scoring.

## Seeds (fresh, frozen)

Primary 1410000-1410095 (n=96), robustness 1420000-1420095 (n=96).
Every hypothesis must pass on BOTH splits. FAILs stay in the record.

## Hypotheses (frozen bars)

- H1 Wormholes help: gated portals - no portals >= +0.020 cryst.
- H2 Gating matters: gated - open portals >= +0.020 cryst.
- H3 Time ellipse allocation helps: rotating ellipse - present-only
  (same total weight) >= +0.030 cryst.
- H4 Rotation itself helps: rotating - fixed equal-thirds ellipse
  >= +0.010 cryst. (Pilot suggested this may FAIL; bar stays.)
- H5 Symmetry calibration: symmetry error falls >= 30% vs calib=0,
  and cryst does not drop more than 0.010.
- H6 Self-knowing determinative factor, scarce-carrier regime
  (f=0.05): alpha=1 - alpha=0 >= +0.008 cryst.
- H7 Self-recreation reaches the cap: bubbles_final == 12 in
  >= 95% of runs and mean max_generation >= 1.5; the
  no-recreation control spawns exactly 0.
- H8 Duplication scaling: membranes=8 - membranes=2 >= +0.010
  cryst. (Pilot suggested this may FAIL; bar stays.)
- H9 One bubble recreates an infinity: bubbles=1 mean
  max_generation >= 2.5 (cap 12 still reached).
- H10 Observer: read-only shadow hook changes nothing,
  max |x_observer - x_plain| == 0.0 exactly (seed 1410000).

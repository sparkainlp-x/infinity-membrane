<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.2.0 — frozen preregistration

Written BEFORE any v0.2.0 arm was run. Classical toy ONLY. No claim
about nature, real universes, wormholes, spacetime, gravity, quantum
mechanics, brains, consciousness, or living systems. "Bubble
universe" = a group of arrays. "Wormhole portal" = a coupling mask
between groups. "Self-knowing" = a carrier statistic. "Future" = the
target pattern h. "Infinity" = a recursion rule with an honest cap.

## Why v0.2.0 (Jean, 2026-12-22: "voir toutes les possibilités,
maximum du concept, spectaculaire")

v0.1.0 scored 8/10. Its two FAILs stay in the record forever:
H4 rotation (rotating − fixed = −0.0030/−0.0037, bar +0.010) and
H8 duplication (membranes 8 − 2 = −0.0207/−0.0217, bar +0.010).
Exploratory pilot sweeps (unscored, seeds 990000–990031) suggested:
portal density 0.30 → cryst 0.846; calib 3.0 → symmetry error
0.048, cryst 0.798; cap 24 → mean max generation 2.59; membranes=2
(0.802) beat membranes=4 (0.781) and 8 (0.781); fixed ellipse beat
rotating by +0.003. Pilot results are hypotheses, not findings.
v0.2.0 confirms or refutes each lesson on FRESH disjoint seeds,
combined into one candidate canonical configuration, each mechanism
also tested against its matched ablation at v0.2.0 settings.
Interactions may saturate or reverse pilot gains; that is a real
risk, especially gating at high portal density (H3) and the
fixed-vs-rotating sign near ceiling (H4). Bars below are frozen;
a FAIL is kept, never re-barred.

## Canonical configurations (frozen)

v0.2.0 candidate: membranes/bubble M=2, initial bubbles=4,
cap Bmax=24, steps=40, f=0.11 carriers, G=3, k_pin=3, c_res=0.05,
sigma=0.03, rho=0.5, depth=0.85, hex geometry, inertia 2,
portals=0.30 gated, portal_gain=1.5 (+0.5 reward share),
ellipse=fixed equal-thirds (total 0.9, ecc 0), calib=3.0,
alpha=1.0, recreate on, spawn_theta=0.60, cooldown=6.

Calib choice: 3.0, not an interpolated 1.5, because 3.0 is the
exact value the pilot measured (sym 0.048, cryst 0.798); v0.2.0
tests that measured claim rather than assuming a dose curve.

v0.1.0 canonical (comparison arm, unchanged defaults): M=4,
Bmax=12, portals=0.10 gated, ellipse=rotating (ecc 0.8,
period 20), calib=0.6, everything else identical.

Crystallized = mean(|x−h| < 0.20) over active bubbles at final
step. Symmetry error = mean(|x − fliplr(x)|/2) over active bubbles.

## Seeds (fresh, frozen, disjoint)

Primary 2410000–2410095 (n=96), robustness 2420000–2420095 (n=96).
Disjoint from v0.1.0 scoring seeds (1410000–1410095,
1420000–1420095) and from pilot seeds (990000–990031). Paired:
every arm runs the same seed list within a split. Every hypothesis
must pass on BOTH splits. FAILs stay in the record.

## Arms (each ablation differs from v0.2.0 candidate in one field)

- `v02` — v0.2.0 candidate canonical.
- `v01` — v0.1.0 canonical.
- `portals010` — v02 with portals=0.10.
- `portal_open030` — v02 with portal_mode=open (density 0.30).
- `ellipse_rotating` — v02 with ellipse=rotating.
- `membranes4` — v02 with membranes=4.
- `calib06` — v02 with calib=0.6.
- `cap12` — v02 with bmax=12.

## Hypotheses (frozen bars)

- H1 Combined candidate wins: v02 − v01 >= +0.030 cryst.
  (Pilot parts summed to far more; +0.030 allows heavy saturation
  while still requiring a material combined gain.)
- H2 Portal density: portals 0.30 gated − portals 0.10 gated
  (v02 settings) >= +0.020 cryst.
- H3 Gating at high density: gated 0.30 − open 0.30 >= +0.020
  cryst. (Real risk: near ceiling the open arm may catch up.)
- H4 Fixed ellipse confirmed: fixed − rotating >= −0.005 cryst
  (non-inferiority margin; the v0.1.0 lesson is that rotation adds
  nothing material — sign and size reported either way).
- H5 Fewer membranes: membranes=2 − membranes=4 (v02 settings)
  >= +0.005 cryst.
- H6 Strong calibration: calib 3.0 reduces symmetry error by
  >= 35% vs calib 0.6 (v02 settings), AND cryst cost is bounded:
  calib3.0 − calib0.6 >= −0.005 cryst (gain or cost reported).
- H7 Bigger infinity: cap 24 − cap 12 mean max_generation
  >= +0.50 (bubbles_final and cryst difference also reported).
- H8 Observer: read-only shadow hook at v02 settings changes
  nothing, max |x_observer − x_plain| == 0.0 exactly
  (seed 2410000, hook called every step, views read-only).

## Decision rule for the game defaults (frozen)

If H1 passes on both splits, `infinity-game.html` defaults move to
the v0.2.0 candidate (M=2, cap 24, fixed ellipse, portal density
0.30, calib 3.0), sliders still able to break each mechanism.
If H1 fails, game defaults stay at v0.1.0 and the results say so.

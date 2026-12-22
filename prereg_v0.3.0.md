<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.3.0 — frozen preregistration (audit adjudication)

Written BEFORE any v0.3.0 arm was run. Classical toy ONLY. No claim
about nature, real universes, wormholes, spacetime, gravity, quantum
mechanics, brains, consciousness, or living systems. "Bubble
universe" = a group of arrays. "Wormhole portal" = a coupling mask
between groups. "Self-knowing" = a carrier statistic. "Future" = the
target pattern h. "Infinity" = a recursion rule with an honest cap.

## Source audit and adjudication (Jean upload, 2026-12-22)

Uploaded `infinity_membrane_8_v0_3_0_audit_*.html` proposes gates
G1–G8. Read in full and adjudicated line by line against the Python
model that produced v0.1.0 (8/10, FAILs kept) and v0.2.0 (8/8):

**Adopted (valid audit ideas, implemented matched in Python):**
terminal crystallized C(T); terminal self-knowing D(T); generational
inheritance delta at spawn (child cryst − parent cryst); portal-none
ablation at canonical density; low-calibration arm (kappa=0.5);
50% cull of the best bubbles + 15-step recovery; cap-48 scaling;
phase-scrambled ellipse null control; observer exact-zero.

**Rejected as written (with reasons, not silently dropped):**
1. The HTML engine is a *different model*: binary 8×8 L/R lattices,
   no SETIE equation, no carriers/pins/broadcast, no target h,
   crystallized redefined as rescaled smoothness+mirror score, D
   redefined with +0.15·alpha baked into the metric (circular),
   alpha=0.45 (Python canonical 1.0), 2 initial bubbles (Python 4),
   unconditional spawn probability 0.45/step (Python: spawn only at
   cryst ≥ 0.60 with cooldown), patch-copy portals. Its numbers
   cannot confirm or refute the Python results; v0.3.0 therefore
   ports the *controls*, not the engine.
2. Its scrambled null is confounded: scrambled also multiplies
   thermal noise ×1.35 vs ×0.35 and cuts calibration to ×0.25, so
   G8 separation is built in. v0.3.0 scrambled = the rotating
   ellipse weights randomly permuted among past/present/future each
   step — same weight multiset, same total, same noise, same
   calibration; only the identity assignment is destroyed. Compared
   against rotating (fixed thirds are permutation-invariant, so a
   fixed-vs-scrambled test would be vacuous).
3. Its calibration arm is confounded: kappa also shrinks noise as
   exp(−0.45·kappa). Python calib is a pure field; noise is held
   constant across arms.
4. Thresholds G4 ≥ 0.25, G5 ≥ 0.15, G8 ≥ 0.20 are ungrounded
   against measured Python effects (gated−none +0.039 at density
   0.10 in v0.1.0; calib 3.0−0.6 cryst +0.029 in v0.2.0). Bars below
   are set from those measured effects at material-but-reachable
   levels, frozen here before any v0.3.0 arm runs. The measured
   values will also be reported against the audit's original
   thresholds, so nothing is hidden by the re-barring.
5. 30 seeds, one split. v0.3.0 uses n=96+96 paired fresh seeds,
   every hypothesis must pass on BOTH splits.

**Kept at audit strength:** G1 C(T) ≥ 0.85, G2 D(T) ≥ 0.80
(note: D was 0.999 in v0.2.0 — carriers are pinned, so this gate is
weak/saturated and is reported as such), G3 inheritance delta > 0
(real risk: a mutated duplicate is expected to be born slightly
below its parent; if so, FAIL is kept and the finding is
near-lossless-but-not-improving inheritance), G6 cull recovery
C ≥ 0.80 within 15 steps, G7 |C24 − C48| ≤ 0.06.

## Canonical configuration (frozen, unchanged dynamics)

v0.3.0 canonical = v0.2.0 canonical: membranes=2, initial bubbles=4,
cap=24, steps=40, f=0.11, G=3, k_pin=3, c_res=0.05, sigma=0.03,
rho=0.5, depth=0.85, hex, inertia 2, portals=0.30 gated,
portal_gain=1.5 (+0.5 reward share), ellipse=fixed thirds
(total 0.9), calib=3.0, alpha=1.0, recreate on, spawn_theta=0.60,
cooldown=6. New code paths (scrambled ellipse, cull, inheritance
recording, D_final, portal flux) default OFF / read-only and must
not change canonical trajectories (tested bit-identical vs a stored
v0.2.0-seed trajectory hash in the test suite design: determinism +
observer tests; canonical arm re-measured on fresh seeds here).

Cull arm definition (frozen): steps=55; at start of step t=40,
deactivate the top 50% of active bubbles by crystallized (the best
half is removed, as in the audit); recovery crystallized is read at
end of step 54, i.e. after exactly 15 post-cull steps. A no-cull
55-step arm is reported for context (unscored).

Scrambled definition (frozen): ellipse="scrambled" uses rotating
weights (ecc 0.8, period 20, total 0.9) permuted uniformly at random
among (past, present, future) each step, from a dedicated RNG stream
that touches no other stream.

Inheritance delta (frozen): at each spawn, child crystallized
(computed immediately after mutation, before any step) minus parent
crystallized at that moment; averaged over spawns, then over seeds.

## Seeds (fresh, frozen, disjoint)

Primary 3410000–3410095 (n=96), robustness 3420000–3420095 (n=96).
Disjoint from v0.1.0 (1410000s/1420000s), v0.2.0 (2410000s/2420000s)
and pilot (990000s). Paired within split. FAILs stay in the record.

## Arms (one field differs from canonical unless stated)

- `canon` — v0.3.0 (= v0.2.0) canonical.
- `portal_none` — portal_mode=none.
- `calib05` — calib=0.5.
- `cap48` — bmax=48.
- `ellipse_rotating` — ellipse=rotating.
- `ellipse_scrambled` — ellipse=scrambled (matched null).
- `cull` — steps=55, cull_at=40, cull_frac=0.5.
- `long55` — steps=55, no cull (context, unscored).
- `alpha0` — alpha=0 (context, unscored: self-knowing ablation at
  canonical settings; v0.1.0 H6 measured alpha at scarce carriers).

## Hypotheses (frozen bars, both splits)

- H1 Terminal: canon crystallized >= 0.85. [audit G1 kept]
- H2 Self-knowing: canon D_final >= 0.80. [audit G2 kept; saturated]
- H3 Inheritance: mean spawn delta > 0. [audit G3 kept; real risk]
- H4 Portal causality: canon − portal_none >= +0.030 cryst.
  [audit G4 bar 0.25 rejected as ungrounded; value also reported
  against 0.25]
- H5 Calibration: canon − calib05 >= +0.010 cryst AND symmetry
  error reduction vs calib05 >= 35%. [audit G5 bar 0.15 rejected;
  value also reported against 0.15]
- H6 Cull recovery: cull crystallized after 15 post-cull steps
  >= 0.80. [audit G6 kept]
- H7 Scaling: |canon − cap48| <= 0.06 cryst. [audit G7 kept]
- H8 Null separation: ellipse_rotating − ellipse_scrambled
  >= +0.003 cryst. [audit G8 confounded + bar 0.20 rejected;
  matched null; value also reported against 0.20]
- H9 Observer: read-only shadow hook at canonical settings, max
  |x_observer − x_plain| == 0.0 exactly, hook every step, views
  read-only (seed 3410000).

## Decision rule for game defaults (frozen)

Canonical dynamics are unchanged in v0.3.0, so game defaults stay at
the v0.2.0 canonical regardless of score. The game gains the
scrambled-ellipse option and a cull button as audit controls, with
the v0.3.0 measured score stated in the subtitle after results.

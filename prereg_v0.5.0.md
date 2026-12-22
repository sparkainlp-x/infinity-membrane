<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.5.0 — frozen preregistration (legitimate repair + scaling/fluidity)

Written BEFORE any v0.5.0 scored arm ran. Classical toy ONLY. No
claim about nature, real universes, wormholes, spacetime, gravity,
quantum mechanics, entanglement, brains, consciousness, or living
systems. "Bubble universe" = a group of arrays. "Wormhole portal"
= a coupling mask. "Infinity" = a recursion rule with an honest
cap; scaling below measures how the cap, generation depth, and
compute cost grow — it does not claim literal infinity.

Jean asked (voice, 2026-12-22) how the v0.4.0 PT/MI FAILs can
legitimately become successes, then clarified: maximize membranes
creating other bubble universes, fluid, working indefinitely in
calculation, as far as the theory can scientifically take us, and
get support quickly; avatars software prototype from the theory;
universal avatar frame (input idea/context → autonomous empathetic
performing avatar). This prereg covers the science; the avatar
prototype and support summary are deliverables, not scored claims.

## Pilot disclosure (implementation sanity, excluded from scoring)

Pilot seeds 990000–990015 (disjoint from all scored splits) were
used to sanity-check new mechanism code before freezing. Pilot
findings, stated so the mechanism choice is auditable, not hidden
tuning: (a) full-cycle residual gated 0.188 with projection+lock
alone — still above the v0.4.0 bar 0.10; inertia cooling after
the lock brought pilot gated to 0.055; (b) under-relaxation
(relax<1) hurt crystallization/MI and was rejected; (c) soft
calib=6 without projection let symmetry error grow by step 80
(0.26) — projection is the mechanism that holds symmetry, at a
crystallization cost (pilot gated 0.865 vs 0.909 unprojected);
(d) transient conditional MI gated−uncoupled pilot +0.026 nats,
transfer entropy +0.006 nats. Bars below are the v0.4.0 bars
unchanged (residual ≤ 0.10; MI contrast ≥ +0.010 nats and
> 3 paired SE; cryst ≥ 0.85; portal causality ≥ +0.030). No bar
was moved to fit the pilot. v0.4.0 FAILs H2/H3 and v0.3.0 FAILs
stay in the record; v0.5.0 has its own hypotheses.

## Why v0.4.0 H2/H3 could not succeed (mechanical diagnosis)

1. **Half-period PT tests a symmetry the drive does not have.**
   Ellipse weights w_k(t) ∝ 1+ecc·cos(φ−φ_k). At t+T/2,
   w_k ∝ 1−ecc·cos(φ−φ_k), which is not a permutation of w(t)
   (past/present/future anchors are 120° apart, not 180°), so
   forcing at t+T/2 is not the mirror of forcing at t. The drive
   IS exactly invariant under a full period. Legitimate repair:
   score **full-cycle return** ‖x_{t+T}−x_t‖/‖x_t‖ in a
   stationary window, same 0.10 bar. Half-period PT is reported
   unscored.
2. **Final residual MI is dominated by common cause + saturation.**
   Shared target template and shared noise (rho=0.5) correlate
   uncoupled residuals; crystallization suppresses gated residual
   variance. Portal coupling is directed and transient.
   Legitimate repair: score **transient conditional MI**
   (t=8/12/16, conditioned on target-sign strata, removing the
   template common cause), same +0.010 nats bar. Transfer
   entropy (lag-1, conditioned on own past) and final residual
   MI reported unscored.

## Mechanisms (new, default off; canonical dynamics unchanged)

- `ellipse="locked"`: rotating one cycle (20 steps), then
  phase-locked stationary equal-thirds allocation.
- `symmetry_project=True`: after each update, x projected onto
  its mirror-symmetric component (hard calibration limit; random
  pin/portal masks cannot break state mirror symmetry).
- `anneal_at=20`: inertia cools exponentially (×0.85/step) after
  the lock — momentum that helps transient crystallization is
  what prevents stationary return; cooling it is the mechanism.
- `inertia`/`relax` parameters exist; relax stays 1.0 (pilot
  rejected under-relaxation).

## Protocol (frozen)

Canonical dynamics (membranes=2, bubbles=4, f=0.11, G=3, k_pin=3,
c_res=0.05, sigma=0.03, rho=0.5, depth=0.85, hex, portals=0.30,
portal_gain=1.5, calib=3.0, alpha=1.0) + steps=80,
recreate=False, ellipse="locked", symmetry_project=True,
anneal_at=20. Three arms same seeds, only portal_mode differs:
uncoupled (none) / open / gated. Ablation arm: gated with
mechanisms off (rotating, no projection, no anneal), same seeds,
steps=80 — isolates mechanism effect.

Seeds fresh, disjoint from v0.1–v0.4 and pilot: primary
5410000–5410095, robustness 5420000–5420095 (n=96+96), paired.
Every hypothesis must pass on BOTH splits (scaling H8–H10 use
their own seeds below, both splits where applicable).

## Hypotheses (frozen bars)

- H1 Gated crystallized >= 0.85. [v0.4.0 bar kept]
- H2 Full-cycle residual gated <= 0.10 AND gated < open.
  [v0.4.0 residual bar kept; observable corrected, see above]
- H3 Transient conditional MI gated − uncoupled >= +0.010 nats
  AND > 3 paired SE. [v0.4.0 MI bar kept]
- H4 Visibility gated >= 0.707 AND gated > open + 0.10.
- H5 Proper CHSH S <= 2 + 1e-9 in ALL arms. [classical ceiling]
- H6 Gated − uncoupled crystallized >= +0.030.
- H7 Mechanism effect: gated full-cycle residual at least 0.05
  below gated ablation (mechanisms off), same seeds.
- H8 Long-horizon fluidity: steps=400, recreate on, cap 24,
  gated mechanism protocol: final cryst >= 0.80, mean cryst
  over last 50 steps >= 0.80, bubbles reach cap 24, max
  generation >= 3. Seeds 5430000–5430015 / 5440000–5440015
  (n=16+16), means must pass both splits.
- H9 Cap scaling: cap 12/24/48/96, steps=120, recreate on,
  gated mechanism protocol, seeds 5430000–5430015: cryst at
  cap 96 within 0.06 of cap 24; bubbles reach cap at every
  cap; mean generation at cap 96 >= generation at cap 24 + 1;
  wall time per bubble-step at cap 96 <= 2x cap 12
  (near-linear compute; timing on this machine, reported).
- H10 One-bubble infinity: bubbles=1, cap 48, steps=200,
  gated mechanism protocol, seeds 5430000–5430015 /
  5440000–5440015: bubbles reach 48, mean max generation
  >= 4, final cryst >= 0.80, both splits.

Reported unscored: half-period PT residual, transfer entropy,
final residual MI, symmetry error (0 by projection in mechanism
arms — stated, not scored), open/uncoupled values, observer
diff, compute seconds per run / per bubble-step / per spawn,
memory scaling note (arrays O(cap × membranes × 16 × 16)).

## Avatar / support deliverables (not scored)

`avatar-frame.html` (universal avatar frame prototype:
input idea/context/culture/commerce → config → empathetic
performing avatar, empathy gates, cultural authority,
human-gated autonomy limits), `UNIVERSAL_AVATAR_FRAME.md`
(spec), `SUPPORT.md` (one-page support summary, honest limits,
commercial paths). No autonomy, empathy, or consciousness claim:
the avatar is a governed software character; a human approves
content and cultural material.

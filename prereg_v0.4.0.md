<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.4.0 — frozen preregistration (Checks 8/9 adjudication)

Written BEFORE any v0.4.0 arm was run. Classical toy ONLY. No claim
about nature, real universes, wormholes, spacetime, gravity, quantum
mechanics, entanglement, brains, consciousness, or living systems.
"Bubble universe" = a group of arrays. "Wormhole portal" = a coupling
mask between groups. "Spooky" is a label in the source proposal, not
a mechanism here: every coupling in this model is an explicit array
operation in `infinity.py`, and a properly defined CHSH statistic on
it is a local-hidden-variable statistic by construction.

v0.3.0 FAILs (H3 inheritance delta −0.159/−0.160, H8 rotating −
scrambled −0.005/−0.006) stay in the record. Nothing in v0.4.0
re-scores, renames, or tunes them away. There is no "9/9" target:
v0.4.0 has its own frozen hypotheses below, scored pass or fail.

## Source proposal and adjudication (Jean paste, 2026-12-22)

The paste proposes Check 8 (PT / time-ellipse invariance,
residual ≤ 1e-3 over ≥10 cycles, cryst ≥ 0.85) and Check 9
(cross-bubble mutual information > open + 3σ_null, visibility
V > 1/√2, and a drop-in module scoring a "wave correlator"
S > 2 as PASS), with a three-arm matrix (uncoupled / open / gated,
same seeds). Adjudicated line by line:

**Adopted:** the three-arm same-seed matrix; a PT-style residual
(mirror + half-period ellipse shift) as an observable; cross-bubble
mutual information against an uncoupled null; a phase-visibility
observable; keeping every failure visible with exact values.

**Rejected as written (with reasons, reported not scored):**
1. **S > 2 as a pass criterion is backwards for this model.**
   The paste's `S_wave` is not a CHSH statistic: its correlators
   E(a,b) = ⟨cos((θ_A−a) − (θ_B−b))⟩ are cosines of a phase
   difference, not expectations of products of dichotomic ±1
   outcomes under independently chosen settings. Cosine
   correlators of that form reach 2√2 for perfectly aligned
   classical phases (θ_A = θ_B) with no entanglement, no
   nonlocality, and no settings independence — S_wave > 2 would
   prove nothing. A properly defined CHSH statistic here
   (outcomes A(a), A(a′), B(b), B(b′) all computed from the same
   classical state) is a local hidden variable model by
   construction and satisfies S ≤ 2 exactly, per trial. v0.4.0
   therefore scores the **ceiling** S ≤ 2 as an audit check
   (H5) and reports the paste's S_wave unscored, to show it can
   exceed 2 classically.
2. **PT residual ≤ 1e-3 is impossible under the model's noise.**
   The state is real, x ∈ ℝ, with post-tanh noise η, σ = 0.03.
   Even if the deterministic part were exactly PT-invariant, the
   residual ‖x(t+T/2) − flip(x(t))‖/‖x(t)‖ has a noise floor of
   about √2·σ / RMS(x) ≈ 0.042 (RMS(x) ≈ 1 saturated). A 1e-3
   bar could only pass with σ ≈ 0, i.e. by changing the model.
   v0.4.0 bar is set at 0.10 (≈2.4× the noise floor) plus
   gated < open; the 1e-3 value is reported against, not scored.
   Also "≥10 cycles": canonical run is 40 steps = 2 ellipse
   periods (period 20); 10 cycles would be a different protocol.
   v0.4.0 uses the half-period pairs inside the canonical run.
3. **ψ complex is not the model state.** There is no complex
   field, no gauge phase, and no holonomy in `infinity.py`.
   The PT observable is therefore defined on the real membrane
   state x (mirror flip + half-period shift), and "phase" for
   Check 9 is defined from real order parameters (below), not
   invented as a complex amplitude.
4. **Visibility V > 1/√2 alone proves no coupling.** Bubbles
   crystallizing onto a shared target template have aligned
   order-parameter phase even uncoupled (common cause). V is
   scored only together with gated > open, and the coupling
   claim rests on the MI contrast against the uncoupled null
   (H3), not on V.
5. **MI > open + 3σ is not the right null contrast.** Open
   portals at density 0.30 collapse crystallization (v0.2.0:
   0.378) and inject a common drag field, which can itself
   correlate residuals. The honest null for "gated coupling
   correlates bubbles" is the uncoupled arm on the same seeds.
   Gated-vs-open MI is reported; H3 scores gated − uncoupled.

## Protocol (frozen)

Canonical dynamics unchanged (v0.2.0/v0.3.0 canonical: membranes=2,
initial bubbles=4, f=0.11, G=3, k_pin=3, c_res=0.05, sigma=0.03,
rho=0.5, depth=0.85, hex, inertia 2, portals=0.30, portal_gain=1.5,
calib=3.0, alpha=1.0, steps=40) with two measurement-protocol
settings, identical in all arms: ellipse="rotating" (period 20,
ecc 0.8, total 0.9 — a half-period shift must exist for Check 8;
canonical fixed thirds are shift-invariant and would make the PT
observable vacuous) and recreate=False (fixed 4 bubbles, so bubble
pairs are the same objects at every step; spawning would change
the pair set mid-run). This protocol is stated wherever results
are quoted; it is not a new canonical.

Three arms, same seeds, one field differs:
- `uncoupled` — portal_mode="none" (null).
- `open` — portal_mode="open".
- `gated` — portal_mode="gated".

Seeds fresh, disjoint from v0.1.0 (1410000s/1420000s), v0.2.0
(2410000s/2420000s), v0.3.0 (3410000s/3420000s) and pilot (990000s):
primary 4410000–4410095, robustness 4420000–4420095 (n=96+96),
paired within split. Every hypothesis must pass on BOTH splits.

## Observables (frozen definitions, `checks_8_9.py`)

Snapshots x_t (active bubbles, after update) via the read-only
observer hook, t = 0..39; final target h from return_state.

- **PT residual** (Check 8): mean over t = 20..29 of
  ‖x_{t+10} − flip(x_t)‖₂ / ‖x_t‖₂, flip = mirror over last axis,
  10 steps = half the ellipse period. Per seed, then mean.
- **Residual MI** (Check 9): final residuals r = x − h per bubble;
  for each of the 6 bubble pairs, binned MI (nats) of site
  residuals (2 membranes × 16×16 = 512 sites) with fixed bin
  edges (−∞, −0.1, 0, 0.1, +∞), bias-corrected by subtracting
  the mean MI of 10 site-shuffled copies of the second bubble
  (dedicated RNG stream). Mean over pairs, per seed.
- **Phase / visibility**: per bubble order vector
  p = mean(x·h), q = mean(x·rot90(h)), φ = atan2(q, p);
  V = |mean_b exp(iφ_b)| at final step, per seed. (Canonical
  membranes are bands/stripes, for which rot90(h) is the
  quadrature pattern; stated, not assumed for other patterns.)
- **Proper CHSH**: trials = (seed, bubble pair); outcomes
  A(a) = sign(cos(φ_A − a)) ∈ {−1,+1} (≥0 → +1), settings
  a ∈ {0, π/2}, b ∈ {π/4, −π/4};
  S = |E(0,π/4) + E(0,−π/4) + E(π/2,π/4) − E(π/2,−π/4)|.
  All four outcomes derive from the same classical φ pair, so
  S ≤ 2 exactly per trial; H5 audits that ceiling.
- **Paste's S_wave** (unscored): E(a,b) = ⟨cos((φ_A−a) − (φ_B−b))⟩
  with the paste's angles (0, π/4, π/2, 3π/4) and combination
  |E00 − E01 + E10 + E11|, reported to show classical > 2.

## Hypotheses (frozen bars, both splits)

- H1 Gated crystallized >= 0.85. [paste Check 8 cryst bar kept]
- H2 PT residual gated <= 0.10 AND gated < open.
  [paste bar 1e-3 rejected: noise floor ≈ 0.042; reported]
- H3 MI coupling: paired per-seed (gated − uncoupled) residual MI
  mean >= +0.010 nats AND mean > 3 × paired standard error.
- H4 Visibility: gated V >= 0.707 AND gated V > open V + 0.10.
  [1/√2 bar kept, but only with the open contrast]
- H5 Classical ceiling: proper CHSH S <= 2 + 1e-9 in ALL arms.
  [paste S > 2 PASS criterion rejected as backwards]
- H6 Portal causality in protocol: gated − uncoupled
  crystallized >= +0.030.

Reported unscored: PT residual vs 1e-3; S_wave per arm vs 2;
gated − open MI; uncoupled/open cryst, PT, V; observer diff.

## Decision rule for game defaults (frozen)

Canonical dynamics unchanged; game defaults stay v0.2.0 canonical
regardless of score. Game subtitle gains the v0.4.0 score and the
honest one-liner (classical ceiling S ≤ 2; no entanglement claim)
after results, whatever they are.

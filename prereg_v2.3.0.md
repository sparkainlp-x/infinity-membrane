<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.3.0 — Serpentine hollow self-corrector

Frozen 2026-12-24 before implementing v2.3.0 and before any
v2.3.0 scored arm ran. No pilot arm. Jean's direction:
"Serpentine hollow quantum self corrector". Following v2.2.0
(4/12, tests 184/184, local; 8 FAILs stay), whose named next
candidate was: need-gated deposit where the receiver is weak,
plus sign-flipping damage so lost > 0; sham must then lose.
Fresh paired seeds A `19610000+i`, B `19620000+i`, i=0..63
(n=128), disjoint from prior splits. Local only; nothing pushed.

Classical toy ONLY. "Quantum" is a metaphor label in Jean's
direction only — no quantum mechanics is simulated and no claim
about nature, quantum systems, spacetime, brains, consciousness,
or living systems is made. "Serpentine" = a sine-curve path mask;
"hollow" = shell-only deposit with an untouched core;
"self-corrector" = repair field from the membrane's own spatial
neighbours (no target h used by the corrector). Kept/lost are
dimensionless mean-squared-amplitude proxies.

## Frozen design

- Geometry/state as v1.9–v2.2: 16x16, 2 bubbles, hB = flipud(hA),
  x0 = -0.85h + 0.10 noise, 10 pre-steps to crystallize.
- Serpentine path: y = 7.5 + 3.5*sin(2*pi*x/16), x in [0,15],
  sampled densely; distance d from each site to the curve.
  Shell (hollow wall): 0.8 <= d <= 2.0. Core (hollow centre):
  d < 0.8. Outside: d > 2.0. Deposit acts on shell only
  (filled_core control also deposits on core).
- Damage (all modes, identical): sign-flip impulse in arctanh
  space, z += -2.2 * h * shell. This flips shell signs (lost > 0
  by design, fixing the v2.2 amplitude-only damage), core and
  outside untouched. No recovery _step phase afterwards
  (v1.9/v2.0 lesson); repair is only the corrector below.
- Self-corrector: K=6 sequential sweeps. Each sweep, neighbour
  field f = cross_mean(x) (own membrane, no h). Need per site:
  need = 0.5*(1-|x|) + 0.5*max(-x*sign(f), 0), so weak sites
  and sites disagreeing with their neighbours get help first
  (need-gated, the v2.2 fix). Impulse z += 1.5 * need * f * shell.
- Controls, same K/gain/damage:
  - sham: neighbour-field signs shuffled across shell sites
    (rng seed+999983, magnitudes kept), same need gate.
  - strength_gated: v2.2-style gate, need replaced by
    0.5*|x| + 0.5*max(x*sign(f), 0) (help where already strong).
  - uniform_need: need replaced by its shell mean (same total
    help, untargeted).
  - filled_core: self-corrector but deposit on shell+core.
  - no_correction: damage only.
- Metrics: shell kept/lost/cryst, core kept, damage =
  cryst_pre_damage_shell - cryst_post_shell, damaged-shell lost.
- Observer: read-only copies, ignored; diff exactly 0.0.

## Hypotheses (bars frozen)

- H1 self_corrector shell kept >= no_correction + 0.05.
- H2 self_corrector shell lost <= no_correction - 0.02.
- H3 self_corrector shell damage <= no_correction - 0.05.
- H4 sham shell kept <= self_corrector - 0.02 (sham loses now).
- H5 strength_gated shell kept <= self_corrector - 0.02
  (need-gating beats strength-gating, the v2.2 flaw reversed).
- H6 uniform_need shell kept <= self_corrector - 0.01
  (targeting weak sites matters, not just total help).
- H7 self_corrector shell kept >= filled_core shell kept - 0.01
  (hollow shell is not worse than filled on the shell).
- H8 sign-flip sanity: damaged shell lost >= 0.05.
- H9 observer diff exactly 0.0.
- H10 geometry: 0 < core < shell < 256 and shell+core < 256.
- H11 self_corrector shell cryst >= no_correction + 0.05.
- H12 sham shell damage >= self_corrector damage + 0.05.

FAILs stay in the record. No bar moves after seeing results; a
fix would be a new version with fresh seeds. Disclosed by
construction: damage uses h to flip signs (an adversary, not
help); the corrector itself uses no h, only own neighbours, so
H1–H7/H11/H12 are not built in. Patterns are smooth by
construction (mirror_patterns), so neighbour consensus carries
real information — that smoothness is the mechanism under test,
not a claim about nature.

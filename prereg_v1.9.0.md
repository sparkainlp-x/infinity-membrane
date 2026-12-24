<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.9.0 — Energy collision inside the infinity loop

Frozen 2026-12-24 before implementing v1.9.0 and before any v1.9.0
scored arm ran. No pilot arm. Jean's direction: "Create Run sil
energy" (run simulation, energy), after the bulb-filament infinity
loop shape and "Create collision inside". Prior scores stay exactly
as recorded (v1.8.0 8/13, tests 157/157, FAILs kept); this version
re-scores nothing and moves no prior bar. Fresh paired seeds
A `19210000+i`, B `19220000+i`, i=0..63 (n=64+64), disjoint from
prior splits. Local only; nothing pushed by this experiment.

Classical toy ONLY. No claim about nature, energy in physics,
particle collisions, spacetime, quantum mechanics, brains, or living
systems. "Energy" here is a dimensionless proxy: mean squared
amplitude of simulated arrays. "Infinity loop" is a lemniscate curve
drawn on a 16x16 grid (the filament shape). "Collision" is an
impulse applied where the two lobes cross. "Gate" is the formal-spec
rule: aligned help passes, misaligned/borderline passes 0.

## Frozen design

- Geometry: Bernoulli lemniscate, a=6.5, centre (7.5,7.5), 720 curve
  samples. Loop mask = grid sites within distance 1.0 of the curve.
  Collision zone = loop sites within radius 3.0 of the centre
  (the crossing). Both masks deterministic, seed-independent.
- State: 2 bubbles, mirror target patterns h (h = +/-1), x starts
  -0.85h + 0.10 noise, 10 strong pre-steps (field 0.8x + 1.2h,
  symmetry pull 0.5, tanh, sigma=0.03), as in collision.py strong.
- Impulse (canonical energy E=1.5) on collision-zone sites only:
  partner = other bubble; aligned = partner*h.
  gated: E*max(aligned,0)*h. open (ungated): E*partner.
  none: 0. sham: gated form but aligned values shuffled across
  zone sites (rng seed+999983) — same passed magnitudes, wrong
  addresses.
- Post: measure immediately, then 15 recovery steps, measure again.
- Metrics (zone means): cryst = fraction |x-h|<0.20;
  damage = cryst_pre - cryst_post;
  offered = E^2 * mean(partner^2) (total energy proxy offered);
  deposited = mean(impulse^2) (passed through the door);
  filtered = E^2 * mean(min(aligned,0)^2) for gated/sham, else 0;
  kept = mean(max(x*h,0)^2) after recovery (aligned energy kept);
  lost = mean(max(-x*h,0)^2) after recovery (misaligned energy).
  Bookkeeping identity: offered = deposited + filtered exactly for
  gated (h=+/-1 decomposition); residual reported.
- Observer: read-only copies each step, return ignored; diff vs
  no-observer run must be exactly 0.0.

## Hypotheses (bars frozen)

- H1 gated damage <= 0.01 (mean over A+B).
- H2 open damage >= gated damage + 0.05.
- H3 gated kept >= open kept + 0.02.
- H4 gated lost <= open lost - 0.02.
- H5 none damage <= 0.01 (no-collision control).
- H6 sham kept <= gated kept - 0.01 (alignment, not just filtering
  amount, does the work).
- H7 gated deposited strictly increasing for E in (0.5, 1.5, 3.0).
- H8 open damage at E=3.0 >= open damage at E=0.5 + 0.02.
- H9 observer diff exactly 0.0.
- H10 accounting residual |offered - deposited - filtered| < 1e-9
  for gated, every seed.
- H11 open recovery: cryst_final >= cryst_post + 0.02 (whole grid).
- H12 geometry sanity: 0 < zone sites < loop sites < 256 and loop
  fraction in (0.10, 0.60).

FAILs stay in the record. No bar moves after seeing results; a fix
would be a new version with fresh seeds.

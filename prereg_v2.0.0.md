<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.0.0 — Pulled crystal collision in the infinity loop

Frozen 2026-12-24 before implementing v2.0.0 and before any v2.0.0
scored arm ran. No pilot arm. Jean's direction: "Pulled crystal
csli" (pulled crystal collision), following v1.9.0 energy collision
inside the bulb-filament infinity loop (9/12, tests 163/163, FAILs
kept; recovery erased kept/lost signature and the magnitude-shuffle
sham could not damage — both lessons used here, no prior bar moved,
nothing re-scored). Fresh paired seeds A `19310000+i`,
B `19320000+i`, i=0..63 (n=64+64), disjoint from prior splits.
Local only; nothing pushed by this experiment.

Classical toy ONLY. No claim about nature, real crystals, crystal
healing/energy, particle collisions, spacetime, quantum mechanics,
brains, or living systems. "Crystal" here is a simulated packet with
a 6-sector symmetric sign pattern (geometry only, as in v0.9.0).
"Pulled" means its centre is translated step by step along the
lemniscate; "collision" is the impulse it applies to membrane sites
it overlaps, strongest where the lobes cross. "Energy/kept/lost"
are dimensionless mean-squared-amplitude proxies. "Gate" is the
formal-spec rule: aligned help passes, misaligned passes 0.

## Frozen design

- Geometry/state: as v1.9.0 — lemniscate a=6.5, centre (7.5,7.5),
  16x16 grid, loop mask distance <=1.0, collision zone = loop sites
  within radius 3.0 of centre; 2 bubbles, mirror targets h=+/-1,
  x=-0.85h+0.10 noise, 10 strong pre-steps (0.8x+1.2h, symmetry
  pull 0.5, tanh, sigma=0.03).
- Crystal packet: disk radius 2.0 around its centre (13 sites);
  value at offset (dx,dy) != (0,0) is sign(cos(3*atan2(dy,dx)))
  (6 alternating sectors, hexagonal symmetry), centre +1.
  Canonical amplitude A=0.6 per pull step; strength multiplier
  E in (0.5, 1.0, 2.0) scales amplitude (canonical E=1.0).
- Pull: 32 steps, centre on the lemniscate at t=2*pi*k/32,
  k=0..31 (starts at crossing, lobe, crossing, other lobe),
  centre rounded to nearest grid site. At each step the packet
  field c (0 outside packet) collides with both bubbles:
  aligned = c*h.
  gated: impulse = E*A*max(aligned,0)*h.
  open (ungated): impulse = E*A*c.
  none: impulse = 0 (empty pull).
  sham: gated magnitudes with signs shuffled — impulse =
  E*A*max(aligned,0)*s, s = +/-1 shuffled across packet sites
  per step (rng seed+999983); same passed magnitudes as gated,
  wrong signs (fixes the v1.9.0 sham flaw by construction).
  Impulses accumulate in arctanh space; no noise/dynamics between
  pull steps. Then measure (impact), then 15 recovery steps,
  measure again (final).
- Metrics (zone means unless stated): cryst = fraction |x-h|<0.20;
  damage = cryst_pre - cryst_impact; kept_impact/lost_impact =
  mean(max(+/-x*h,0)^2) at impact; kept_final/lost_final after
  recovery; offered/deposited/filtered = per-step zone means of
  open/gated/misaligned impulse squares summed over pull steps.
  Identity offered = deposited + filtered exactly for gated.
- Observer: read-only copies each step, ignored; diff vs
  no-observer run exactly 0.0.
- Traversal sanity: packet centre x-extent covers both lobes
  (min < 7.5 < max), min centre distance to (7.5,7.5) < 1.0
  (crossing visited), packet sites > 0 every step.

## Hypotheses (bars frozen)

- H1 gated damage <= 0.01 (mean over A+B).
- H2 open damage >= gated damage + 0.05.
- H3 gated kept_impact >= open kept_impact + 0.02.
- H4 gated lost_impact <= open lost_impact - 0.02.
- H5 none damage <= 0.01 (empty-pull control).
- H6 sham damage >= gated damage + 0.02 (sign alignment, not just
  passed magnitude, does the work).
- H7 gated deposited strictly increasing for E in (0.5, 1.0, 2.0).
- H8 open damage at E=2.0 >= open damage at E=0.5 + 0.02.
- H9 observer diff exactly 0.0.
- H10 accounting residual |offered - deposited - filtered| < 1e-9
  for gated, every seed.
- H11 open recovery: cryst_final >= cryst_impact + 0.02 (whole grid).
- H12 traversal/geometry sanity as above, and
  0 < zone sites < loop sites < 256.

FAILs stay in the record. No bar moves after seeing results; a fix
would be a new version with fresh seeds. Known by construction
(disclosed, not hidden): gated impulses only push x toward h, so
H1 is near-tautological; the informative contrasts are H2/H3/H4/H6
and the impact-vs-final kept/lost behaviour.

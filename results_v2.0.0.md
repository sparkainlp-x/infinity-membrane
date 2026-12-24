<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.0.0 — Pulled crystal collision in the infinity loop

Classical toy ONLY. "Crystal" = simulated 6-sector symmetric packet
(geometry only); no claim about nature, real crystals, healing,
energy, collisions in physics, or living systems. Design frozen in
`prereg_v2.0.0.md` before any scored run; no pilot arm; fresh paired
seeds A `19310000+i`, B `19320000+i`, i=0..63 (n=128). Local only,
not pushed. Tests: **170/170** (7 new).

## Score: 12/12

| mode | damage | kept impact | lost impact | kept final | lost final |
|---|---|---|---|---|---|
| gated | 0.0000 | 0.9840 | 0.0000 | 0.9268 | 0.0000 |
| open | 0.2743 | 0.7262 | 0.0453 | 0.9268 | 0.0000 |
| none | 0.0000 | 0.9236 | 0.0000 | 0.9268 | 0.0000 |
| sham (signs shuffled) | 0.1567 | 0.8301 | 0.0047 | 0.9268 | 0.0000 |

Crystal offered (zone, summed over 32 pull steps) 1.8900 =
aligned part 0.9150 + misaligned part 0.9750, accounting residual
max 1.1e-16. Observer diff exactly 0.0. Open damage E=2.0 minus
E=0.5 = +0.2698. Open recovery cryst +0.1028. Traversal: centre
x from 1.0 to 14.0 (both lobes), crossing distance 0.0, packet
>=12 sites every step; loop 64 sites, zone 24.

## Honest reading

- The gate did the work at impact: gated kept 0.9840 (above even
  the empty pull, 0.9236 — aligned crystal help helps), open kept
  0.7262 with 27.4% of the crossing damaged, sign-shuffled sham
  in between (damage 0.1567) — fixing the v1.9.0 sham flaw:
  same magnitudes, wrong signs, real damage. Sign alignment, not
  passed amount, is the mechanism in this toy.
- H1 (gated damage 0) is near-tautological by construction,
  disclosed in the prereg: gated impulses only push toward h.
  The informative contrasts are H2/H3/H4/H6.
- Recovery still erases the signature (unscored observation, same
  as v1.9.0): after 15 steps all modes saturate to kept_final
  0.9268 / lost_final 0.0000 / cryst_final 1.0000. Impact metrics
  were preregistered as primary for exactly this reason.
- No FAILs this version; prior FAILs (v1.9.0 9/12 etc.) stay
  exactly as recorded. A 12/12 on a toy whose gate is defined to
  pass only aligned help is a consistency check of the mechanics,
  not evidence about nature.

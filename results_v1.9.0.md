<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.9.0 — Energy collision inside the infinity loop

Jean's direction 2026-12-24: "Create Run sil energy", after the
bulb-filament infinity-loop shape and "Create collision inside".
Prereg `prereg_v1.9.0.md` frozen before code, no pilot, bars unmoved.
Seeds A `19210000+i`, B `19220000+i`, i=0..63 (n=128 paired).
Classical toy ONLY: "energy" = dimensionless mean-squared-amplitude
proxy; no claim about nature or physical energy. Local only, not pushed.

## Score: 9/12 (FAILs kept)

Geometry: loop 64/256 sites (fraction 0.25), collision zone 24 sites
at the lemniscate crossing.

Means at E=1.5 (zone):

| mode | damage | offered | deposited | filtered | kept (final) | lost (final) | cryst final |
|---|---|---|---|---|---|---|---|
| gated | 0.0000 | 2.0833 | 0.3471 | 1.7362 | 0.9263 | 0.0000 | 1.0000 |
| open (ungated) | 0.6705 | 2.0833 | 2.0833 | 0.0000 | 0.9263 | 0.0000 | 1.0000 |
| none | 0.0000 | 2.0833 | 0.0000 | 0.0000 | 0.9263 | 0.0000 | 1.0000 |
| sham | 0.0000 | 2.0833 | 0.3471 | 1.7362 | 0.9263 | 0.0000 | 1.0000 |

PASS: H1 gated damage 0.0; H2 open-gated damage +0.6705 (bar +0.05);
H5 none damage 0.0; H7 gated deposited 0.0386 < 0.3471 < 1.3884 for
E=0.5/1.5/3.0; H8 open damage E=3 minus E=0.5 = +0.7669; H9 observer
diff exactly 0.0; H10 accounting residual max 6.7e-16
(offered = deposited + filtered exactly); H11 open recovery +0.0629
whole-grid; H12 geometry.

FAIL (kept, bars unmoved):
- H3 gated kept - open kept = 0.0 (bar +0.02). After 15 recovery
  steps every mode saturates to the same kept 0.9263 — recovery
  erases the collision's energy signature at final measure.
- H4 open lost - gated lost = 0.0 (bar +0.02). Same saturation:
  final misaligned energy is 0.0000 in all modes.
- H6 gated kept - sham kept = 0.0 (bar +0.01). Sham design flaw,
  disclosed: shuffled aligned values passed through max(.,0)*h are
  still always in the aligned direction, so sham cannot damage;
  it tests address, but the impulse sign never flips. A real sham
  must shuffle signs, not magnitudes (next version, fresh seeds).

Unscored diagnostic (post-hoc, not a check): immediately after the
collision (post=0), kept gated 0.9348 vs open 0.4507 vs none 0.9226
vs sham 0.9347; zone cryst gated 1.0000 vs open 0.3295. The gate's
energy advantage is real at impact and gone after recovery — that
is exactly what H3/H4 measured and failed.

Plain words: bubble + gate + keep good stuff. The good door let
0.3471 of 2.0833 offered energy in and filtered 1.7362; zero damage.
The open door let all 2.0833 in and damaged 67% of the crossing
zone — then the membrane repaired itself in 15 steps. Observer
watched, changed nothing (diff 0.0).

Next falsifiable candidates: kept/lost measured at impact as the
scored endpoint (fresh prereg/seeds), sign-shuffled sham, weaker
recovery (fewer steps / lower pull) so final kept can differ,
energy sweep damage curve gated vs open.

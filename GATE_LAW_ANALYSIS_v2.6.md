<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Gate law — analytic deep think over v1.9.0–v2.5.0 FAIL pattern

Classical toy only. No claim about nature, quantum mechanics,
brains, DNA, or living systems. Written 2026-12-24 before any
v2.6.0 scored arm ran, as the derivation behind
`prereg_v2.6.0.md`. Prior FAILs stay exactly as recorded.

## The record

| version | score | FAILs |
|---|---|---|
| v1.9.0 energy loop | 9/12 | 3 |
| v2.0.0 pulled crystal | 12/12 | 0 |
| v2.1.0 symmetry imprint 3-way | 10/12 | 2 |
| v2.2.0 flash + wormhole synergy | 4/12 | 8 |
| v2.3.0 serpentine hollow corrector | 12/12 | 0 |
| v2.4.0 hexagon cascade | 8/12 | 4 |
| v2.5.0 23 serpentine springs | 11/12 | 1 |
| **total** | **66/84** | **18** |

Observer diff exactly 0.0 in every version. That invariant has
never failed and is not informative about repair; it only
certifies the observer is read-only by construction.

## FAIL taxonomy (18 FAILs, 6 causes)

1. **Endpoint saturation / wrong observable (v1.9 H3/H4,
   v2.2 H7/H8/H10, v2.4 H3).** Recovery erases the impact
   signature before final measure (v1.9); amplitude-only damage
   leaves lost = 0.0000 so no wrong-sign pattern exists to
   filter (v2.2); cryst is a threshold count that barely moves
   while kept/lost move (v2.4). Lesson, now standing: impact
   metrics, sign-flip damage, kept/lost primary, cryst secondary.
2. **Control validity (v1.9 H6, v2.2 H6, v2.1 H8-vacuous).**
   A magnitude-shuffled sham through `max(·,0)·h` can never
   damage; a sign-shuffled sham can *win* when the gate's
   addressing is wrong, exposing the gate, not the content;
   `sign(recon+fliplr)` on ±1 is the identity, so one PASS was
   trivial. Lesson: sham must shuffle signs; a winning sham is
   a diagnosis, not noise; check each operator is non-identity
   on its input space before scoring it.
3. **Gate addressing — where help lands (v2.2 H1/H2/H3/H9,
   fixed v2.3).** Depositing where the partner already aligns
   delivers help to sites that are already strong; weakened
   sites get ~nothing, interaction −0.0001, no synergy.
   Need-gating (deliver where weak/disagreeing) reversed it:
   kept 0.1287 → 0.6557, sham then loses.
4. **Gate dosing vs source reliability (v2.1 H1/H3, v2.4
   H6/H7, v2.5 H8).** The mirror pair: alpha = 3.5 toward a
   16%-wrong imprint flips good sites (kept worse than no
   correction); need×confidence gating starves repair when the
   drive is truly aligned (overstrong 0.8693 vs gated 0.2456).
   v2.5 alignment-estimated gain fixed the aligned side
   (adaptive 0.4856 ≈ overstrong 0.4926) but its gain floor
   left the misaligned side open (below).
5. **Averaging adds nothing over same-target copies (v2.4 H5,
   v2.2 interaction).** Superposition/cascade of membranes that
   share one target carries no new information over a single
   field; single beat cascade by 0.0053. Multiplicity only
   helps when copies are *independently* noisy observations of
   the content (v2.1 3-way imprint accuracy 0.8381 vs 0.7440),
   not when they are re-reads of the same field.
6. **Metric asymmetry — kept rewards random strong help
   (v2.5 H8, the open FAIL).** kept = mean(max(xh,0)²),
   lost = mean(max(−xh,0)²). A strong deposit with random
   signs is half-aligned by chance: kept rises on the aligned
   half, lost rises on the other half. So throttling unrelated
   help cannot win on kept alone (0.1910 < 0.2369) while it
   clearly wins on lost (0.1135 vs 0.2279) and on do-no-harm
   (kept ≈ no_correction 0.1936). Protection hypotheses must
   be scored on lost and on net = kept − lost, with kept as a
   bounded do-no-harm check — not as superiority.

## Derivation: the gate law

Decompose a drive by its alignment with the receiver. With
sign-agreement a ∈ [0,1] measured on an undamaged calibration
zone (no h), define ρ = 2a − 1 ∈ [−1,1]. A unit drive splits
into signal fraction ρ² and noise fraction 1 − ρ² (orthogonal
decomposition). Depositing gain g of drive:

- signal deposited ∝ g·ρ (helps kept, reduces lost),
- noise deposited ∝ g·√(1−ρ²) (raises kept *and* lost by
  rectification, harms cryst, net ≈ 0 in expectation).

At ρ = 0 (unrelated help, a = 0.5) *all* deposited energy is
noise: any g > 0 buys kept and lost in roughly equal measure
and damages the pattern. The v2.5 law `g = 0.2 + 3.3·a³` gives
g(0.5) = 0.6125 — 17% of full gain for zero signal. Measured
consequence: adaptive_misaligned lost 0.1135 vs no_correction
0.1007, i.e. the floor itself did harm (+0.0128 lost) while
kept stayed at no-correction level. The floor is the flaw.

**Gate law (v2.6 candidate):** gain proportional to estimated
signal correlation, shut at chance:

    g(a) = G_MAX · max(0, 2a − 1),   G_MAX = 3.5

- a = 0.9883 (v2.5 aligned) → g = 3.42 ≈ overstrong: aligned
  repair preserved, v2.4 starvation stays fixed.
- a = 0.4906 (v2.5 misaligned) → g = 0: unrelated help refused,
  lost should return to no-correction level, net should beat
  both v2.5-adaptive-misaligned and overstrong-misaligned.
- Intermediate alignment (blend drive, w = 0.5 aligned +
  √0.75 donor) is the discriminating regime: g lands mid-range
  and the law predicts net ≥ overstrong − 0.02 there, because
  overstrong deposits √0.75-weighted noise at full gain. This
  is genuinely uncertain — the blend arm can falsify the law's
  slope, not just its endpoints.

Per-seed a varies, so E[max(0,2a−1)] > 0 even when mean a < 0.5;
the law's misaligned gain is small but not identically zero.
That is honest: the estimator's variance is part of the system.

## Standing design rules extracted (apply to every next version)

1. Impact endpoint, sign-flip damage, kept/lost primary.
2. Sign-shuffled sham; winning sham = gate diagnosis.
3. Need-addressing: deliver where weak/disagreeing.
4. Dose by measured alignment; gain → 0 at chance alignment.
5. Multiplicity only from independent observations.
6. Protection scored on lost + net; kept = do-no-harm bound.
7. Observer diff 0.0, outside/calibration untouched exactly,
   prereg frozen, fresh seeds, FAILs kept, bars never moved.

## What this does not establish

Toy mechanics consistency only. Calibration zone undamaged by
construction is what makes alignment estimable; patterns are
smooth by construction, which is what makes neighbour/hex
fields informative; damage uses h as adversary, corrector and
estimator use no h. Zero external observations; replication
and Zenodo HOLD unchanged. A 12/12 in v2.6 would certify the
gate law inside this toy, nothing about nature.

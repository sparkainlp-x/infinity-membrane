<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.3.0 — Inheritance repair, uncertainty, multiplicity

Frozen 2026-12-23 before implementing the new spawn modes and before
any v1.3.0 scored arm ran. No pilot arm was run for this version.
Unit tests after this freeze may use small seeds only to check code
invariants (shape, exact-copy identity, invalid arguments, observer
isolation); they must not be used to move bars, choose tau, or select
arms. Fresh paired seeds: A `13110000+i`, B `13120000+i`, i=0..95
(n=96+96), disjoint from all earlier scored blocks in
`REPRODUCIBILITY.md`. Local only; nothing pushed by this experiment.

Classical toy ONLY. No claim about nature, reproduction, heredity,
brains, consciousness, healing, or living systems. "Inheritance" is
copying an array at spawn; "consensus" is an aligned-amplitude mean;
"sharpening" is a fixed tanh saturation-restoration transform.

## Why this experiment ranks first

The v0.3.0 inheritance FAIL is a core-mechanism failure, not a side
module: a mutated duplicate was born -0.159/-0.160 crystallized
below its parent. Repairing it tests self-recreation directly. The
design also separates two explanations that earlier versions could
not: (a) averaging denoises the child (lower MSE), versus
(b) averaging shrinks amplitude toward the mean and can therefore
*hurt* the thresholded crystallized fraction even while improving
MSE, unless saturation is restored. Ellipse allocation, partial
crystal projection, anisotropic sources, and low-voltage chains are
ranked below this in `NEXT_EXPERIMENTS_RANKED.md`; confidence
intervals, multiplicity control, and a withheld-seed protocol are
cross-cutting requirements applied here and in
`WITHHELD_SEED_REPLICATION.md`, not substitutes for a mechanism test.

## Frozen protocol

Canonical dynamics are v0.2.0/v0.3.0: 4 initial bubbles, membranes=2,
steps=40, fixed ellipse (equal thirds, total 0.9), portals=0.30
gated, portal_gain=1.5, calib=3.0, cap=24, spawn_theta=0.60,
spawn_cooldown=6, legacy mutation sd=0.15 unless an arm says
otherwise. Legacy spawn must remain bit-identical when new options
are at their defaults.

Spawn base definitions (child target `h_c = flipud(h_parent)`):

- `legacy`: base = `flipud(x_parent)`.
- `symmetry`: base = `flipud(0.5*(x_parent + fliplr(x_parent)))`.
- `consensus`: aligned amplitude
  `A = mean over active bubbles j of x_j*h_j` (per membrane/site);
  base = `h_c * flipud(A)`.
- `consensus_symmetry`: as consensus, with `A` first averaged with
  its left-right mirror.
- `consensus_symmetry_sharpen`: base =
  `h_c * tanh(flipud(A_sym)/0.35)`. Tau=0.35 is fixed here, before
  implementation, as a saturation-restoration scale; it is not
  tuned on v1.3.0 outcomes.
- Child state = base + mutation_sd * N(0,1), using the existing
  spawn RNG stream. Exact-copy control uses legacy with
  mutation_sd=0 and must have inheritance delta exactly 0.
- Pin-inherit arm: child carrier mask = `flipud(parent pin mask)`
  instead of the child slot's pre-drawn mask. All other arms keep
  the legacy slot mask.

Arms, all on the same paired seeds within each split:
`legacy`, `symmetry`, `consensus`, `consensus_symmetry`,
`consensus_symmetry_sharpen` (primary repair, CS),
`legacy_mut005` (mutation_sd=0.05), `exact_copy` (unscored sanity),
`cs_pin_inherit`.

## Endpoints

Per seed, then paired across arms:

- Primary: `inheritance_delta` = mean over spawns of
  child crystallized at birth minus parent crystallized at spawn.
  This is the original v0.3.0 estimand, retained unchanged; v1.3.0
  does not re-score or replace the v0.3.0 FAIL.
- Secondary: child-minus-parent MSE to target at birth
  (`spawn_mse_delta`; negative is better), final crystallized,
  pairwise state RMS diversity among active bubbles, delayed child
  delta after exactly 6 further updates minus parent crystallized
  at spawn (`child_delta_6`), final D, spawns, max generation.
- Observer: shadow-read diff must be exactly 0.0.

## Hypotheses and bars (both splits must meet the bar)

Statistical family H1-H10. For each, report per-split mean paired
difference, pooled (A+B, n=192) mean, deterministic paired-bootstrap
95% CI (20,000 resamples, bootstrap RNG seed 13130000), and a
one-sided paired sign-flip permutation p-value in the preregistered
direction (20,000 flips, RNG seed 13130001; for non-inferiority,
differences are shifted by the margin before flipping). Holm
correction is applied across H1-H10 pooled p-values. A statistical
hypothesis PASSes only if its bar is met in both splits AND its
Holm-adjusted pooled p < 0.05. H11 is an exact invariant, outside
the Holm family. Exact-copy is an unscored sanity check.

- H1 repair effect: CS inheritance_delta - legacy >= +0.05.
- H2 near-lossless birth: CS inheritance_delta >= -0.05.
- H3 raw consensus: consensus - legacy inheritance_delta >= +0.02.
- H4 raw symmetry: symmetry - legacy inheritance_delta >= +0.02.
- H5 sharpening necessity: CS - consensus_symmetry
  inheritance_delta >= +0.05.
- H6 mutation dose: legacy_mut005 - legacy inheritance_delta
  >= +0.05.
- H7 no final cost: CS - legacy final crystallized >= -0.01
  (non-inferiority margin 0.01).
- H8 homogenization cost: CS - legacy pairwise state RMS
  <= -0.01. (Directional prediction of a cost; a FAIL here means
  no measurable diversity loss at this bar, not a repair failure.)
- H9 delayed recovery: legacy child_delta_6 >= -0.02.
- H10 pin inheritance: cs_pin_inherit - CS child_delta_6 >= +0.005.
- H11 observer shadow diff == 0.0 exactly, write raises.

## Interpretation rules frozen in advance

- If H1/H2 pass but H3/H4 fail and H5 passes, the reading is:
  averaging alone does not repair thresholded inheritance;
  saturation restoration is the active ingredient. MSE results
  decide whether raw averaging nevertheless denoised the child.
- If H1 passes and H8 passes, repair is bought with homogenization;
  both numbers must be reported together.
- Saturation warning: final crystallized and D are near ceiling at
  canonical settings, so H7/H10 are weak tests by construction and
  must be described as such whatever they show.
- Target-leakage warning: consensus uses each bubble's own target
  sign `h_j`, which the dynamics already use (pins, ellipse future
  anchor, gated portal). A PASS therefore shows repair inside this
  target-known toy, not target-free heredity.
- Any FAIL stays in `results_v1.3.0.md`, the README, and the
  append-only negative log. Bars, tau, arms, and seeds do not move
  after scored runs. A bug fix after a scored run requires
  disclosure of the discarded run and rerun on the same frozen
  seeds, following the v0.8.0 precedent.

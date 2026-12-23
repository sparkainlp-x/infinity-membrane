<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.4.0 — Sequential flash auto-crystallization

Frozen 2026-12-23 before implementing flash spawn modes and before
any v1.4.0 scored arm ran. No pilot arm. Jean's direction:
"6/11 fix. Outside box. Use our work. Sequential flash auto
crystallization." The v1.3.0 score (6/11) and its five FAILs stay
exactly as recorded; this version does not re-score, move, or
replace any v1.3.0 bar. It reuses the v1.3.0 near-lossless bar
(delta >= -0.05) unchanged as H1. Fresh paired seeds
A `15110000+i`, B `15120000+i`, i=0..95 (n=96+96), disjoint from
the v1.3.0 blocks (1311xxxx/1312xxxx) and from the 1411xxxx block
reserved in `NEXT_EXPERIMENTS_RANKED.md` for partial crystal
projection. Local only; nothing pushed by this experiment.

Classical toy ONLY. No claim about nature, reproduction, heredity,
brains, consciousness, healing, entrainment, or living systems.
"Flash" is an internal sequential repair cycle in software, never
a visual/screen flash (no display flashing is produced; the
WCAG 2.2 SC 2.3.1 <=3 flashes/second rule is not engaged).
"Auto-crystallization" is a stopping rule on a thresholded array
statistic, not a physical crystallization claim.

## Outside-box reading of the 6/11

v1.3.0 showed one-shot consensus+symmetry+sharpening (CS) halves
the birth deficit (-0.159 -> -0.077) but misses near-lossless
(-0.05), raw averaging hurts thresholded inheritance while helping
MSE, symmetry alone does nothing, and mutation dose is most of
the remaining deficit. The outside-box move is to stop treating
spawn as one shot: give the child a short sequential incubation
of gated repair "flashes" that stops by itself the moment the
child crystallizes (auto-crystallization), and charge the
mechanism honestly for what it spends — flashes used, novelty
(mutation) retained, diversity. A repair that only works by
erasing the mutation is exact copy in disguise; the novelty
guardrail (H4) and the fixed-6 control (H10) exist to catch that.
A sham self-sharpening control (H9) exists to catch the opposite
triviality: that any saturation push, gated consensus or not,
would do the same.

## Frozen mechanism

Canonical dynamics unchanged (v0.2.0/v0.3.0: 4 initial bubbles,
membranes=2, steps=40, fixed ellipse equal thirds total 0.9,
portals=0.30 gated, portal_gain=1.5, calib=3.0, cap=24,
spawn_theta=0.60, spawn_cooldown=6, mutation sd=0.15).
Legacy and CS spawn must remain bit-identical at defaults.

Flash spawn, per spawn event, child excluded from its own
reference (reference computed from active bubbles before the
child is activated, parent included):

1. Base and mutation exactly as CS v1.3.0:
   `A = mean over active j of x_j*h_j`;
   `A_sym = 0.5*(A + fliplr(A))`;
   `base = h_c * tanh(flipud(A_sym)/0.35)`, `h_c = flipud(h_parent)`;
   child `x_c = base + 0.15*N(0,1)` on the existing spawn RNG
   stream. Raw pre-flash delta is recorded (it is the CS estimand).
2. Flash reference (gated, formal-spec gate eps=0: aligned passes,
   misaligned/borderline passes 0):
   `A_g = max(A, 0)` per site; symmetry-average `A_g`;
   `R = h_c * tanh(flipud(A_g_sym)/0.35)`. R is frozen for the
   whole incubation.
3. One flash cycle: `x_c <- (1-lambda)*x_c + lambda*R`,
   lambda=0.35 fixed here (partial projection, not full
   averaging; not tuned on v1.4.0 outcomes).
4. Auto-crystallization stopping: check child crystallized
   (fraction |x_c-h_c|<0.20) before the first flash and after
   each flash; stop as soon as it reaches
   `parent_cryst - 0.02`; at most Kmax=6 flashes (the
   spawn_cooldown / child_delta_6 horizon scale). A child that
   never reaches the threshold is released anyway after 6 flashes
   and counted as an auto failure — never discarded, never
   re-rolled. Flashes used and success are endpoints, not hidden
   compute.
5. Release delta (`inheritance_delta`) is child crystallized at
   release minus parent crystallized at spawn. It is a different,
   incubation-inclusive estimand from the v1.3.0 birth delta;
   both raw and release deltas are reported side by side so the
   incubation cannot silently redefine "birth".

Arms, same paired seeds within each split:
`legacy`, `cs` (v1.3.0 one-shot), `flash_auto` (primary),
`flash_fixed6` (always 6 flashes, no auto stop),
`flash1` (exactly 1 flash), `flash_open` (reference from
`A` ungated, misaligned sites pass negative amplitude),
`flash_no_symmetry` (no mirror average of `A_g`),
`flash_no_sharpen` (`R = h_c*flipud(A_g_sym)`, no tanh),
`flash_sham` (reference from the child itself each cycle:
`R = h_c*tanh(sym(x_c*h_c)/0.35)`, no consensus, no gate;
same lambda, same auto stop). All flash arms share lambda,
Kmax, threshold, mutation, and RNG stream position.

## Endpoints

Per seed, paired across arms: release `inheritance_delta`, raw
pre-flash delta, `spawn_mse_delta`, novelty RMS
`sqrt(mean((x_c_release - base)^2))` (CS/legacy novelty is the
mutation RMS, ~0.15; retention = novelty/0.15), mean flashes
used, auto success fraction, final crystallized, pairwise state
RMS, child_delta_6, spawns, max generation. Observer shadow
diff exactly 0.0.

## Hypotheses and bars (both splits; Holm family H1-H10)

Paired bootstrap 95% CI (20,000 resamples, RNG 15130000) and
one-sided sign-flip p (20,000 flips, RNG 15130001), Holm across
H1-H10 pooled. PASS = bar met in both splits AND Holm p<0.05.
H11 exact invariant outside the family. Secondary arms
(flash1, flash_no_symmetry, flash_no_sharpen) are reported
unscored; no bar is set for them here and none may be invented
after the run.

- H1 near-lossless release (v1.3.0 H2 bar, unmoved):
  flash_auto inheritance_delta >= -0.05.
- H2 sequential gain over one-shot:
  flash_auto - cs inheritance_delta >= +0.02.
- H3 auto-crystallization actually triggers:
  flash_auto success fraction >= 0.80.
- H4 novelty guardrail (not exact copy in disguise):
  flash_auto novelty RMS >= 0.075 (retention >= 0.50).
- H5 flash economy: flash_auto mean flashes <= 3.
- H6 no final cost: flash_auto - legacy final crystallized
  >= -0.01 (non-inferiority margin 0.01).
- H7 diversity guardrail: flash_auto - legacy pairwise state
  RMS >= -0.01 (diversity loss bounded; direction is a
  guardrail, opposite sign convention to v1.3.0 H8, stated here).
- H8 gate matters: flash_auto - flash_open inheritance_delta
  >= +0.005.
- H9 consensus matters beyond self-saturation:
  flash_auto - flash_sham inheritance_delta >= +0.01.
- H10 auto stop buys novelty vs fixed incubation:
  flash_auto - flash_fixed6 novelty RMS >= +0.02.
- H11 observer shadow diff == 0.0 exactly, write raises.

## Interpretation rules frozen in advance

- H1/H2 pass with H4/H7 pass: sequential gated flashes repair
  inheritance at bounded novelty/diversity cost, inside this
  target-known toy (reference uses target signs `h_j` the
  dynamics already use — leakage warning from v1.3.0 stands).
- H1 pass but H4 fail: repair is mutation erasure; report as
  such, do not call it inheritance repair.
- H9 fail: self-sharpening does the work; gated consensus adds
  nothing at this bar — the "flash" is saturation, not help.
- H8 fail: the gate is decorative at spawn; misaligned sites are
  too rare/small to matter here.
- H3 fail with H1 pass: mean delta is carried by partial repair,
  not by auto-crystallization triggering; say so.
- Saturation warning: final crystallized/D near ceiling; H6 is a
  weak non-inferiority test by construction.
- Any FAIL stays in results, README, and the append-only
  negative log. Bars, lambda, Kmax, threshold, arms, seeds do
  not move after scored runs. A bug fix after a scored run
  requires disclosure and rerun on the same frozen seeds.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.8.0 — Interval (phonetic) binaural sync: rotation number / frequency ratio / music interval, diversity + gate fix

Frozen 2026-12-23 before implementing v1.8.0 mechanisms and before
any v1.8.0 scored arm ran. No pilot arm. Jean's direction:
"Make intervalle phonotic binaural to fix", after the syntonate
post: "math calls it a rotation number. physics calls it a
frequency ratio. music calls it an interval. the coherence field
calls it a place." (3:2 figure). "Phonotic" is read as phonetic:
intervals carry spoken/solfege names (do, fa, sol) and cents.
Prior scores stay exactly as recorded (v1.3.0 6/11, v1.4.0 9/11,
v1.5.0 8/13, v1.6.0 8/12, v1.7.0 9/13, FAILs kept); this version
re-scores nothing and moves no prior bar. It reuses unmoved: the
near-lossless bar (delta >= -0.05), the diversity guardrail
(pairwise vs legacy >= -0.02), the v1.5.0 dispersion bar
(<= -0.005), symmetry bar (<= -0.01), phase bar (<= -0.005), and
gate bar (>= +0.002). Fresh paired seeds A `19110000+i`,
B `19120000+i`, i=0..95 (n=96+96), disjoint from all prior splits
(1311xxxx-1812xxxx; 1411xxxx reserved). Local only; nothing
pushed by this experiment (push approval was declined twice;
Jean's explicit Push + approval card required).

Classical toy ONLY. No claim about nature, quantum mechanics,
entanglement, brains, hearing perception, consciousness, healing,
entrainment, or living systems. A frequency ratio is arithmetic;
a music interval is a name for that ratio; a rotation number is a
phase-advance ratio in simulated oscillators. The binaural part is
signal arithmetic on synthetic tones (difference frequency of two
carriers), never a perception or entrainment claim. "Place" /
coherence field is metaphor only. Synchronization is a statistic
of simulated arrays.

## Why this version (the two v1.5.0 FAILs it tries to fix)

v1.5.0 global sync coupling (kappa=0.10 toward one global gated
consensus + symmetry correction 0.5) scored 8/13 with, among
others: H10 diversity FAIL (-0.035 vs legacy, guardrail -0.02 —
sync homogenizes) and H8 gate FAIL (gated vs open -0.0001 — the
gate `abar > 0` almost never binds at saturation, so it is
decorative), plus H4 dispersion FAIL (+0.0017, corrections fight)
and H7 phase FAIL (visibility saturated). v1.8.0 tests two
structural fixes, both frozen here:

1. **Interval-class sync instead of global sync.** Bubbles are
   partitioned into 4 interval classes by slot (unison 1:1,
   fourth 4:3, fifth 3:2, octave 2:1 — phonetic names do/fa/sol/
   do'). Each bubble is pulled toward its *class* consensus only,
   so between-class differences are not averaged away. Prediction:
   diversity cost vs legacy returns inside the unmoved -0.02
   guardrail and beats global sync by >= +0.01, without buying
   diversity by collapse (crystallized non-inferior to global).
2. **A gate that binds.** The formal-spec gate gets a borderline
   band: class consensus `abar_c <= eps` (eps = 0.30, frozen)
   passes 0 (named borderline/misaligned, never guessed). At
   saturation abar is usually ~0.8, so eps=0.30 should bind on a
   minority of class-sites — enough that gated vs open can differ
   (H6, bar unmoved +0.002) and the pass fraction is strictly
   inside (0.05, 0.95) (H11). If H6 still FAILs, the gate is
   decorative at this site too and that is reported, not hidden.

Attribution: a sham arm rotates class assignment by one slot
(different partition, same class sizes); if true interval classes
preserve no more diversity than sham, the interval structure is
decorative and only locality matters (H7).

## Frozen mechanism

Canonical dynamics unchanged (V03_CANONICAL: membranes=2, fixed
ellipse equal thirds total 0.9, portals=0.30 gated,
portal_gain=1.5, calib=3.0, cap=24, spawn_theta=0.60,
spawn_cooldown=6, mutation sd=0.15, steps=40). All new
parameters default off; legacy/gentle/global arms must remain
bit-identical at defaults. No RNG is consumed by any new
mechanism.

New parameters in `infinity.run` (defaults = off / gated):

1. `interval_sync_kappa` k >= 0, default 0.0;
   `interval_gate_eps` eps in [-1, 1], default 0.30;
   `interval_gated` bool, default True;
   `interval_classes` int in [2, 8], default 4;
   `interval_sham` bool, default False.
   Order per step: update -> symmetry correction -> global sync
   (v1.5.0, if on) -> interval sync. Interval sync: class of
   slot b is `b % interval_classes` (sham: `(b+1) %
   interval_classes`). Per class c with active bubbles, per
   membrane/site: aligned amplitude `a_b = x_b*h_b`, class
   consensus `abar_c = mean over active class bubbles of a_b`.
   Correction `x_b <- x_b + k*h_b*(abar_c - a_b)` for active
   bubbles, applied only where `abar_c > eps` when gated,
   everywhere when not. Inactive bubbles never corrected.
2. Read-only metrics (no dynamics effect):
   `interval_gate_pass_frac` = fraction of class-site-steps
   (classes with >= 1 active bubble) where `abar_c > eps`,
   accumulated over the run; 0.0 when interval sync is off.
   `interval_sync_steps` = steps where interval sync ran.

New module `interval_binaural.py` (signal arithmetic only):

- `INTERVALS`: phonetic table — unison 1/1 do, minor third 6/5,
  major third 5/4 mi, fourth 4/3 fa, fifth 3/2 sol, octave 2/1
  do' — with cents = 1200*log2(ratio) and rotation number
  rho = ratio mod 1 (phase turns per drive turn, fractional part).
- `binaural_interval(base_hz=100, ratio=3/2)`: left carrier
  base, right carrier base*ratio, difference (beat) frequency
  |fR - fL|; channel frequencies recovered by FFT peak per
  channel; recovered ratio reported. Unison ratio 1 gives beat 0.
- `rotation_locking(ratio=3/2, coupling=...)`: follower phase
  oscillator with natural frequency detuned from ratio*drive,
  harmonic coupling sin(2*theta_drive - 3*theta_follower) for
  3:2 (general p:q from the ratio fraction); measured rotation
  number = follower phase advance / drive phase advance over the
  second half. Uncoupled control reported.
- `validate_interval_config(cfg)` reuses the binaural safety
  validator: entrainment/medical/healing/consciousness/
  stimulation claims, volume > -12 dBFS, flash > 3 Hz rejected.

Arms, same paired seeds within each split (flash arms use
v1.4.0 lambda=0.35, Kmax=6, margin=0.02, auto stop):
`legacy`, `gentle` (flash_no_sharpen, control),
`global_sync` (gentle + sync_kappa=0.10 gated +
symmetry_correction=0.5; the v1.5.0 primary, comparator),
`primary` (gentle + interval_sync_kappa=0.10 gated eps=0.30 +
symmetry_correction=0.5),
`primary_open` (primary with interval_gated=False),
`sham_classes` (primary with interval_sham=True),
`interval_only` (gentle + interval sync, no symmetry
correction; unscored).

## Endpoints

Per seed, paired across arms: inheritance_delta,
spawn_novelty_rms, crystallized, cryst_dispersion,
symmetry_error, phase_spread, pairwise_state_rms,
interval_gate_pass_frac, bubbles_final, spawns. Observer shadow
diff exactly 0.0. Interval/binaural exact checks (cents, beat,
rotation locking). Calibrator verdicts on frozen / moved-bar /
acceptance-claim / observer-diff submissions.

## Hypotheses and bars (both splits; Holm family H1-H10)

Paired bootstrap 95% CI (20,000 resamples, RNG 19130000) and
one-sided sign-flip p (20,000 flips, RNG 19130001), Holm across
H1-H10 pooled. PASS = bar met in both splits AND Holm p<0.05.
H11-H13 exact invariants outside the family. Secondary arm
(interval_only) reported unscored; no bar invented after the run.

- H1 near-lossless gentle release (bar unmoved):
  primary inheritance_delta >= -0.05.
- H2 novelty guardrail: primary spawn_novelty_rms >= 0.12.
- H3 diversity guardrail (bar unmoved):
  primary - legacy pairwise_state_rms >= -0.02.
- H4 diversity repair vs global sync:
  primary - global_sync pairwise_state_rms >= +0.01.
- H5 crystallization synchronization (dispersion, v1.5.0 bar
  unmoved): primary - gentle cryst_dispersion <= -0.005.
- H6 gate matters in interval sync (bar unmoved):
  primary - primary_open crystallized >= +0.002.
- H7 interval structure attribution:
  primary - sham_classes pairwise_state_rms >= +0.005.
- H8 symmetry correction works (bar unmoved):
  primary - gentle symmetry_error <= -0.01.
- H9 phase synchronization (bar unmoved):
  primary - gentle phase_spread <= -0.005 rad.
- H10 no collapse purchase (non-inferiority):
  primary - global_sync crystallized >= -0.002.
- H11 observer + binding gate: observer shadow diff == 0.0
  exactly, write raises; primary interval_gate_pass_frac mean
  strictly inside (0.05, 0.95) in both splits (gate binds but
  does not block everything).
- H12 interval/binaural exactness: fifth cents = 701.955
  (1200*log2(3/2), tol 0.01); binaural fifth recovered ratio
  1.5 +/- 0.01 and beat 50 +/- 1 Hz at base 100 Hz; unison beat
  exactly 0; rotation locking measured ratio 1.5 +/- 0.02 coupled
  and outside that band uncoupled (detuned control).
- H13 calibrator discipline: accepts frozen submission;
  rejects moved bar, acceptance claim, and observer_diff != 0,
  each with a named reason.

## Interpretation rules frozen in advance

- H3+H4+H10 pass: interval-class locality repairs the v1.5.0
  diversity breach without collapse, inside this target-known
  toy (consensus uses target signs `h_b` the dynamics already
  use — leakage warning stands; zero external observations).
- H7 fail with H4 pass: locality, not interval structure, is the
  active ingredient; the phonetic classes are a naming scheme.
- H6 fail: even a binding eps=0.30 gate does not buy
  crystallized at saturation; gate decorative at this site too.
  H11 pass-frac outside (0.05, 0.95) means eps was mis-set for
  this regime; reported, not retuned in this version.
- H5/H9 fail: dispersion/phase sync still not bought by
  class-local coupling (v1.5.0 reading stands: corrections fight
  / visibility ceiling).
- Beat/rotation numbers are arithmetic identities of synthetic
  signals and simulated phases; never evidence about hearing,
  brains, or nature. 3:2 is a ratio, not a place.
- Any FAIL stays in results, README, and the append-only
  negative log. Bars, kappa, eps, classes, arms, seeds do not
  move after scored runs. A bug fix after a scored run requires
  disclosure and rerun on the same frozen seeds.

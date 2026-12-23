<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.5.0 — Crystallization synchronization, spooky symmetry correction, observer + calibration

Frozen 2026-12-23 before implementing v1.5.0 mechanisms and before
any v1.5.0 scored arm ran. No pilot arm. Jean's direction:
"Crystallization synchronization spooky symetrie correction
observer + calibration." Prior scores stay exactly as recorded
(v1.3.0 6/11, v1.4.0 9/11, FAILs kept); this version re-scores
nothing and moves no prior bar. It reuses the near-lossless bar
(delta >= -0.05) unchanged as H1. Fresh paired seeds
A `16110000+i`, B `16120000+i`, i=0..95 (n=96+96), disjoint from
1311xxxx/1312xxxx (v1.3.0), 1411xxxx (reserved, partial crystal
projection), and 1511xxxx/1512xxxx (v1.4.0). Local only; nothing
pushed by this experiment.

Classical toy ONLY. No claim about nature, quantum mechanics,
entanglement, brains, consciousness, healing, entrainment, or
living systems. "Spooky" is a metaphor label for correlated
classical phases in one shared simulation; the proper CHSH
statistic is scored against its classical ceiling S <= 2 and
can never evidence nonlocality here (all outcomes derive from
the same classical phase pair, local hidden variable by
construction). The paste wave correlator S_wave is reported
unscored, as in v0.4.0. "Flash" is an internal software repair
cycle, never a visual/screen flash. "Synchronization" is a
statistic of simulated arrays, not a physical claim.

## Why this version (from v1.4.0, unscored there)

v1.4.0's unscored no-sharpen flash was the gentlest repair
(delta -0.028, novelty retention 94%, success 0.80) while
attribution FAILs showed gated consensus adds nothing over sham
self-saturation at spawn. v1.5.0 makes no-sharpen flash the
primary spawn and asks whether two *dynamics-level* corrections
— crystallization synchronization coupling between bubbles and
partial symmetry correction — synchronize crystallization
(phase, dispersion, crossing-time lag) at bounded
novelty/diversity cost, under observer and calibrator discipline.
It does not re-litigate H8/H9 of v1.4.0; H8 here tests the gate
in the sync coupling, a different site, and may FAIL again.

## Frozen mechanism

Canonical dynamics unchanged (V03_CANONICAL: membranes=2, fixed
ellipse equal thirds total 0.9, portals=0.30 gated,
portal_gain=1.5, calib=3.0, cap=24, spawn_theta=0.60,
spawn_cooldown=6, mutation sd=0.15, steps=40). All new
parameters default off; legacy/CS/flash arms must remain
bit-identical at defaults.

New parameters in `infinity.run` (defaults = off / gated):

1. `symmetry_correction` s in [0,1], default 0.0. After each
   dynamics update, before sync coupling:
   `x <- (1-s)*x + s*0.5*(x + fliplr(x))` (partial projection;
   s=1 is the v0.5.0 hard projection). Primary s=0.5.
2. `sync_kappa` k >= 0, default 0.0, and `sync_gated` bool,
   default True. After symmetry correction, per membrane/site:
   aligned amplitude `a_b = x_b*h_b`; consensus
   `abar = mean over active bubbles of a_b`. Correction for
   active bubbles: `x_b <- x_b + k*h_b*(abar - a_b)`, applied
   only where the formal-spec gate passes the consensus
   (`abar > 0`; misaligned/borderline consensus passes 0) when
   `sync_gated`, everywhere when not. Primary k=0.10 gated.
   Inactive bubbles are never corrected. No RNG is consumed.
3. Read-only metrics added for every run (no dynamics effect):
   `cryst_dispersion` = std over active bubbles of final
   per-bubble crystallized; `phase_visibility` V and
   `phase_spread` = sqrt(-2 ln max(V,1e-12)) from final
   order-parameter phases (checks_8_9 definition);
   `sync_lag_spread` = max-min first-crossing step of
   crystallized >= 0.60 over the initial bubbles only, censored
   at `steps` if a bubble never crosses (censoring counted in
   `sync_censored`); `mean_crossing_time` likewise.

Calibrator (`calibrator.py`, new): `validate_calibration(frozen,
submitted)` returns `(ok, reasons)` with named rejections. It
rejects: any moved bar (value or direction differs from frozen,
missing or extra hypothesis), non-finite bar/observed,
`observer_diff != 0.0`, and acceptance-claim fields
(`country_acceptance`, `partner`, `funding`, `forecast`, `roi`)
present with a truthy value. It accepts an exact frozen-bar
submission with observer_diff exactly 0.0 and no acceptance
claims. The calibrator never edits bars; correction is a new
preregistration, not a moved bar.

Arms, same paired seeds within each split (all flash arms use
v1.4.0 lambda=0.35, Kmax=6, margin=0.02, auto stop):
`legacy`, `gentle` (flash_no_sharpen, control),
`primary` (gentle + sync_kappa=0.10 gated +
symmetry_correction=0.5), `sync_only` (gentle + sync),
`symcorr_only` (gentle + symmetry correction),
`primary_open` (primary with sync_gated=False),
`flash_auto` (v1.4.0 sharpened comparator).

## Endpoints

Per seed, paired across arms: inheritance_delta (release),
raw_inheritance_delta, spawn_novelty_rms, flashes_used,
flash_success_frac, crystallized, symmetry_error,
cryst_dispersion, phase_visibility, phase_spread,
sync_lag_spread, mean_crossing_time, pairwise_state_rms,
spawns. Per split/arm: proper CHSH S and unscored S_wave from
final bubble phase pairs pooled over seeds. Observer shadow
diff exactly 0.0. Calibrator verdicts on frozen / moved-bar /
acceptance-claim / observer-diff submissions.

## Hypotheses and bars (both splits; Holm family H1-H10)

Paired bootstrap 95% CI (20,000 resamples, RNG 16130000) and
one-sided sign-flip p (20,000 flips, RNG 16130001), Holm across
H1-H10 pooled. PASS = bar met in both splits AND Holm p<0.05.
H11-H13 exact invariants outside the family. Secondary arms
(sync_only, symcorr_only) reported unscored; no bar invented
after the run.

- H1 near-lossless gentle release (bar unmoved):
  primary inheritance_delta >= -0.05.
- H2 novelty guardrail: primary spawn_novelty_rms >= 0.12
  (retention >= 0.80 of mutation RMS 0.15).
- H3 auto-crystallization triggers:
  primary flash_success_frac >= 0.70.
- H4 crystallization synchronization (dispersion):
  primary - gentle cryst_dispersion <= -0.005.
- H5 synchronization lag: primary - gentle sync_lag_spread
  <= -0.5 steps.
- H6 symmetry correction works:
  primary - gentle symmetry_error <= -0.01.
- H7 phase synchronization:
  primary - gentle phase_spread <= -0.005 rad.
- H8 gate matters in sync coupling:
  primary - primary_open crystallized >= +0.002.
- H9 gentle frontier vs sharpened:
  primary - flash_auto spawn_novelty_rms >= +0.02.
- H10 diversity guardrail: primary - legacy pairwise_state_rms
  >= -0.02 (sync coupling homogenizes by construction; margin
  stated here, wider than v1.4.0 H7, not moved after).
- H11 observer shadow diff == 0.0 exactly, write raises.
- H12 spooky ceiling: proper CHSH S <= 2 + 1e-9 in every
  arm/split. S_wave reported unscored; S_wave > 2, if seen,
  proves nothing nonlocal (cosine correlator flaw, v0.4.0).
- H13 calibrator discipline: accepts frozen submission;
  rejects moved bar, acceptance claim, and observer_diff != 0,
  each with a named reason.

## Interpretation rules frozen in advance

- H4/H5/H7 pass with H2/H10 pass: sync coupling + symmetry
  correction synchronize crystallization at bounded cost,
  inside this target-known toy (consensus uses target signs
  `h_b` the dynamics already use — leakage warning stands).
- H7 fail with visibility saturated near 1.000: phase sync was
  already at ceiling from the shared target (common cause,
  v0.4.0); dispersion/lag are the informative sync endpoints.
- H8 fail: the gate is decorative in sync coupling too;
  misaligned consensus sites are too rare/small to matter.
- H1/H3 fail: gentle no-sharpen repair does not survive the
  added corrections at these bars; sharpening remains the
  active ingredient (v1.4.0 reading stands).
- H10 fail: synchronization is homogenization in disguise;
  report as such.
- CHSH S at/near 2.000 is saturation of a classical ceiling,
  never evidence of entanglement or spooky action.
- Any FAIL stays in results, README, and the append-only
  negative log. Bars, kappa, s, arms, seeds do not move after
  scored runs. A bug fix after a scored run requires
  disclosure and rerun on the same frozen seeds.

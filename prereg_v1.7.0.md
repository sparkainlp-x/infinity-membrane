<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.7.0 — Wormhole-inside observer + calibration + scheduled age-protected suppression

Frozen 2026-12-23 before implementing v1.7.0 mechanisms and
before any v1.7.0 scored arm ran. No pilot arm. Jean's
direction: "Warn hole inside for observer and calibration
make plan for schedule suppression" (wormhole inside for
observer and calibration; plan for scheduled suppression).
Plan: `SUPPRESSION_SCHEDULE_PLAN.md`, written with this
prereg. Prior scores stay exactly as recorded (v1.3.0 6/11,
v1.4.0 9/11, v1.5.0 8/13, v1.6.0 8/12, FAILs kept); this
version re-scores nothing and moves no prior bar. It reuses
unchanged: mass guardrail (primary - gentle cryst_mass
>= -0.25), diversity guardrail (pairwise_state_rms
>= legacy - 0.02), novelty guardrail (>= 0.12), inheritance
guardrail (delta >= -0.05). Fresh paired seeds
A `18110000+i`, B `18120000+i`, i=0..95 (n=96+96), disjoint
from all prior splits (1311/1312, 1411 reserved, 1511/1512,
1611/1612, 1711/1712 x10^4). Local only; nothing pushed by
this experiment (push is Jean's word).

Classical toy ONLY. No claim about nature, universes,
wormholes, spacetime, brains, consciousness, healing, or
living systems. "Wormhole" labels the portal coupling mask;
"observer inside" labels sampling only portal-mask sites;
"suppression" labels a deactivation rule inside a
simulation, never a claim about people or groups.

## Why this version (from v1.6.0 FAILs)

v1.6.0 bottom-quartile suppression at t=12/24/36, frac 0.25:
survivor mean -0.0026 (H1 FAIL), floor -0.0144 (H3 FAIL),
diversity -0.0463 (H4 FAIL). Named causes: last event t=36
rebirths immature children before the t=40 measurement;
young children carry novelty/diversity and rank lowest;
frac 0.25 removes 15+ bubbles. v1.7.0 tests the scheduled
repair as a plan, not a search: events t=12 and t=24 only
(16-step maturation), frac 0.125, age protection min_age=12
(children younger than 12 steps are never eligible). The
wormhole-inside observer and schedule calibration are the
audit layer: interior portal-site statistics, read-only,
no feedback into dynamics or into suppression decisions.

## Frozen mechanisms

Canonical dynamics unchanged (V03_CANONICAL: membranes=2,
fixed ellipse equal thirds total 0.9, portals=0.30 gated,
portal_gain=1.5, calib=3.0, cap=24, spawn_theta=0.60,
spawn_cooldown=6, mutation sd=0.15, steps=40). Spawn is the
gentle primary (flash_no_sharpen, lambda=0.35, Kmax=6,
margin=0.02, auto stop) in every arm except legacy. Relink
is legacy mean in every arm (v1.6.0 relink-best was
decorative, H7 FAIL; it is not re-tested here). All new
parameters default off; every prior arm must remain
bit-identical at defaults. No new RNG stream is consumed.

New parameters in `infinity.run` (defaults = off):

1. Scheduled suppression: `suppress_times` tuple of ints or
   None (default None = legacy interval behaviour unchanged);
   when given, suppression events occur exactly at those
   steps (sorted, unique, 0 <= t < steps, else ValueError),
   using `suppress_frac` and the v1.6.0 population floor
   (never below ceil(n_active/2) active, never when
   n_active < 4). `suppress_min_age` int >= 0, default 0
   (no protection, v1.6.0 behaviour). Age of a bubble at
   step t is t - born_at; initial bubbles born_at = -12;
   a child born_at = its spawn step. Only active bubbles
   with age >= suppress_min_age are eligible; ranking among
   eligible is lowest crystallized (ties: lower index less
   efficient); count suppressed is
   min(floor(suppress_frac * n_active), n_eligible,
   n_active - ceil(n_active/2)). Read-only counters:
   `suppressed_total`, `suppress_events` (v1.6.0),
   `suppressed_young_protected` (inefficient-ranked bubbles
   skipped because of age protection, summed over events:
   count of active bubbles with age < min_age whose
   crystallized rank is within the bottom
   floor(suppress_frac*n_active) of all active).
   Primary schedule: times (12, 24), frac 0.125, min_age 12.
2. Wormhole-inside observer: `wormhole_observer` bool,
   default False; `wormhole_observer_hook` callable or None.
   When enabled, after each update the hook (if given) is
   called with (t, view) where view is a read-only copy of
   x[active] with non-portal sites zeroed (portal mask shape
   (M,N,N) broadcast over active bubbles); return ignored;
   exceptions isolated and counted in
   `wormhole_observer_errors`; dynamics never branch on the
   hook, its timing, or its errors. Read-only interior
   statistics accumulated when enabled (no dynamics effect):
   `wormhole_steps` (steps sampled),
   `wormhole_portal_cryst` (mean over steps of crystallized
   fraction at portal sites of active bubbles),
   `wormhole_portal_aligned` (mean over steps of aligned
   amplitude x*h at portal sites), `wormhole_coverage`
   (portal site fraction of the mask). When disabled these
   are 0 / 0.0 and no hook is called.
3. Schedule calibration in `calibrator.py`:
   `validate_suppression_schedule(frozen, submitted)` where
   each is a dict with times (list of ints), frac, min_age,
   steps, observer_diff, optional acceptance fields.
   Accepts only exact frozen times/frac/min_age, a
   maturation window steps - max(times) >= 12 in the
   submitted schedule, observer_diff == 0.0, and no
   acceptance claim; rejections are named
   (moved_event_time, moved_frac, removed_age_protection /
   moved_min_age, late_last_event, observer_diff_nonzero,
   acceptance_claim:<field>, wrong_type / non_finite).

Arms, same paired seeds within each split:
`legacy` (legacy spawn, no suppression),
`gentle` (gentle spawn control, no suppression),
`primary` (gentle + scheduled (12,24), frac 0.125, min_age 12),
`no_age` (gentle + scheduled (12,24), frac 0.125, min_age 0),
`late` (gentle + scheduled (12,24,36), frac 0.125, min_age 12),
`v16_schedule` (gentle + interval 12 start 12, frac 0.25,
min_age 0 — v1.6.0 suppression without relink, attribution),
`primary_wormhole` (primary + wormhole_observer enabled with
a recording hook; must be bit-identical to primary).
Secondary arms (v16_schedule) reported unscored except where
a hypothesis names it; no bar invented after the run.

## Endpoints

Per seed, paired across arms: crystallized, cryst_mass,
cryst_min_bubble, cryst_dispersion, pairwise_state_rms,
inheritance_delta, spawn_novelty_rms, efficiency,
active_steps, bubbles_final, spawns, suppressed_total,
suppress_events, suppressed_young_protected. Wormhole
observer shadow diff exactly 0.0 (primary vs
primary_wormhole, and vs throwing / mutation-attempting
hooks). Calibration verdicts on frozen / moved-time /
removed-age-protection / late-event / observer-diff /
acceptance submissions. Interior-statistic identity:
wormhole_portal_cryst from the observer channel equals a
direct recomputation on the same run's recorded views
within 1e-12 (checked in tests, reported in run).

## Hypotheses and bars (both splits; Holm family H1-H10)

Paired bootstrap 95% CI (20,000 resamples, RNG 18130000) and
one-sided sign-flip p (20,000 flips, RNG 18130001), Holm
across H1-H10 pooled. PASS = bar met in both splits AND
Holm p<0.05. H11-H13 exact invariants outside the family.

- H1 survivor mean improves: primary - gentle crystallized
  >= +0.002 (bar unmoved from v1.6.0 H1; never read without
  H2/H4/H5/H6).
- H2 anti-gaming mass guardrail: primary - gentle
  cryst_mass >= -0.25 (unmoved).
- H3 floor rises: primary - gentle cryst_min_bubble
  >= +0.01 (bar unmoved from v1.6.0 H3).
- H4 diversity guardrail: primary - legacy
  pairwise_state_rms >= -0.02 (unmoved).
- H5 novelty guardrail: primary spawn_novelty_rms >= 0.12
  (unmoved).
- H6 inheritance guardrail: primary inheritance_delta
  >= -0.05 (unmoved).
- H7 age protection preserves diversity: primary - no_age
  pairwise_state_rms >= +0.01.
- H8 earlier last event matures the floor: primary - late
  cryst_min_bubble >= +0.005.
- H9 efficiency: primary - gentle efficiency >= +0.001
  (bar unmoved from v1.6.0 H9; read with H2).
- H10 population recovers and schedule fired: primary -
  gentle bubbles_final >= -1.0 AND primary
  suppressed_total >= 2.0 in both splits (else FAIL
  regardless of contrast).
- H11 wormhole observer diff == 0.0 exactly: primary vs
  primary_wormhole crystallized and trajectory bit-identical;
  throwing hook and mutation-attempting hook also diff 0.0,
  errors counted, write to view raises.
- H12 calibration discipline: schedule validator accepts
  frozen schedule; rejects moved event time, removed age
  protection, late last event, observer_diff != 0, and
  acceptance claim, each with a named reason; frozen-bar
  calibrator (v1.5.0) still accepts frozen / rejects moved.
- H13 interior statistic identity: wormhole_portal_cryst
  and wormhole_coverage finite, coverage in (0,1), and
  channel statistic equals direct recomputation from
  recorded views within 1e-12.

## Interpretation rules frozen in advance

- H1/H3 pass with H2/H4/H5/H6 pass: the scheduled,
  age-protected plan repairs v1.6.0's failure inside this
  target-known toy at bounded cost. Still selection-assisted;
  never a claim about any physical or social system.
- H1/H3 fail again: scheduled suppression does not buy mean
  or floor even with maturation and age protection;
  suppression line closes unless heterogeneity is introduced.
- H4 fail: age protection insufficient; pruning still
  homogenizes. H7 localizes whether age protection helped
  at all vs no_age. H8 fail: maturation window is not the
  floor mechanism.
- H11/H12/H13 are invariants, not effects: any failure is a
  bug or a discipline breach, fixed with disclosure and
  rerun on the same frozen seeds, never by moving a bar.
- Observer statistics never trigger or cancel suppression
  in this run; adaptive scheduling is a separate future
  preregistration and would break no-feedback by design.
- Leakage/ceiling warnings stand: ranking uses crystallized
  fraction against target signs `h` the dynamics already
  use; saturation near 0.90 compresses all contrasts; zero
  external observations.
- Any FAIL stays in results, README, and the append-only
  negative log. Bars, schedule, frac, min_age, arms, seeds
  do not move after scored runs.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.6.0 — Inefficient-bubble suppression + relink to best partners

Frozen 2026-12-23 before implementing v1.6.0 mechanisms and before
any v1.6.0 scored arm ran. No pilot arm. Jean's direction: "If we
add: bubbles not efficiently + suppression to relink best." Prior
scores stay exactly as recorded (v1.3.0 6/11, v1.4.0 9/11,
v1.5.0 8/13, FAILs kept); this version re-scores nothing and moves
no prior bar. It reuses unchanged: near-lossless inheritance bar
(delta >= -0.05), novelty guardrail (>= 0.12), diversity guardrail
(pairwise_state_rms >= legacy - 0.02). Fresh paired seeds
A `17110000+i`, B `17120000+i`, i=0..95 (n=96+96), disjoint from
1311xxxx/1312xxxx (v1.3.0), 1411xxxx (reserved), 1511xxxx/1512xxxx
(v1.4.0), 1611xxxx/1612xxxx (v1.5.0). Local only; nothing pushed
by this experiment (previous push declined; push is Jean's word).

Classical toy ONLY. No claim about nature, universes, wormholes,
brains, consciousness, healing, or living systems. "Bubble",
"suppression", "relink", "efficient" are labels for arrays, a
deactivation rule, a coupling-weight rule, and a crystallized
fraction statistic. Suppression here is population management
inside a simulation, never a claim about people or groups.

## Why this version (from v1.5.0, unscored there)

v1.5.0 synchronization homogenized (diversity -0.035, H10 FAIL)
and its gate was decorative (H8 FAIL); sync-only improved
dispersion while symmetry correction worsened it. Jean's v1.6.0
question is the complementary population move: instead of pulling
every bubble toward consensus, detect the inefficient bubbles,
suppress them (freeing slots that self-recreation refills from
crystallized parents), and relink portal coupling toward the best
partners. The obvious gaming risk is frozen against in advance:
deleting low scorers raises the survivor mean by selection alone,
so the mean is never scored without (a) a total crystallized-mass
guardrail, (b) a diversity guardrail, (c) a novelty guardrail,
and (d) sham-relink and suppress-only / relink-only attribution
arms. Young children carry the inheritance deficit, so suppression
may preferentially remove novelty; that cost is measured, not
assumed away.

## Frozen mechanism

Canonical dynamics unchanged (V03_CANONICAL: membranes=2, fixed
ellipse equal thirds total 0.9, portals=0.30 gated,
portal_gain=1.5, calib=3.0, cap=24, spawn_theta=0.60,
spawn_cooldown=6, mutation sd=0.15, steps=40). Spawn is the
v1.5.0 gentle primary (flash_no_sharpen, lambda=0.35, Kmax=6,
margin=0.02, auto stop) in every arm except legacy. All new
parameters default off; every prior arm must remain bit-identical
at defaults. No new RNG stream is consumed by either mechanism.

New parameters in `infinity.run` (defaults = off / gated):

1. Suppression: `suppress_interval` int >= 0, default 0 (off);
   `suppress_frac` in [0, 0.5], default 0.25;
   `suppress_start` int >= 0, default 12. At the start of steps
   t = suppress_start, suppress_start+suppress_interval, ... while
   t < steps: rank active bubbles by current crystallized fraction
   (ties: lower index ranked less efficient); suppress
   (deactivate) the bottom `floor(suppress_frac * n_active)`
   bubbles, never leaving fewer than `ceil(n_active/2)` active and
   never suppressing when n_active < 4. Suppressed slots are free
   for self-recreation exactly like never-born slots. Primary:
   interval=12, frac=0.25, start=12 (events at t=12, 24, 36).
   Read-only counters: `suppressed_total`, `suppress_events`.
2. Relink to best: `relink_mode` in {"mean", "best", "sham"},
   default "mean" (legacy equal partner mean); `relink_power`
   finite >= 0, default 8.0; `relink_gated` bool, default True.
   Portal partner field per bubble b becomes the weighted mean of
   other active bubbles' aligned amplitude with weights
   w_j = eff_j ** relink_power, eff_j = bubble j's current
   crystallized fraction; bubble b never links to itself
   (self weight excluded, denominator renormalized; if all weights
   are 0, partner = 0). "sham" uses the same weight multiset
   rotated by one active slot (deterministic, no RNG), so weight
   concentration is identical and only the assignment to efficient
   bubbles is destroyed. When `relink_gated`, the formal-spec gate
   applies as in canonical gated portals (partner clipped at 0:
   misaligned/borderline passes 0); when False, the relinked
   partner passes unclipped. `portal_mode="none"` still zeroes the
   field. Primary: relink_mode="best", power=8, gated.
3. Read-only endpoints added for every run (no dynamics effect):
   `cryst_mass` = crystallized mean x final active count
   (anti-gaming total), `active_steps` = sum over steps of active
   count (compute/population cost), `efficiency` =
   mean trajectory crystallized / (active_steps/steps)
   (crystallized per average active bubble).

Arms, same paired seeds within each split:
`legacy` (legacy spawn, no suppression, mean relink),
`gentle` (gentle spawn control, no suppression, mean relink),
`primary` (gentle + suppression + relink best gated),
`suppress_only` (gentle + suppression, mean relink),
`relink_only` (gentle + relink best gated, no suppression),
`sham` (gentle + suppression + relink sham gated),
`primary_open` (primary with relink_gated=False).
Secondary arms (suppress_only, relink_only) reported unscored;
no bar invented after the run.

## Endpoints

Per seed, paired across arms: crystallized, cryst_mass,
cryst_min_bubble, cryst_dispersion, pairwise_state_rms,
inheritance_delta, spawn_novelty_rms, flash_success_frac,
efficiency, active_steps, bubbles_final, spawns,
suppressed_total. Observer shadow diff exactly 0.0. Calibrator
verdicts on frozen / moved-bar / acceptance-claim /
observer-diff submissions.

## Hypotheses and bars (both splits; Holm family H1-H10)

Paired bootstrap 95% CI (20,000 resamples, RNG 17130000) and
one-sided sign-flip p (20,000 flips, RNG 17130001), Holm across
H1-H10 pooled. PASS = bar met in both splits AND Holm p<0.05.
H11-H12 exact invariants outside the family.

- H1 survivor mean improves: primary - gentle crystallized
  >= +0.002. (Selection alone can pass H1; H1 is never read
  without H2/H4/H5/H6.)
- H2 anti-gaming mass guardrail: primary - gentle cryst_mass
  >= -0.25 (suppression must not buy the mean by shrinking the
  crystallized population).
- H3 floor rises: primary - gentle cryst_min_bubble >= +0.01.
- H4 diversity guardrail (bar unmoved): primary - legacy
  pairwise_state_rms >= -0.02.
- H5 novelty guardrail (bar unmoved): primary
  spawn_novelty_rms >= 0.12.
- H6 inheritance guardrail (bar unmoved): primary
  inheritance_delta >= -0.05.
- H7 relink attribution: primary - sham crystallized
  >= +0.001 (best-partner assignment, not mere weight
  concentration or suppression, does the work).
- H8 gate matters in relink: primary - primary_open
  crystallized >= +0.001.
- H9 efficiency: primary - gentle efficiency >= +0.001
  crystallized per average active bubble.
- H10 population recovers: primary - gentle bubbles_final
  >= -1.0 (suppressed slots refill by self-recreation) AND
  primary suppressed_total >= 3.0 (mechanism actually fired;
  scored as the bubbles_final contrast with the firing count
  reported beside it — if suppressed_total < 3, H10 FAILs
  regardless of the contrast).
- H11 observer shadow diff == 0.0 exactly, write raises.
- H12 calibrator discipline: accepts frozen submission;
  rejects moved bar, acceptance claim, and observer_diff != 0,
  each with a named reason.

## Interpretation rules frozen in advance

- H1 pass with H2/H4/H5/H6 pass: suppression + relink-best
  improves the population inside this target-known toy at
  bounded diversity/novelty/mass cost. Still selection-assisted;
  never a claim about any physical or social system.
- H1 pass with H2 fail: the mean was bought by shrinking the
  population — gaming, reported as such.
- H4/H5 fail: suppression removes the diverse/novel young
  bubbles; efficiency here is homogenization in disguise, same
  reading as v1.5.0 H10.
- H7 fail: relink assignment is decorative; any gain is
  suppression/selection or weight concentration, not "best
  partners". Suppress-only vs primary (unscored) localizes it.
- H8 fail: gate decorative in relink too (third site: spawn
  v1.4.0, sync v1.5.0, relink v1.6.0); misaligned partner sites
  too rare/small to matter at saturation.
- H9 fail with H1 pass: mean up, efficiency not up — the
  population is smaller or costlier per unit crystallized.
- Leakage/ceiling warnings stand: efficiency ranking and relink
  weights use crystallized fraction against target signs `h`
  the dynamics already use; zero external observations.
- Any FAIL stays in results, README, and the append-only
  negative log. Bars, interval, frac, power, arms, seeds do not
  move after scored runs. A bug fix after a scored run requires
  disclosure and rerun on the same frozen seeds.

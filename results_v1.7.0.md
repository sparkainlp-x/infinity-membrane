<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.7.0 — Wormhole-inside observer + calibration + scheduled age-protected suppression (toy, FAILs kept)

Frozen prereg `prereg_v1.7.0.md` (SHA-256
`465a231d1fc8d20065a21f945e33f9ae462d33cd8a4f8d0b438f143e3ba64940`)
and plan `SUPPRESSION_SCHEDULE_PLAN.md`, written before
v1.7.0 mechanisms were implemented and before any scored arm
ran. Disclosure: one-seed smoke check (seed A0, primary arm)
ran after implementation, before scoring, to verify
mechanism firing and observer diff; no bar, schedule, or
parameter changed after it. Fresh paired seeds
A 18110000+i / B 18120000+i, n=96+96. Per-seed values,
bootstrap CIs, sign-flip p-values and Holm adjustment are
in `results_v1.7.0.json` (SHA-256
`ec2aa719e76fa285c053a2d603a67221a0f4915948289afa04104139ae5731b9`).
Classical toy ONLY; "wormhole" labels the portal mask,
suppression is population management inside a simulation,
never a claim about people, groups, or any physical system.
Local only, not pushed. Prior scores unchanged (v1.3.0 6/11,
v1.4.0 9/11, v1.5.0 8/13, v1.6.0 8/12, FAILs kept).

**Score: 9/13 — the schedule repairs v1.6.0's damage, but
the headline bars still miss.** Scheduled suppression
(events t=12/24 only, frac 0.125, age protection min_age=12,
4.25/4.30 suppressed per run) vs gentle: survivor mean
+0.0018/+0.0020 (H1 FAIL, bar +0.002 unmoved — just under in
split A), floor +0.0037/+0.0042 (H3 FAIL, bar +0.01
unmoved), efficiency +0.00097/+0.00103 (H9 FAIL, bar +0.001
— split A just under). What the plan fixed: mass now rises
+0.044/+0.047 (H2 PASS, was -0.06 in v1.6.0), diversity
-0.013/-0.014 inside the unmoved -0.02 guardrail (H4 PASS,
was -0.046), novelty 0.133 (H5 PASS), inheritance delta
-0.019/-0.020 (H6 PASS), population recovers to 24 (H10
PASS). Attribution: earlier last event is the floor
mechanism — primary - late floor +0.0115/+0.0080 (H8 PASS);
the late arm (extra t=36 event) drops back to gentle-level
mean and a lower floor, replicating v1.6.0's cause. Age
protection is decorative at this schedule (H7 FAIL:
primary - no_age diversity +0.0006/-0.0000, bar +0.01;
young-protected count only 0.48/0.38 per run — at frac
0.125 the bottom ranks are rarely young children). The
repair is timing + smaller frac, not age protection.

Wormhole-inside observer (H11 PASS): primary vs
primary_wormhole bit-identical across all 192 seeds (max
diff 0.0, trajectories identical); throwing and
mutation-attempting hooks diff 0.0 with 40/40 errors
counted; view is portal-sites-only read-only. Interior
statistics (H13 PASS): portal-site crystallized 0.900,
aligned amplitude 0.843, coverage 0.268 on seed A0;
channel statistic equals direct recomputation within
1e-12 in tests. Calibration (H12 PASS): schedule validator
accepts the frozen schedule, rejects moved event time,
removed age protection, late last event
(`late_last_event:maturation=4`), observer_diff != 0, and
acceptance claim, each named; bar calibrator unchanged.

## Arm means (final / mass / min / dispersion / pairwise / delta / novelty / efficiency / bubbles / suppressed / young-protected)

| Arm | Final A/B | Mass A/B | Min A/B | Disp | Pairwise A/B | Delta A/B | Novelty | Eff | Bubbles | Suppr | YoungProt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| legacy | 0.8983/0.8974 | 21.558/21.538 | 0.864/0.864 | 0.017/0.016 | 1.065/1.067 | -0.160 | 0.150 | 0.0461 | 24.0 | 0 | 0 |
| gentle | 0.9004/0.8999 | 21.610/21.597 | 0.866/0.865 | 0.017 | 1.060/1.062 | -0.026/-0.027 | 0.141 | 0.0465 | 24.0 | 0 | 0 |
| primary | 0.9022/0.9018 | 21.654/21.644 | 0.870/0.869 | 0.016 | 1.052/1.054 | -0.019/-0.020 | 0.133 | 0.0474/0.0475 | 24.0 | 4.25/4.30 | 0.48/0.38 |
| no_age | 0.9023/0.9018 | 21.656/21.642 | 0.871/0.870 | 0.016 | 1.052/1.054 | -0.019/-0.020 | 0.134 | 0.0474/0.0475 | 24.0 | 4.25/4.30 | 0 |
| late | 0.9004/0.9001 | 21.610/21.602 | 0.859/0.861 | 0.019/0.018 | 1.037/1.038 | -0.019/-0.020 | 0.131 | 0.0476/0.0477 | 24.0 | 7.25/7.30 | 0.48/0.38 |
| v16_schedule | 0.8978/0.8973 | 21.547/21.535 | 0.853/0.853 | 0.022/0.021 | 1.018/1.020 | -0.011/-0.012 | 0.124 | 0.0493/0.0494 | 24.0 | 15.1/15.1 | 0 |
| primary_wormhole | = primary bit-identical | | | | | | | | 24.0 | 4.25/4.30 | 0.48/0.38 |

## Hypotheses (bar both splits + Holm p < 0.05, family H1-H10)

| ID | Contrast | A | B | Pooled 95% CI | Holm p | Verdict |
|---|---|---:|---:|---|---:|---|
| H1 | primary-gentle crystallized >= +0.002 | +0.0018 | +0.0020 | [+0.0015, +0.0023] | 0.0005 | **FAIL** |
| H2 | primary-gentle cryst_mass >= -0.25 | +0.044 | +0.047 | [+0.036, +0.055] | 0.0005 | PASS |
| H3 | primary-gentle min bubble >= +0.01 | +0.0037 | +0.0042 | [+0.0027, +0.0053] | 0.0005 | **FAIL** |
| H4 | primary-legacy pairwise >= -0.02 | -0.0129 | -0.0135 | [-0.0142, -0.0121] | 0.0005 | PASS |
| H5 | novelty >= 0.12 | 0.1334 | 0.1337 | [0.1329, 0.1343] | 0.0005 | PASS |
| H6 | inheritance delta >= -0.05 | -0.0189 | -0.0201 | [-0.0211, -0.0179] | 0.0005 | PASS |
| H7 | primary-no_age pairwise >= +0.01 | +0.0006 | -0.0000 | [-0.0003, +0.0008] | 0.138 | **FAIL** |
| H8 | primary-late min bubble >= +0.005 | +0.0115 | +0.0080 | [+0.0080, +0.0116] | 0.0005 | PASS |
| H9 | primary-gentle efficiency >= +0.001 | +0.00097 | +0.00103 | [+0.00097, +0.00103] | 0.0005 | **FAIL** |
| H10 | bubbles_final >= gentle-1, suppressed >= 2 | 0.0 (4.25) | 0.0 (4.30) | [0.0, 0.0] | 0.0005 | PASS |
| H11 | wormhole observer diff == 0.0 exact | 0.0 all seeds | — | — | — | PASS |
| H12 | calibration discipline | accept frozen; reject moved/age/late/observer/acceptance | — | — | — | PASS |
| H13 | interior statistic identity | portal cryst 0.900, coverage 0.268 | — | — | — | PASS |

## Reading, with the frozen warnings applied

- **Scheduled suppression is now harmless-to-slightly-
  positive, not a headline win.** Direction is consistent
  (mean, floor, mass, efficiency all up vs gentle, CIs
  exclude 0) but magnitudes sit just under bars frozen from
  v1.6.0. Bars do not move; H1/H3/H9 stay FAIL. At
  saturation (gentle 0.900) there is little headroom for
  selection to buy.
- **Timing is the mechanism; age protection is not.**
  Removing the t=36 event (H8) recovers the floor; age
  protection rarely binds (0.4 young-protected/run) because
  frac 0.125 bottom ranks are mostly old inefficient
  bubbles. v16_schedule arm replicates v1.6.0 damage on
  fresh seeds (final 0.898, diversity 1.018), so the
  contrast is schedule, not seed luck.
- **Observer/calibration layer holds exactly.** Interior
  portal-site sampling changes nothing (diff 0.0 under
  recording, throwing, and mutating hooks), and the
  schedule validator rejects every named deviation.
  Observer statistics did not trigger or cancel any
  suppression — audit only, per plan.
- **Leakage/ceiling warnings stand:** ranking uses
  crystallized fraction against target signs `h` the
  dynamics already use; zero external observations;
  nothing here is evidence about any physical or social
  system.

## Next falsifiable (not run, bars not set here)

1. Heterogeneity first: suppression/relink only have room
   to matter in a mixed-efficiency population (higher
   mutation, mixed spawn modes); at saturation contrasts
   compress below any honest bar.
2. Age protection under a schedule where it binds (larger
   frac or earlier first event), discovery/confirmation
   split — or drop it as decorative complexity.
3. Adaptive schedule driven by wormhole-observer statistics
   would break no-feedback by design; if ever tested, it
   needs its own preregistration and a new observer
   invariant statement.
4. External withheld-seed replication —
   `WITHHELD_SEED_REPLICATION.md`. Internal fresh seeds are
   not external replication.

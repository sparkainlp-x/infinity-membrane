<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.6.0 — Inefficient-bubble suppression + relink to best partners (toy, FAILs kept)

Frozen prereg `prereg_v1.6.0.md` (SHA-256
`749946cac4847941db2df6368a928c5871266ea59328d19b32cb444b6fc78c0a`),
written before v1.6.0 mechanisms were implemented and before any
scored arm ran; no pilot arm. Fresh paired seeds A 17110000+i /
B 17120000+i, n=96+96. Per-seed values, bootstrap CIs, sign-flip
p-values and Holm adjustment are in `results_v1.6.0.json`
(SHA-256
`f6d6cefa5de88451a3c39149ba5c820e6d0dbf360aeea933652974609a5dad38`).
Classical toy ONLY; suppression is population management inside a
simulation, never a claim about people, groups, or any physical
system. Local only, not pushed. Prior scores unchanged
(v1.3.0 6/11, v1.4.0 9/11, v1.5.0 8/13, FAILs kept).

**Score: 8/12 — but the headline mechanism FAILs.** Suppressing
the bottom quartile at t=12/24/36 (15.3/15.6 bubbles per run) and
relinking portals toward best partners does **not** raise the
survivor mean: primary final crystallized 0.8975/0.8981 vs gentle
0.8999/0.9008 (H1 FAIL, -0.0024/-0.0027). Selection is undone by
refill: slots freed at t=36 are reborn as immature children, so
the floor *falls* (min bubble 0.851 vs 0.866, H3 FAIL) and
dispersion worsens (0.022 vs 0.017). Diversity breaches the
unmoved guardrail worse than v1.5.0 sync (pairwise -0.047/-0.046
vs legacy, H4 FAIL): suppression removes the diverse young
bubbles, homogenization in disguise per the frozen branch.
Relink assignment is decorative (primary - sham +0.0001/-0.0003,
H7 FAIL); suppress-only (unscored) matches primary, relink-only
(unscored) is +0.0001/+0.0004 over gentle. What passes: mass
guardrail (-0.06, H2), novelty 0.124 (H5, down from 0.141),
inheritance delta improves to -0.011 (H6), efficiency ratio
+0.0027 (H9 — partly denominator: active_steps 658 vs 692),
population recovers to 24 (H10), observer diff 0.0 (H11),
calibrator discipline (H12). H8 gate PASSes (+0.46) for a
disclosed reason: the ungated relink arm collapses from the
initial condition (aligned amplitude starts negative, unclipped
partner field prevents crystallization entirely: final 0.44,
3 bubbles, no spawns) — gate as early-phase collapse prevention,
not fine relink filtering.

## Arm means (final / mass / min / dispersion / pairwise / delta / novelty / efficiency / bubbles / suppressed)

| Arm | Final A/B | Mass A/B | Min A/B | Disp | Pairwise A/B | Delta A/B | Novelty | Eff | Bubbles | Suppr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| legacy | 0.8977/0.8988 | 21.544/21.571 | 0.864/0.865 | 0.017 | 1.066/1.064 | -0.159 | 0.150 | 0.0461 | 24.0 | 0 |
| gentle (control) | 0.8999/0.9008 | 21.599/21.619 | 0.866/0.866 | 0.017 | 1.061/1.058 | -0.026/-0.027 | 0.141/0.140 | 0.0465 | 24.0 | 0 |
| primary | 0.8975/0.8981 | 21.540/21.554 | 0.851/0.852 | 0.022 | 1.020/1.018 | -0.011/-0.011 | 0.124/0.123 | 0.0492 | 24.0 | 15.3/15.6 |
| suppress_only (unscored) | 0.8973/0.8985 | 21.534/21.565 | 0.852/0.852 | 0.022 | 1.021/1.017 | -0.011 | 0.124 | 0.0493 | 24.0 | 15.1/15.3 |
| relink_only (unscored) | 0.9000/0.9012 | 21.600/21.629 | 0.865/0.868 | 0.017 | 1.061/1.058 | -0.025/-0.026 | 0.141/0.140 | 0.0464 | 24.0 | 0 |
| sham | 0.8974/0.8984 | 21.537/21.561 | 0.852/0.853 | 0.022 | 1.021/1.016 | -0.012/-0.009 | 0.124/0.123 | 0.0492 | 24.0 | 15.3/15.6 |
| primary_open | 0.4382/0.4464 | 1.314/1.339 | 0.417/0.428 | 0.019/0.016 | 0.917/0.907 | 0.000 (no spawns) | 0.000 | 0.1036/0.1045 | 3.0 | 1.0 |

## Hypotheses (bar both splits + Holm p < 0.05, family H1-H10)

| ID | Contrast | A | B | Pooled 95% CI | Holm p | Verdict |
|---|---|---:|---:|---|---:|---|
| H1 | primary-gentle crystallized >= +0.002 | -0.0024 | -0.0027 | [-0.0030, -0.0021] | 1.0 | **FAIL** |
| H2 | primary-gentle cryst_mass >= -0.25 | -0.0586 | -0.0642 | [-0.0721, -0.0508] | 0.0005 | PASS |
| H3 | primary-gentle min bubble >= +0.01 | -0.0143 | -0.0145 | [-0.0160, -0.0128] | 1.0 | **FAIL** |
| H4 | primary-legacy pairwise >= -0.02 | -0.0466 | -0.0460 | [-0.0483, -0.0443] | 1.0 | **FAIL** |
| H5 | novelty >= 0.12 | 0.1242 | 0.1234 | [0.1233, 0.1244] | 0.0005 | PASS |
| H6 | inheritance delta >= -0.05 | -0.0114 | -0.0105 | [-0.0125, -0.0094] | 0.0005 | PASS |
| H7 | primary-sham crystallized >= +0.001 | +0.0001 | -0.0003 | [-0.0004, +0.0003] | 1.0 | **FAIL** |
| H8 | gated-open relink crystallized >= +0.001 | +0.4593 | +0.4517 | [0.4482, 0.4627] | 0.0005 | PASS |
| H9 | primary-gentle efficiency >= +0.001 | +0.0027 | +0.0027 | [0.0026, 0.0028] | 0.0005 | PASS |
| H10 | bubbles_final >= gentle-1, suppressed >= 3 | 0.0 (15.3) | 0.0 (15.6) | [0.0, 0.0] | 0.0005 | PASS |
| H11 | observer diff == 0.0 exact | 0.0 | — | — | — | PASS |
| H12 | calibrator discipline | accept frozen; reject moved/acceptance/observer | — | — | — | PASS |

## Reading, with the frozen warnings applied

- **Suppression does not buy efficiency here.** The survivor
  mean falls, the floor falls, dispersion rises: at saturation
  (gentle 0.900) the bottom quartile is mostly young children
  carrying novelty, and refill rebirths immaturity at the final
  measurement (last event t=36, steps=40). Diversity cost
  -0.046 breaches the guardrail by more than v1.5.0 sync
  (-0.035) — population pruning homogenizes faster than
  consensus pulling. Novelty drops 0.141 -> 0.124 but stays
  above the 0.12 guardrail; inheritance delta improves
  (-0.026 -> -0.011) because spawn consensus is computed over
  survivors.
- **Relink-best is decorative; gate is load-bearing only at
  birth.** Primary ≈ sham ≈ suppress-only; relink-only
  +0.0001/+0.0004 unscored. Weighting partners by eff^8 changes
  almost nothing once every bubble is near 0.9 (weights nearly
  equal). H8's huge PASS is the open arm's initial-condition
  collapse, disclosed above — the third gate site where the
  gate matters only before crystallization, never as fine
  filtering at saturation (spawn v1.4.0 and sync v1.5.0 gates
  were decorative outright).
- **Efficiency PASS is partly denominator.** Crystallized per
  average active bubble rises because active_steps falls
  (658 vs 692) while final crystallized falls; mass guardrail
  H2 (-0.06) is the honest companion number. Report both or
  neither.
- **Leakage/ceiling warnings stand:** efficiency ranking and
  relink weights use crystallized fraction against target signs
  `h` the dynamics already use; zero external observations;
  nothing here is evidence about any physical or social system.

## Next falsifiable (not run, bars not set here)

1. Suppression timing/frac frontier under discovery/confirmation
   split: earlier last event (refill matures before final),
   smaller frac, age-protected suppression (never suppress
   bubbles younger than cooldown) to protect novelty/diversity.
2. Redundancy-aware suppression score (low cryst AND high
   similarity to others) vs pure bottom-quartile, diversity
   guardrail primary.
3. Relink under heterogeneity (mixed-efficiency population,
   e.g. higher mutation) where eff weights actually differ;
   at saturation relink cannot matter.
4. External withheld-seed replication —
   `WITHHELD_SEED_REPLICATION.md`. Internal fresh seeds are
   not external replication.

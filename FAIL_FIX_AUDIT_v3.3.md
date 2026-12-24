<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# FAIL-fix audit v2.9–v3.3 — accounting
Classical toy only, zero external observations, local not pushed.
Historical FAILs never edited. New versions, fresh seeds, preregs
frozen before runs, ceiling-bounded bars, sham controls, observer 0.0.
| version | score | new FAILs |
|---|---|---|
| v2.9 silence sweep | 7/12 | H1 H2 H4 H8 H11 |
| v3.0 confidence imprint | 12/12 | — |
| v3.1 need-gated synergy | 11/12 | H3 interaction -0.0065 |
| v3.2 align cascade/blend | 10/12 | H2 H10 |
| v3.3 masked impulse/amp | 12/12 | — |
Total v1.9–v3.3: **151/180**, 29 FAILs kept, rate 0.839,
Wilson 95% [0.778,0.885] descriptive only (dependent hypotheses).
Tests **239/239** (15 new).
## Root-cause verdicts on the original 21
- RESOLVED in new version: v2.1 H1/H3 (unanimous/soft imprint),
  v2.2 addressing/sham/observable, v2.4 starvation + blend gap
  (per-site dosing), v2.5 H8 observable, endpoint saturation
  (impact endpoint), magnitude sham, bar-ceiling rule applied.
- SCOPE-BOUND (true limit in toy): v2.2 synergy super-additivity
  (interaction -0.0065 even need-gated; flash/portal substitutes),
  same-target averaging (independent obs required), plain silence
  smoothing (hurts vs stop; only amp-preserved helps), cascade_align
  still below overstrong when drive fully aligned.
- NEW findings: amp-preserved consolidation peak ~10 steps;
  masked-impulse rule (global tanh rewrite touched interior).
## Still open / gaps
Zero external replication (HOLD), calibration zone by construction,
static/classifier baselines not run, per-seed FA/FR not logged,
latency not measured, adaptive red-team beyond sign-shuffle not done,
README/CITATION/MANIFEST stale at v2.7 push (becaea5) — update at
next Push only. No push/Zenodo in this work.
Next falsifiable: masked impulse everywhere + withheld-seed
replication when HOLD lifted; per-site dosing on serpentine blend;
amp-preserve in interleaved schedule; independent-obs cascade with
alignment gain combined (predict > cascade_align, near overstrong).

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Methods & Audit Card — Infinity Membrane v2.7.0 (1 page)

Classical toy simulation ONLY. No claim about nature, quantum
mechanics, wormholes, brains, consciousness, or living systems.
Metaphors are labels. Zero external observations. Main becaea5;
Zenodo 10.5281/zenodo.25590317; Matrix 25546972 is separate.

## Exact definitions
- **216/216** = pytest tests collected at v2.7.0 push, all passing,
  0 skip/xfail markers in test_*.py. Partition by file (largest):
  test_infinity 28, formal_spec 13, v180 12, confounds 11, v170 10,
  adversarial 8, symbols 8, avatar 7, v130-v260 7 each (10 files),
  collision/voltage/v140/v190/v240 6 each, binaural/collision_v070/
  crystal/v270 5 each, brain_water 4, claim_guard 2. Sum=216.
  Suites mix unit/property/boundary/regression/fault-injection;
  they are NOT partitioned by marker in-repo — that is a gap, stated.
  After this audit card: 220/220 (4 audit-arithmetic tests added local).
- **87/108** = preregistered hypotheses PASS / total, v1.9-v2.7
  (9 versions x 12). Denominator = hypotheses, not scenarios/seeds;
  each hypothesis scored on n=128 paired fresh seeds, frozen bars.
  Rate 0.806, Wilson 95% CI [0.721, 0.869] — DESCRIPTIVE only:
  hypotheses within a version are dependent, not Bernoulli trials.
- **Observer diff 0.0** = max |x_observer - x_plain| exactly 0.0,
  same seed, read-only copy, return ignored, no RNG, dynamics never
  branch on observer; adversarial throw/flood tests included.

## Gate invariant (formal)
Bubble B_i state S_i (float arrays), target h in {-1,+1},
alignment s=mean_j(x_j*h_j). G: s>eps aligned passes s;
s<-eps misaligned passes 0; |s|<=eps borderline passes 0, named,
never guessed. Invalid (NaN/inf/wrong type/eps<0) named rejection,
passes 0. Fail-closed: unverified context => no deposit, no mutation
outside addressed mask (outside sites untouched exactly, v2.5 H12).
v2.7 gain law: g=3.5*sqrt(max(0,rho-0.10)/0.90), rho=2a-1,
a=alignment estimated on undamaged calibration zone (by construction
— disclosed circularity limit: real settings may lack such a zone).

## Ablation / baselines (v2.7 means, n=128; kept/lost/net/gain)
| arm | kept | lost | net | gain |
|---|---|---|---|---|
| no-membrane (no_correction) | .1914 | .0997 | .0917 | 0 |
| gate, foreign help | .1914 | .0997 | .0917 | 0.0000 |
| no gate, foreign (overstrong) | .2369 | .2268 | .0101 | 3.5 |
| linear gate blend50 | .2540 | .0973 | .1568 | 1.65 |
| sqrt gate blend50 | .2786 | .1057 | .1730 | 2.25 |
| no gate blend50 | .3233 | .1288 | .1944 | 3.5 |
| sqrt gate aligned | .4855 | .0472 | .4383 | 3.46 |

Static allow/deny and naive classifier baselines: NOT run — gap.
Sham (sign-shuffled) controls run v2.0-v2.5; sham won v2.2, lost after.

## False accept / false reject (gain-based, means not per-seed rates)
- False accept (foreign help deposits): gain 0.0000 exactly;
  lost = no-correction lost. Protection exact in this toy.
- False reject proxy (aligned help throttled): gain 3.46/3.5 ceiling;
  blend50 net .1730 < no-gate .1944 — gate costs at mid-alignment.
  Per-seed FA/FR rates not logged — gap, next instrumentation.

## Where it fails / out of scope (kept FAILs, 21 total)
1. v2.2 flash+wormhole: NO synergy 4/12, sham beat both.
2. v2.1 symmetry imprint: correction too strong, kept worse than none.
3. v2.4 hexagon cascade: gate starved aligned repair; superposition
   averaging added nothing (single beat cascade).
4. v2.6/v2.7: bars set above analytic ceiling twice (bar-setting FAIL).
5. Blend50 net still below overstrong; recovery erases signatures
   (endpoint saturation v1.9); calibration zone undamaged by
   construction; same-target copies; zero external replication.

## Negative-result schema (each of 21 FAILs)
ID/version/hypothesis, prereg ref, seeds, config, metric, bar,
observed, expected-vs-observed delta, root-cause class
(saturation/control/addressing/dosing/averaging/metric/bar-ceiling),
resolution or scope bound, retest status, supersedes pointer.
Implemented: negative_log.jsonl hash-chained + schema; per-version
results_v*.md. Correction = new entry; old FAIL never deleted.

## Threats / circularity / reproducibility
Adaptive red-team beyond sign-shuffle/encoding/framing: NOT done.
Gate law derived from v1.9-v2.5 FAILs then tested v2.6/v2.7 on fresh
seeds — derivation/test separation holds for those, but law family
was chosen post-hoc; withheld-seed external replication still HOLD.
Reproduce: python3 reproduce.py (offline); seeds in each prereg;
commit becaea5; Zenodo DOI above. Runtime pinned in
requirements-lock.txt. Latency overhead: not measured — gap.

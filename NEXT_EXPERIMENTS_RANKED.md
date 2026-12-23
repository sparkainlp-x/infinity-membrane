<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Next experiments, ranked by scientific value (2026-12-23)

Classical toy only. Ranking criteria, in order: does it test a
core mechanism or a known FAIL; can it come out the other way;
is the estimand free of saturation/circularity; does it reduce
the zero-external-observations bottleneck; cost. Cross-cutting
requirements (CIs, multiplicity, withheld seeds) rank as
infrastructure, not as experiments.

| Rank | Experiment | Why / what it could falsify | Main risk |
|---:|---|---|---|
| 0 (infra) | Withheld-seed external replication, one primary claim | Only cure for pilot-tuned-toy criticism; see `WITHHELD_SEED_REPLICATION.md` | Needs an external runner + custodian; still computational, zero physical observations |
| 0 (infra) | CIs + Holm multiplicity on every new family | Done in v1.3.0 (`paired_stats.py`); retrofitting old versions is descriptive only, never re-scored | Bootstrap/permutation choices must be frozen in prereg |
| 1 | **Inheritance repair — DONE v1.3.0, 6/11** | Core FAIL (-0.159) cut to -0.077 by consensus+symmetry+sharpening; raw averaging worsened thresholded inheritance while improving MSE | Target-sign leakage; final metrics saturated |
| 2 | Ellipse allocation sweep (past/present/future simplex, total 0.9) | Locked equal-thirds was never allocation-tested; rotation already failed twice, allocation is the live question. Discovery split selects candidate, confirmation split on fresh seeds scores it; Holm across grid contrasts | Grid search = multiplicity + pilot-tuning optics unless discovery/confirmation split is strict |
| 3 | Target-free consensus inheritance | Removes the v1.3.0 leakage warning: sign-free alignment instead of `x_j*h_j`; if repair survives, it is a mechanism, not target access | Alignment sign ambiguity may make it fail for uninteresting reasons; needs its own prereg |
| 4 | Partial (shrinkage) crystal projection, lambda in [0,1] | Full projection destroys asymmetric sources (-0.43); shrinkage frontier (benefit on symmetric vs cost on asymmetric) is a clean dose-response | Side module; geometry only, no physical claim; lambda tuning needs discovery/confirmation |
| 5 | Anisotropic/oriented source for crystal shell alignment | v0.9 H6 alignment null was uninformative because the source was isotropic; an oriented source gives the axis something to align with | Same side-module limit; effect may be true-by-construction |
| 6 | Low-voltage chain (5-10 uV, lower gain) | v1.0 divider/impedance/12-bit FAILs were robustness findings; bars should bite where SNR is low | Arithmetic re-derivation; least new information, highest medical-adjacency optics |
| 7 | Tau/mutation frontier for sharpening | Could reach near-lossless birth (v1.3 H2 FAIL) | Pure tuning unless preregistered as a frontier with a diversity constraint; do not tune tau on v1.3 seeds |

## Sequencing

1. Freeze and push v1.3.0 only on Jean's word; tag is Jean's tap.
2. Invite one external replicator under the withheld-seed
   protocol (one primary endpoint: gated vs none, bar +0.030).
3. In parallel, preregister the ellipse allocation sweep with a
   discovery/confirmation split. No new mechanism modules until
   one external replication attempt exists — internal PASS counts
   have diminishing value at zero external observations.

## Independent ranking reconciliation (2026-12-23)

An independent ranking lane disagreed with the order above: it
ranked partial crystal projection #1, withheld-seed protocol #2,
CIs/multiplicity #3, low-voltage #4, ellipse sweep #5,
inheritance repair #6, anisotropic source #7. Its inheritance
critique is correct in part and is recorded here rather than
hidden: flipud preserves |x-h| exactly, so legacy birth loss is
mutation-noise-by-construction, and reducing mutation sd alone
would be tautological. v1.3.0's non-tautological content is the
estimand split it measured — raw consensus improved MSE while
worsening thresholded inheritance, and fixed sharpening, not
averaging, repaired half the deficit at unchanged mutation —
plus the diversity cost. It does not erase the v0.3.0 FAIL.

Adopted next experiment (independent design, fresh seeds because
13110000/13120000 are now spent on v1.3.0): partial C6 projection
under mixed symmetry. Estimator v_lambda = (1-lambda)v +
lambda*P_C6 v, lambda=0.5 confirmatory only (.25/.75 descriptive
dose curve); sources asymmetric / C6-symmetric / 50-50 mixed;
sham rank-2 random-partition projection at lambda=0.5 separates
symmetry-specific gain from generic shrinkage; MSE on unrescaled
reconstruction as guardrail. Primary family m=5, bars frozen
before runs, PASS = bar in both splits AND Holm p<0.05 testing
H0: Delta <= bar: H1 sym retention >= +0.020; H2 asym protection
>= +0.200 vs full projection and loss vs none <= 0.180; H3 mixed
dominance over both extremes >= +0.010; H4 true-vs-sham >=
+0.010; H5 mixed MSE delta <= 0. Proposed fresh seeds
14110000+i / 14120000+i, n=192+192. Not run; requires its own
preregistration freeze before implementation.

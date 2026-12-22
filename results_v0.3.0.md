<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.3.0 — results (audit adjudication)

Classical toy only. FAILs kept, bars frozen in `prereg_v0.3.0.md` before any v0.3.0 arm ran. Fresh paired seeds primary 3410000–3410095, robustness 3420000–3420095 (n=96+96), disjoint from v0.1.0, v0.2.0 and pilot seeds. The uploaded audit HTML was a different binary model with confounded nulls (scrambled also raised noise and cut calibration; D had alpha baked in); its controls were ported matched into the Python model and its ungrounded thresholds (G4 0.25, G5 0.15, G8 0.20) are reported below, not scored. v0.1.0 FAILs (H4 rotation, H8 duplication) remain.

**Score: 7/9**

| Hypothesis | Bar | Primary | Robustness | Verdict |
|---|---|---|---|---|
| H1 canon cryst [G1] | >= 0.85 | 0.8974 | 0.8967 | PASS |
| H2 D_final [G2, saturated] | >= 0.80 | 0.9990 | 0.9989 | PASS |
| H3 inheritance delta [G3] | > 0 | -0.1594 | -0.1598 | FAIL |
| H4 canon − portal_none | >= +0.030 | +0.1174 | +0.1162 | PASS |
| H5 canon − calib05 (+sym red.) | >= +0.010 and sym >= 35% | +0.0303 | +0.0303 | PASS |
| H6 cull recovery 15 steps [G6] | >= 0.80 | 0.8963 | 0.8954 | PASS |
| H7 |canon − cap48| [G7] | <= 0.06 | 0.0012 | 0.0021 | PASS |
| H8 rotating − scrambled (matched null) | >= +0.003 | -0.0049 | -0.0059 | FAIL |
| H9 observer | diff == 0.0 exact | diff 0.0 | — | PASS |

H5 symmetry reduction: 54.1% / 54.0%. Cull vs no-cull 55-step: -0.0009 / -0.0015, bubbles regrown to 24.0. Alpha context (unscored, canon − alpha0): +0.0030 / +0.0036.

Against the audit's original ungrounded thresholds (reported, not scored): G4 portal +0.1174 vs 0.25; G5 calib +0.0303 vs 0.15; G8 null -0.0049 vs 0.20 (primary; robustness in JSON).

## Arms (mean crystallized)

| Arm | Primary | Robustness | Bubbles (prim) |
|---|---|---|---|
| canon | 0.8974 | 0.8967 | 24.0 |
| portal_none | 0.7799 | 0.7805 | 24.0 |
| calib05 | 0.8671 | 0.8665 | 24.0 |
| cap48 | 0.8986 | 0.8989 | 48.0 |
| ellipse_rotating | 0.8924 | 0.8910 | 24.0 |
| ellipse_scrambled | 0.8973 | 0.8969 | 24.0 |
| cull | 0.8963 | 0.8954 | 24.0 |
| long55 | 0.8972 | 0.8970 | 24.0 |
| alpha0 | 0.8944 | 0.8931 | 24.0 |

Game defaults unchanged (canonical dynamics unchanged); game gains scrambled option + cull button.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.2.0 — results

Classical toy only. FAILs kept, bars frozen in `prereg_v0.2.0.md` before any v0.2.0 arm ran. Fresh paired seeds primary 2410000–2410095, robustness 2420000–2420095 (n=96+96), disjoint from v0.1.0 and pilot seeds. v0.1.0 FAILs (H4 rotation, H8 duplication) remain in the record.

**Score: 8/8**

| Hypothesis | Bar | Primary | Robustness | Verdict |
|---|---|---|---|---|
| H1 v02 − v01 cryst | >= +0.030 | +0.1183 | +0.1174 | PASS |
| H2 portals 0.30 − 0.10 gated | >= +0.020 | +0.0702 | +0.0701 | PASS |
| H3 gated − open at 0.30 | >= +0.020 | +0.5210 | +0.5238 | PASS |
| H4 fixed − rotating | >= −0.005 | +0.0056 | +0.0055 | PASS |
| H5 membranes 2 − 4 | >= +0.005 | +0.0240 | +0.0218 | PASS |
| H6 calib 3.0 sym reduction vs 0.6 | >= 35% and cryst >= −0.005 | +0.5121 (cryst +0.0289) | +0.5174 (cryst +0.0286) | PASS |
| H7 cap24 − cap12 mean generation | >= +0.50 | +0.7083 (cryst +0.0009) | +0.7500 (cryst +0.0017) | PASS |
| H8 observer | diff == 0.0 exact | diff 0.0 | — | PASS |

## Arms (mean crystallized / symmetry error / bubbles / mean max generation)

| Arm | Primary cryst | Robustness cryst | Primary sym | Robustness sym | Bubbles | Gen (prim/rob) |
|---|---|---|---|---|---|---|
| v02 | 0.8993 | 0.8978 | 0.0437 | 0.0439 | 24.0 | 2.500/2.562 |
| v01 | 0.7810 | 0.7804 | 0.1070 | 0.1076 | 12.0 | 1.854/1.781 |
| portals010 | 0.8291 | 0.8277 | 0.0494 | 0.0494 | 24.0 | 2.844/2.688 |
| portal_open030 | 0.3783 | 0.3739 | 0.0842 | 0.0843 | 4.0 | 0.000/0.000 |
| ellipse_rotating | 0.8937 | 0.8922 | 0.0401 | 0.0407 | 24.0 | 2.562/2.427 |
| membranes4 | 0.8753 | 0.8760 | 0.0508 | 0.0512 | 24.0 | 2.188/2.198 |
| calib06 | 0.8704 | 0.8691 | 0.0895 | 0.0910 | 24.0 | 2.562/2.552 |
| cap12 | 0.8984 | 0.8961 | 0.0441 | 0.0444 | 12.0 | 1.792/1.812 |

Game-default decision (frozen in prereg): H1 passed — defaults moved to v0.2.0 candidate.

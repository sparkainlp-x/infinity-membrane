<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.1.0 — results

Classical toy only. FAILs kept, bars frozen in `prereg_v0.1.0.md`.

**Score: 8/10**

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1_portals_help | +0.0387 | +0.0375 | PASS |
| H2_gating | +0.0496 | +0.0487 | PASS |
| H3_ellipse_alloc | +0.0667 | +0.0660 | PASS |
| H4_rotation | -0.0030 | -0.0037 | FAIL |
| H5_sym_reduction_frac | +0.4120 | +0.4106 | PASS |
| H6_alpha_scarce | +0.0138 | +0.0136 | PASS |
| H7_cap_rate | +1.0000 | +1.0000 | PASS |
| H8_duplication | -0.0207 | -0.0217 | FAIL |
| H9_one_bubble_gen | +3.0000 | +3.0000 | PASS |
| H10_observer | diff 0.0 | — | PASS |

## Arms (mean crystallized)

| Arm | Primary | Robustness |
|---|---|---|
| full | 0.7809 | 0.7799 |
| portal_none | 0.7423 | 0.7424 |
| portal_open | 0.7313 | 0.7312 |
| ellipse_present | 0.7143 | 0.7139 |
| ellipse_fixed | 0.7839 | 0.7836 |
| calib0 | 0.7738 | 0.7729 |
| alpha1_f05 | 0.7484 | 0.7461 |
| alpha0_f05 | 0.7346 | 0.7325 |
| no_recreate | 0.7757 | 0.7742 |
| membranes2 | 0.8015 | 0.8020 |
| membranes8 | 0.7808 | 0.7803 |
| bubbles1 | 0.7841 | 0.7826 |

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.0.0 — confidence-gated imprint (12/12)
Classical toy only. Prereg frozen, seeds 20221000+i/20222000+i n=128.
v2.1 H1/H3 root cause FIXED in new version (historical FAILs stay).
| arm | kept | lost | net | damage |
|---|---|---|---|---|
| soft_sym | **0.8618** | 0.0280 | **0.8339** | 0.0651 |
| unanimous | 0.8151 | 0.0907 | 0.7243 | 0.1167 |
| no_correction | 0.7819 | 0.1445 | 0.6374 | 0.1562 |
| old_majority | 0.7527 | 0.1136 | 0.6391 | 0.1843 |
| sham_unanimous | 0.6378 | 0.2369 | 0.4009 | 0.3108 |
Unanimous coverage 0.4413 (analytic 0.438), accuracy-on-corrected
0.9654 (analytic 0.964). Precision-over-coverage works: unanimous
kept +0.0332 over no_correction where old majority was -0.0292.
Soft mirror-before-sign (non-identity) best of all. Observer 0.0.

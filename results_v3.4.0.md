<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.4.0 — 3x3 membrane-arena exchange (11/12)
Classical toy only. Prereg frozen before code/run, seeds
20341000+i / 20342000+i, n=128. Every bar = fraction of its
analytic ceiling gap (bar-plafond fix); no bar above the maximum
the metric can move.

| mode | sign_acc | kept | lost | net | invariant_max |
|---|---|---|---|---|---|
| arena_gated | 0.9817 | 0.7853 | 0.0029 | 0.7824 | 3.6e-15 |
| arena_open | 0.9817 | 0.7853 | 0.0029 | 0.7824 | 3.6e-15 |
| arena_sham | 0.5522 | 0.4721 | 0.3724 | 0.0996 | 3.7e-14 |
| no_exchange | 0.7753 | 0.7667 | 0.2064 | 0.5604 | 0.0 |
| foreign_gated | 0.7753 | 0.7667 | 0.2064 | 0.5604 | 0.0 |
| foreign_open | 0.7025 | 0.4204 | 0.1091 | 0.3112 | 5.3e-15 |

Math held: per-site arena sum conserved to float round in every
arm, sham included — conservation proves the transfer bookkeeping,
not that the exchanged information is true. Consensus variance
0.2761 -> 0.00008 gated. Observer diff 0.0. Seed B replicates H3/H6/H12.

FAIL kept H8: foreign_open acc 0.7025 vs bar <= 0.5815 (25% of max
drop). Foreign exchange hurts net badly (0.5604 -> 0.3112) but sign
accuracy only drops 9.4% of its maximum possible drop — mirror
patterns partially agree in sign, and amp crystallize rescues sign
while amplitude/net pays. Bar was ceiling-legal; mechanism weaker
on this observable. Next candidate: score foreign harm on net gap.

Disclosed by construction: calibration alignment a=1.0 aligned /
0.5 foreign exactly, so gated == open aligned and foreign_gated ==
no_exchange exactly; gate cost/protection here are endpoint checks,
not mid-alignment evidence. Sham consensus variance explodes to
90.07 (unbounded antisymmetric transfer, no tanh during exchange);
invariant still holds, amplitude does not — masked/bounded transfer
is the standing fix candidate. Calibration rows undamaged caveat
stands. Total v1.9-v3.4: 162/192, 30 FAILs kept. Tests 243/243.
Local only, not pushed.

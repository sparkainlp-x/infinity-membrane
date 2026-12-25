<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v4.1.0 — Klein frequency modes + deposit budget (10/12)
Classical toy only. Jean asked "Klein frequency are
there?" Repo check: grep Klein = empty, NOT there before
this version. Now inserted. Klein = Klein BOTTLE twisted
boundary (Felix Klein): top/bottom wrap flips column
j -> (-j mod 16). Frequencies = graph-Laplacian modes,
omega = sqrt(lambda), f = omega/(2 pi) cycles/step, m=0.
NOT Klein-Gordon (Oskar Klein, omega^2 = lambda + m^2);
no mass term, no nature/quantum claim. Prereg frozen
before code, seeds 20411000+i / 20412000+i, n=128.

Spectrum (deterministic, 16x16 = 256 modes):
| topo | gap lambda | gap f | max lambda | max f | mean | gap degen | low<0.5 | distinct |
|---|---|---|---|---|---|---|---|---|
| klein | 0.152241 | 0.062099 | 8.0 | 0.450158 | 4.0 | 3 | 10 | 97 |
| torus | 0.152241 | 0.062099 | 8.0 | 0.450158 | 4.0 | 4 | 9 | 41 |
| plain | 0.038429 | 0.031200 | 7.923141 | 0.447991 | 3.75 | 2 | 15 | 129 |
Klein lowest lambdas: 0, 0.152241 x3, 0.190670 x2,
0.304482 x2, 0.489302 x2, 0.585786 x3 (f = 0, 0.0621,
0.0695, 0.0878, 0.1113, 0.1218). Twist SPLITS torus
degeneracies (97 distinct vs 41) and creates half-shifted
modes (0.190670 absent on torus), sorted-spectrum distance
Klein vs torus 0.052839, but gap and max are unchanged:
the checkerboard max mode is twist-compatible.
Dynamics (frozen 3-way calibrator + D2, topology diffusion,
deposit budget B=0.20 cumulative low-trust gate-units):
| mode | sign_acc | net | gate | deposit | crystal |
|---|---|---|---|---|---|
| klein_full | 0.9451 | 0.8853 | 1.0000 | 0.0000 | 0.9998 |
| torus_full | 0.9451 | 0.8853 | 1.0000 | 0.0000 | 0.9998 |
| plain_full | 0.9451 | 0.8853 | 1.0000 | 0.0000 | 0.9998 |
| klein_corrupt | 0.9451 | 0.8853 | 1.0000 | 0.0000 | 0.9998 |
| pooled_corrupt | 0.9451 | 0.8853 | 0.5528 | 0.0000 | 1.0000 |
| foreign_budget | 0.7310 | 0.4600 | 0.1511 | 0.0625 | 0.0781 |
| foreign_no_budget | 0.6813 | 0.3548 | 0.1511 | 1.2666 | 0.0781 |
| foreign_open | 0.5100 | 0.0201 | 1.0000 | 0.0000 | 1.0000 |
| sham | 0.7450 | 0.4866 | 0.0813 | 0.1844 | 0.0424 |
| no_correction | 0.7440 | 0.4858 | 0.0000 | 0.0000 | 0.0000 |
| klein_obs | 0.9451 | 0.8853 | 1.0000 | 0.0000 | 0.9998 |
Topology does not move acc here (D2 source dominates,
disclosed); Klein value is spectral, not accuracy.
Budget cuts deposit 1.2666 -> 0.0625 mean, foreign acc
0.6813 -> 0.7310 (H3). Sham loses, observer state_diff
exactly 0.0, est_err 0.0001, trace verifies, seed B
replicates H1/H2/H8. Tests 271/271.
FAILs kept (2):
H2 foreign do-no-harm still missed on seed A: acc 0.7310
< nocorr 0.7440 - 0.01. Diagnosis: budget works where it
applies — low-trust seeds acc 0.7445 = nocorr — but 5/64
foreign seeds FALSE-ACCEPT as trusted (calibrator gate
> 0.5 by chance on 64 calibration cells, median of 3
bands), bypass the budget, acc ~0.53-0.61. The bug moved:
not leak growth, calibrator false-accept rate.
H5 twist prediction partly wrong: low_count 10 > 9 and
degeneracy 3 < 4 hold, but max_klein = 8.0 = torus, not
below; checkerboard mode survives the twist.
Next falsifiable (fresh seeds): false-accept guard —
trusted requires all 3 bands > 0.5 (min-band) or larger
calibration zone; tradeoff vs corrupt-band tolerance
measured, not assumed. Total v1.9-v4.1: 233/276,
43 FAILs kept. Local only, not pushed. README/CITATION/
MANIFEST stale at v3.8 push effd88b.

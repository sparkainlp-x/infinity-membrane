<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.7.0 — deadband sqrt slope

Classical toy only, no nature claim. Prereg `prereg_v2.7.0.md`
frozen before code/run, seeds 20010000+i / 20020000+i, n=128.
Local only, not pushed, no Zenodo. Prior FAILs stay.

**Score 11/12, tests 216/216, observer diff exactly 0.0.**
Law: g = 3.5·sqrt(max(0, rho−0.10)/0.90), rho = 2a−1.
Gain: aligned 3.4600, blend50 2.2519, misaligned 0.0000.

| mode | kept | lost | net | gain |
|---|---|---|---|---|
| sqrt_aligned | 0.4855 | 0.0472 | 0.4383 | 3.4600 |
| sqrt_blend50 | 0.2786 | 0.1057 | **0.1730** | 2.2519 |
| pure_sqrt_blend50 | 0.2846 | 0.1083 | 0.1763 | 2.4062 |
| linear_blend50 | 0.2540 | 0.0973 | 0.1568 | 1.6549 |
| overstrong_blend50 | 0.3233 | 0.1288 | 0.1944 | 3.5000 |
| sqrt_misaligned | 0.1914 | 0.0997 | 0.0917 | 0.0000 |
| pure_sqrt_misaligned | 0.1915 | 0.1009 | 0.0906 | 0.0726 |
| overstrong_misaligned | 0.2369 | 0.2268 | 0.0101 | 3.5000 |
| no_correction | 0.1914 | 0.0997 | 0.0917 | 0.0000 |

H9 slope fixed in direction: sqrt blend net 0.1730 beats
linear 0.1568 (+0.0162) and closes most of gap to overstrong
0.1944, with lost 0.0231 lower than overstrong. Protection
exact: misaligned = no_correction (gain 0.0000).

**FAIL kept H6:** deadband beats pure sqrt on misaligned lost
by only 0.0012 (bar 0.005). Estimator noise was far smaller
than feared (pure gain only 0.0726, patterns smooth), so pure
sqrt harm ceiling was ~0.0012 — bar again above ceiling.
Direction right, magnitude tiny. Total v1.9–v2.7: 87/108,
21 FAILs kept.

Plain: porte fermée à l'étranger, mi-ouverte au mi-aligné,
grande ouverte à l'aligné. 🫧

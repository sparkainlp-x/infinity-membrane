<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.6.0 — gate law: protection on lost, gain floor removed

Classical toy only, no nature claim. Derivation
`GATE_LAW_ANALYSIS_v2.6.md`, prereg `prereg_v2.6.0.md` frozen
before code/run, no pilot, seeds 19910000+i / 19920000+i,
n=128. Local only, not pushed, no Zenodo. Prior FAILs stay.

**Score 10/12, tests 211/211, observer diff exactly 0.0.**
Law: g = 3.5·max(0, 2a−1). Applied gain: aligned 3.4117
(a=0.9874), misaligned 0.0108 (a=0.4887), blend50 1.6646
(a=0.7378).

| mode | kept | lost | net | damage |
|---|---|---|---|---|
| law_aligned | **0.4895** | 0.0462 | **0.4433** | 0.5611 |
| v25_aligned | 0.4873 | 0.0461 | 0.4412 | 0.5634 |
| law_misaligned | 0.1934 | **0.0997** | 0.0937 | 0.8558 |
| v25_misaligned | 0.1921 | 0.1111 | 0.0810 | 0.8628 |
| overstrong_misaligned | 0.2420 | 0.2211 | 0.0209 | 0.8046 |
| law_blend50 | 0.2598 | 0.0952 | 0.1646 | 0.8061 |
| v25_blend50 | 0.2535 | 0.0938 | 0.1596 | 0.8128 |
| overstrong_blend50 | **0.3326** | 0.1242 | **0.2083** | 0.7231 |
| sham_law | 0.2993 | 0.2223 | 0.0770 | 0.7414 |
| no_correction | 0.1935 | 0.0996 | 0.0939 | 0.8558 |

## What holds

- **Endpoints of the law work.** Aligned: law kept 0.4895 ≥
  v2.5 law 0.4873 (H1/H2) — starvation stays fixed.
  Misaligned: law lost 0.0997 ≈ no_correction 0.0996 (H5
  do-no-harm, kept 0.1934 vs 0.1935) and crushes
  overstrong lost 0.2211 (H3, margin 0.1213) and net
  0.0209 (H6, margin 0.0728); net also beats v2.5 law
  misaligned 0.0810 (H7). v2.5 H8 is resolved on the correct
  observable: protection lives on lost/net, not kept.
- Sham loses (H10), gain discriminates (H8, margin 3.4009),
  outside untouched exactly (H12), observer 0.0 (H11).

## FAILs kept (2)

- **H4** law_misaligned lost beats v25_misaligned by only
  0.0114 (bar 0.02). Analytic ceiling: law lost cannot go
  below no_correction lost, and the v2.5 floor's total harm
  was only ~0.0115 — the bar exceeded the maximum possible
  improvement. Bar-setting lesson added to the taxonomy:
  bound every bar by its analytic ceiling before freezing.
  Direction and mechanism confirmed; bar missed, kept.
- **H9** law_blend50 net 0.1646 < overstrong_blend50 0.2083
  − 0.02. At intermediate alignment (a=0.7378, ρ=0.476) the
  linear-in-ρ slope is too shallow: stronger deposit still
  nets positive because kept's quadratic reward on the signal
  half outweighs lost on the noise half at this ρ. The law's
  endpoints are right, its slope is wrong. Next falsifiable
  candidate: g = 3.5·sqrt(max(0,2a−1)) (blend gain ≈2.42,
  aligned ≈3.46, chance 0), new version, fresh seeds,
  disclosed as derived from this result.

Plain words: porte fermée à l'aide étrangère, grande ouverte
à l'aide alignée — mais à mi-alignement elle ouvre trop peu.
Bubble + gate + keep good stuff, dosed by alignment, slope
to correct. 🫧

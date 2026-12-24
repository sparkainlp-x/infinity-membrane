<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.9.0 — silence sweep (7/12, FAILs kept)
Classical toy only, no brain/medical claim. Prereg frozen, seeds
20211000+i/20212000+i n=128. Local, not pushed. Note: reorg need
recomputed per sweep (variant of v2.8 substrate, disclosed), so
full10 net 0.5369 != v2.8 0.5940; comparisons are within-version.
| arm | kept | lost | net |
|---|---|---|---|
| amp_preserve | 0.6609 | 0.0175 | **0.6435** |
| silence0 | 0.6416 | 0.0253 | 0.6163 |
| silence5 | 0.5698 | 0.0151 | 0.5547 |
| full10 | 0.5497 | 0.0129 | 0.5369 |
| interleaved | 0.5466 | 0.0160 | 0.5307 |
| silence20 | 0.5384 | 0.0155 | 0.5228 |
| silence_only_amp | 0.6250 | 0.0313 | 0.5937 |
| silence_only | 0.2710 | 0.0074 | 0.2635 |
| sham | 0.3141 | 0.0229 | 0.2912 |
FAIL H1/H2/H11: plain silence smoothing HURTS net vs stopping
(silence0 best plain arm) — v2.8 silence helped only vs continuous
noise, not vs rest-as-stop. FAIL H4 interleaved <= full10.
FAIL H8 amp silence_only lost 0.0313 > silence_only+0.02.
Discovery: amplitude preservation rescues consolidation
(amp_preserve net +0.1066 over full10, silence_only kept
0.2710->0.6250). Silence = smoothing decay unless amplitude held.
Observer 0.0. Next: v3.3 amp sweep.

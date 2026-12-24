<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.5.0 — symmetry traceable auto-corrector (6/12)
Classical toy only. Self-knowing = calibration gate statistic;
no consciousness/brain/nature claim. Prereg frozen before code/run,
seeds 20351000+i / 20352000+i, n=128, ceiling-bounded bars.

| mode | sign_acc | kept | lost | net | sym_error | gate |
|---|---|---|---|---|---|---|
| full thirds | 0.7374 | 0.7332 | 0.2602 | 0.4730 | 0.5783 | 1.0000 |
| rotating | 0.7374 | 0.7283 | 0.2555 | 0.4728 | 0.4525 | 1.0000 |
| symmetry_only | 0.9088 | 0.9048 | 0.0908 | 0.8140 | 0.0000 | 1.0000 |
| present_only | 0.7374 | 0.7342 | 0.2614 | 0.4728 | 0.6668 | 1.0000 |
| sham | 0.7374 | 0.7294 | 0.2597 | 0.4697 | 0.5859 | 0.0350 |
| foreign_gated | 0.7374 | 0.7295 | 0.2598 | 0.4698 | 0.5794 | 0.0000 |
| foreign_open | 0.5000 | 0.4977 | 0.4977 | 0.0000 | 0.0000 | 1.0000 |
| no_correction | 0.7374 | 0.7293 | 0.2411 | 0.4881 | 0.5118 | 0.0000 |

What holds: trace hash-chain verifies every seed, tamper detected
(H7); thirds exact sum 0.9 (H8); self-knowing gate endpoints
full 1.0 / foreign 0.0 (H9), foreign gated do-no-harm (H4),
foreign open destroys acc to 0.5 (H5); locked thirds not worse
than rotating (H10). Observer diff 0.0.

FAILs kept H1/H2/H3/H6/H11/H12: ellipse thirds starve the future
correction — past+present drag (2/3 weight) plus tanh sharpening
locks wrong signs in; full acc = no_correction 0.7374, sym_error
even rises 0.5118 -> 0.5783, while symmetry_only reaches 0.9088
net 0.8140. Same family as v2.4 gate starvation: allocation must
follow correction confidence, not fixed thirds, when present is
damaged. No tuning on scored seeds. Next falsifiable candidate
(fresh seeds): confidence-dosed future weight (future share rises
where mirror pair disagrees), past only where it agrees with
future; thirds kept as identity/config, not correction dose.
Total v1.9-v3.5: 168/204, 36 FAILs kept. Local only, not pushed.

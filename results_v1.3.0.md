<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.3.0 — Inheritance repair (toy, FAILs kept)

Frozen prereg `prereg_v1.3.0.md` (SHA-256
`e3b3605e843c217933b5bdb166ff1081e76d12aa03ee37dfe6cc940199c95d0e`),
written before the new spawn modes were implemented and before any
scored arm ran; no pilot arm. Fresh paired seeds A 13110000+i /
B 13120000+i, n=96+96. Per-seed values, bootstrap CIs, sign-flip
p-values and Holm adjustment are in `results_v1.3.0.json`
(SHA-256
`b8f4ecb6a8cf8bb88380d1f8e530d61bd4a02469e81bd96489bce0f3bd38739c`).
Classical toy ONLY; no heredity/biology/brain/consciousness claim.
Local only, not pushed. Tests after this version: 115/115.

**Score: 6/11.** The repair works halfway: consensus + symmetry +
sharpening cuts the birth deficit from -0.159 to -0.077, but does
not reach the frozen near-lossless bar (-0.05). Raw averaging is
the informative failure: it improves child MSE a lot and makes
thresholded inheritance *worse*. Saturation restoration, not
averaging, is the active ingredient — exactly the preregistered
interpretation branch.

## Arm means (inheritance delta / spawn MSE delta / final cryst)

| Arm | Delta A | Delta B | MSE delta A/B | Final cryst A/B |
|---|---:|---:|---:|---:|
| legacy | -0.1586 | -0.1593 | +0.0225/+0.0227 | 0.8964/0.8974 |
| symmetry (raw) | -0.1586 | -0.1595 | +0.0101/+0.0102 | 0.8967/0.8981 |
| consensus (raw) | -0.2366 | -0.2371 | -0.1180/-0.1174 | 0.8977/0.8987 |
| consensus+symmetry (raw) | -0.2314 | -0.2318 | -0.1203/-0.1198 | 0.8979/0.8989 |
| consensus+symmetry+sharpen (CS) | -0.0766 | -0.0776 | -0.1443/-0.1432 | 0.8983/0.8992 |
| legacy mutation 0.05 | -0.0068 | -0.0067 | +0.0025/+0.0026 | 0.8965/0.8976 |
| exact copy (unscored) | 0.0000 | 0.0000 | 0.0000/0.0000 | 0.8965/0.8978 |
| CS + pin inherit | -0.0787 | -0.0805 | -0.1472/-0.1460 | 0.8987/0.8999 |

All arms: 20.0 spawns, 24 bubbles final, mean max generation
2.52/2.46, D_final 0.999 (saturated, stated).

## Hypotheses (bar both splits + Holm p < 0.05, family H1-H10)

| ID | Contrast | A | B | Pooled 95% CI | Holm p | Verdict |
|---|---|---:|---:|---|---:|---|
| H1 | CS - legacy delta >= +0.05 | +0.0820 | +0.0817 | [+0.0807, +0.0830] | 0.0005 | PASS |
| H2 | CS delta >= -0.05 | -0.0766 | -0.0776 | [-0.0785, -0.0756] | 1.0 | **FAIL** |
| H3 | consensus - legacy delta >= +0.02 | -0.0781 | -0.0779 | [-0.0799, -0.0761] | 1.0 | **FAIL** |
| H4 | symmetry - legacy delta >= +0.02 | -0.0000 | -0.0003 | [-0.0006, +0.0003] | 1.0 | **FAIL** |
| H5 | CS - raw consensus+symmetry >= +0.05 | +0.1548 | +0.1542 | [+0.1520, +0.1571] | 0.0005 | PASS |
| H6 | mutation 0.05 - legacy >= +0.05 | +0.1517 | +0.1525 | [+0.1515, +0.1528] | 0.0005 | PASS |
| H7 | CS - legacy final cryst >= -0.01 | +0.0019 | +0.0018 | [+0.0016, +0.0021] | 0.0005 | PASS |
| H8 | CS - legacy pairwise RMS <= -0.01 | -0.0048 | -0.0047 | [-0.0053, -0.0043] | 0.0005 | **FAIL** |
| H9 | legacy child delta +6 steps >= -0.02 | +0.0684 | +0.0688 | [+0.0677, +0.0695] | 0.0005 | PASS |
| H10 | pin inherit - CS child delta6 >= +0.005 | +0.0004 | -0.0006 | [-0.0009, +0.0007] | 1.0 | **FAIL** |
| H11 | observer diff == 0.0 exact | 0.0 | — | — | — | PASS |

## Reading, with the frozen warnings applied

- **Averaging denoises but de-crystallizes.** Raw consensus moves
  child MSE delta from +0.023 (legacy) to -0.118, yet birth
  crystallized falls further (-0.237 vs -0.159). The crystallized
  metric is a threshold at |x-h| < 0.20; shrinking amplitude
  toward the cross-bubble mean pulls saturated sites inside the
  threshold band's edge. MSE and thresholded inheritance are
  different estimands and must not be conflated.
- **Sharpening is the repair.** Fixed tanh(A_sym/0.35) restores
  saturation: delta -0.077, MSE delta -0.144, final cryst
  +0.0019 vs legacy. It recovers about half the legacy deficit at
  the same mutation sd=0.15. It does not reach near-lossless
  (H2 FAIL); mutation 0.05 nearly does (-0.007, H6 PASS), so most
  of the remaining deficit is mutation dose, not copy error.
- **Symmetry alone does nothing at birth** (H4 FAIL, effect
  ~0.000) although it halves spawn MSE delta (+0.010 vs +0.023):
  calibration already keeps parents near mirror-symmetric.
- **Diversity cost is real but below the frozen bar** (H8 FAIL):
  pairwise state RMS falls by 0.0048 (CI excludes 0, Holm
  p=0.0005) against a -0.01 bar. Report both: homogenization is
  measurable, smaller than preregistered.
- **Recovery was never the problem** (H9 PASS): legacy children
  are +0.068 above their parent's spawn-time crystallized after
  6 steps — re-crystallization overshoots because parents spawn
  at ~0.83 while the attractor sits at ~0.90. Birth loss and
  recovery are separate quantities.
- **Pin inheritance does not help delayed recovery** (H10 FAIL,
  effect ~0.000). Carrier-mask identity is not the bottleneck.
- **Leakage/ceiling warnings stand:** consensus uses target signs
  `h_j` that the dynamics already use, so this is repair inside a
  target-known toy. Final cryst/D are saturated; H7 is a weak
  non-inferiority test by construction. Zero external
  observations; nothing here is evidence about any physical
  system.

## Next falsifiable (not run, bars not set here)

1. Tau/mutation frontier: does a smaller tau or mutation-adaptive
   sharpening reach delta >= -0.05 without diversity collapse?
   Requires a new prereg; tau must not be tuned on these seeds.
2. Target-free consensus: replace `x_j*h_j` with sign-free
   alignment (e.g. parent-relative sign) to remove target leakage.
3. Ellipse allocation sweep with discovery/confirmation split —
   see `NEXT_EXPERIMENTS_RANKED.md`.
4. External withheld-seed replication of one primary claim —
   see `WITHHELD_SEED_REPLICATION.md`. Internal fresh seeds,
   however disciplined, are not external replication.

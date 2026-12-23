<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.5.0 — Crystallization synchronization, spooky symmetry correction, observer + calibration (toy, FAILs kept)

Frozen prereg `prereg_v1.5.0.md` (SHA-256
`8387d1b0d46e42925058c13b787faad41544793668234c50da4ced10ab048652`),
written before v1.5.0 mechanisms were implemented and before any
scored arm ran; no pilot arm. Fresh paired seeds A 16110000+i /
B 16120000+i, n=96+96. Per-seed values, bootstrap CIs, sign-flip
p-values and Holm adjustment are in `results_v1.5.0.json`
(SHA-256
`a022638d06f34c2402b256a6579d29c038f220be24ef693390c11547d0cc7275`).
Classical toy ONLY; "spooky" is a metaphor label for correlated
classical phases, never an entanglement/nonlocality claim;
"flash" is an internal software repair cycle, never a visual
flash. Local only, not pushed. Prior scores unchanged
(v1.3.0 6/11, v1.4.0 9/11, FAILs kept).

**Score: 8/13.** Gentle no-sharpen flash as primary spawn
survives the added corrections: release delta -0.018/-0.018
(bar -0.05), novelty 0.138 (92% retention), success 0.82/0.81.
Symmetry correction halves symmetry error (0.039 -> 0.017).
Observer diff exactly 0.0, proper CHSH S = 2.000 in every
arm/split (classical ceiling saturated, wave correlator 2.826
unscored), calibrator accepts frozen bars and rejects moved
bar / acceptance claim / nonzero observer diff with named
reasons. But synchronization as frozen FAILs: primary
dispersion is *worse* than gentle (H4), lag improvement is
real but far below the -0.5-step bar (H5), phase-spread
improvement -0.0047 misses the -0.005 bar (H7, kept), the sync
gate is decorative (H8), and diversity loss -0.035 breaches
the -0.02 guardrail (H10) — sync coupling homogenizes.

## Arm means (delta / novelty / success / final / dispersion / lag / symerr / phase spread / pairwise)

| Arm | Delta A/B | Novelty | Success | Final A/B | Disp A/B | Lag A/B | Symerr | PhSpread A/B | Pairwise A/B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| legacy | -0.161/-0.160 | 0.150 | 0.000 | 0.899/0.899 | 0.017/0.016 | 0.88/0.85 | 0.044 | 0.026/0.025 | 1.064/1.065 |
| gentle (control) | -0.027/-0.027 | 0.141 | 0.81/0.80 | 0.901/0.901 | 0.017/0.017 | 0.89/0.85 | 0.039 | 0.026/0.024 | 1.059/1.060 |
| primary | -0.018/-0.018 | 0.138 | 0.82/0.81 | 0.899/0.898 | 0.018/0.019 | 0.71/0.77 | 0.017 | 0.021/0.020 | 1.029/1.030 |
| sync_only (unscored) | -0.013/-0.013 | 0.137/0.136 | 0.83/0.84 | 0.901/0.901 | 0.015/0.016 | 0.74/0.72 | 0.034 | 0.020/0.018 | 1.027/1.027 |
| symcorr_only (unscored) | -0.030/-0.030 | 0.143/0.142 | 0.78/0.78 | 0.897/0.897 | 0.021/0.021 | 0.79/0.75 | 0.020 | 0.028/0.026 | 1.062/1.062 |
| primary_open | -0.015/-0.015 | 0.139 | 0.82/0.82 | 0.899/0.898 | 0.019/0.018 | 0.65/0.62 | 0.017 | 0.020/0.020 | 1.028/1.029 |
| flash_auto (sharpened) | +0.045/+0.044 | 0.110/0.111 | 0.98/0.98 | 0.901/0.901 | 0.017/0.017 | 0.88/0.85 | 0.040 | 0.025/0.024 | 1.059/1.060 |

Phase visibility 0.9996-0.9998 all arms (saturated, shared
target common cause). Proper CHSH S = 2.000 every arm/split;
unscored wave correlator 2.826-2.827 (cosine-correlator flaw,
v0.4.0 — proves nothing nonlocal).

## Hypotheses (bar both splits + Holm p < 0.05, family H1-H10)

| ID | Contrast | A | B | Pooled 95% CI | Holm p | Verdict |
|---|---|---:|---:|---|---:|---|
| H1 | primary delta >= -0.05 | -0.0178 | -0.0184 | [-0.0197, -0.0165] | 0.0005 | PASS |
| H2 | novelty >= 0.12 | 0.1376 | 0.1378 | [0.1369, 0.1385] | 0.0005 | PASS |
| H3 | success >= 0.70 | 0.8188 | 0.8130 | [0.8078, 0.8234] | 0.0005 | PASS |
| H4 | primary-gentle dispersion <= -0.005 | +0.0016 | +0.0017 | [+0.0013, +0.0021] | 1.0 | **FAIL** |
| H5 | primary-gentle lag <= -0.5 | -0.1771 | -0.0833 | [-0.2292, -0.0312] | 1.0 | **FAIL** |
| H6 | primary-gentle symerr <= -0.01 | -0.0222 | -0.0222 | [-0.0224, -0.0220] | 0.0005 | PASS |
| H7 | primary-gentle phase spread <= -0.005 | -0.0047 | -0.0046 | [-0.0051, -0.0041] | 1.0 | **FAIL** |
| H8 | gated-open sync final >= +0.002 | -0.0001 | -0.0002 | [-0.0005, +0.0003] | 1.0 | **FAIL** |
| H9 | primary-flash_auto novelty >= +0.02 | +0.0274 | +0.0270 | [+0.0262, +0.0281] | 0.0005 | PASS |
| H10 | primary-legacy pairwise >= -0.02 | -0.0355 | -0.0354 | [-0.0366, -0.0344] | 1.0 | **FAIL** |
| H11 | observer diff == 0.0 exact | 0.0 | — | — | — | PASS |
| H12 | proper CHSH S <= 2 all arms | 2.000 | 2.000 | — | — | PASS |
| H13 | calibrator discipline | accept frozen; reject moved/acceptance/observer | — | — | — | PASS |

## Reading, with the frozen warnings applied

- **Gentle primary holds.** No-sharpen flash + corrections
  keeps delta -0.018 (past near-lossless), novelty 92%,
  success 0.82, and +0.027 novelty over sharpened flash_auto
  (H9 PASS) — the gentle frontier is real in this toy.
  Sync-only (unscored) has the best gentle delta (-0.013);
  symcorr-only slightly worsens delta (-0.030).
- **Synchronization FAILs as frozen.** The two corrections
  fight on dispersion: sync-only improves it (0.015/0.016 vs
  gentle 0.017), symcorr-only worsens it (0.021), primary net
  +0.0017 worse (H4 FAIL). Lag spread improves only
  -0.13 pooled against a -0.5 bar — initial bubbles cross
  within ~0.9 steps already, so the bar was unreachable at
  this scale (H5 FAIL, bar not moved). Phase spread improves
  -0.0047, just short of -0.005 (H7 FAIL kept; visibility
  saturated 0.9998, common-cause ceiling as frozen).
- **Gate decorative again, diversity breached.** Gated vs
  open sync differs -0.0001 (H8 FAIL, same reading as spawn
  gate v1.4.0 H8). Pairwise RMS falls -0.035 vs legacy
  (H10 FAIL): at kappa=0.10 every step, synchronization is
  partly homogenization in disguise, per the frozen branch.
- **Spooky ceiling, observer, calibrator clean.** Proper
  CHSH S = 2.000 everywhere — saturation of a classical
  ceiling, never entanglement evidence; wave correlator
  2.826 unscored. Observer diff 0.0 exact, write raises.
  Calibrator rejects moved bar (`moved_bar:H1:-0.05->-0.1`),
  acceptance claim, and nonzero observer diff by name.
- **Leakage/ceiling warnings stand:** sync consensus and
  spawn reference use target signs `h` the dynamics already
  use; zero external observations; nothing here is evidence
  about any physical system.

## Next falsifiable (not run, bars not set here)

1. Sync-only gentle primary with kappa frontier under
   discovery/confirmation split; diversity-priced kappa.
2. Symmetry correction at spawn only (not every step) to
   keep symerr gain without dispersion cost.
3. Lag endpoint at finer scale (continuous crossing time)
   before any new lag bar is frozen.
4. External withheld-seed replication —
   `WITHHELD_SEED_REPLICATION.md`. Internal fresh seeds are
   not external replication.

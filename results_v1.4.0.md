<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.4.0 — Sequential flash auto-crystallization (toy, FAILs kept)

Frozen prereg `prereg_v1.4.0.md` (SHA-256
`522f970e76f21261d5131551f6b2b62ddb22eacf93904fbcc0b96da96e2a167d`),
written before flash spawn modes were implemented and before any
scored arm ran; no pilot arm. Fresh paired seeds A 15110000+i /
B 15120000+i, n=96+96. Per-seed values, bootstrap CIs, sign-flip
p-values and Holm adjustment are in `results_v1.4.0.json`
(SHA-256
`88086b18d816a3cee3b3b43999233e222a663b89732b67dbc26e236eb68fd979`).
Classical toy ONLY; "flash" is an internal software repair cycle,
never a visual flash; no heredity/biology/brain/consciousness/
entrainment claim. Local only, not pushed. The v1.3.0 score
(6/11) and its FAILs are unchanged; v1.4.0 is a new mechanism
scored on new seeds, not a re-score.

**Score: 9/11.** Sequential flash incubation with an
auto-crystallization stop repairs release inheritance far past
the unmoved near-lossless bar (delta +0.044/+0.045 vs bar -0.05;
raw pre-flash delta -0.079/-0.077, the CS estimand) in ~1.06
flashes, retaining novelty RMS 0.110 (73% of mutation RMS).
But the two mechanism-attribution hypotheses FAIL: the gate is
decorative at spawn (H8), and sham self-sharpening with no
consensus and no gate does *better* than gated flash (H9).
The flash works; the reason it works is saturation restoration
applied sequentially, not gated help. That is the frozen
interpretation branch, reported as such.

## Arm means (release delta / raw delta / novelty / flashes / success)

| Arm | Delta A/B | Raw A/B | Novelty A/B | Flashes | Success A/B |
|---|---:|---:|---:|---:|---:|
| legacy | -0.160/-0.160 | -0.160/-0.160 | 0.150/0.150 | 0 | 0.000/0.000 |
| cs (v1.3.0 one-shot) | -0.081/-0.079 | -0.081/-0.079 | 0.150/0.150 | 0 | 0.061/0.062 |
| flash_auto | +0.044/+0.045 | -0.079/-0.077 | 0.110/0.110 | 1.07/1.06 | 0.982/0.982 |
| flash_fixed6 | +0.094/+0.097 | -0.079/-0.077 | 0.043/0.043 | 6.00 | 0.981/0.981 |
| flash1 (unscored) | +0.049/+0.051 | -0.080/-0.078 | 0.103/0.103 | 1.00 | 0.940/0.942 |
| flash_open | +0.043/+0.045 | -0.081/-0.079 | 0.097/0.097 | 1.11/1.10 | 0.977/0.978 |
| flash_no_symmetry (unscored) | +0.043/+0.045 | -0.079/-0.077 | 0.111/0.111 | 1.09/1.07 | 0.978/0.980 |
| flash_no_sharpen (unscored) | -0.028/-0.027 | -0.078/-0.076 | 0.141/0.141 | 1.98/1.93 | 0.798/0.804 |
| flash_sham | +0.050/+0.051 | -0.081/-0.079 | 0.107/0.107 | 0.97/0.96 | 1.000/1.000 |

Final crystallized ~0.900 all arms (saturated, stated); pairwise
RMS flash_auto 1.060 vs legacy 1.066; spawn MSE delta flash_auto
-0.175/-0.178 vs CS -0.139/-0.143, sham -0.144/-0.149;
20.0 spawns, D_final 0.999 all arms.

## Hypotheses (bar both splits + Holm p < 0.05, family H1-H10)

| ID | Contrast | A | B | Pooled 95% CI | Holm p | Verdict |
|---|---|---:|---:|---|---:|---|
| H1 | flash delta >= -0.05 | +0.0439 | +0.0453 | [+0.0435, +0.0457] | 0.0005 | PASS |
| H2 | flash - cs delta >= +0.02 | +0.1244 | +0.1239 | [+0.1230, +0.1253] | 0.0005 | PASS |
| H3 | success >= 0.80 | 0.9818 | 0.9818 | [0.9779, 0.9857] | 0.0005 | PASS |
| H4 | novelty >= 0.075 | 0.1096 | 0.1098 | [0.1090, 0.1104] | 0.0005 | PASS |
| H5 | flashes <= 3 | 1.069 | 1.057 | [1.044, 1.084] | 0.0005 | PASS |
| H6 | flash - legacy final >= -0.01 | +0.0019 | +0.0024 | [+0.0018, +0.0024] | 0.0005 | PASS |
| H7 | flash - legacy pairwise >= -0.01 | -0.0053 | -0.0059 | [-0.0061, -0.0051] | 0.0005 | PASS |
| H8 | gated - open delta >= +0.005 | +0.0007 | -0.0000 | [-0.0002, +0.0009] | 0.185 | **FAIL** |
| H9 | flash - sham delta >= +0.01 | -0.0058 | -0.0060 | [-0.0066, -0.0053] | 1.0 | **FAIL** |
| H10 | auto - fixed6 novelty >= +0.02 | +0.0665 | +0.0670 | [+0.0657, +0.0678] | 0.0005 | PASS |
| H11 | observer diff == 0.0 exact | 0.0 | — | — | — | PASS |

## Reading, with the frozen warnings applied

- **Sequential beats one-shot, at bounded cost.** One partial
  flash cycle (lambda=0.35) overshoots the auto threshold
  (parent-0.02) most of the time: success 0.982, mean 1.06
  flashes, release delta +0.045. Novelty retention is 73%
  (0.110/0.150, H4 PASS) and diversity loss vs legacy is
  -0.0056, inside the -0.01 guardrail (H7 PASS). This is not
  exact copy in disguise; fixed-6 incubation is (novelty 0.043,
  29% retention) and auto-stop buys +0.067 novelty over it
  (H10 PASS).
- **But attribution FAILs: it is saturation, not gated help.**
  Sham self-sharpening — no consensus, no gate, reference from
  the child itself — reaches delta +0.050/+0.051, success 1.000,
  fewer flashes (0.97), similar novelty (0.107). Gated flash is
  *worse* by -0.006 (H9 FAIL, CI excludes 0). Gated vs open
  reference differs by +0.0004 pooled (H8 FAIL): misaligned
  consensus sites are too rare to matter at spawn. Symmetry in
  the reference also does nothing (unscored no-symmetry arm
  +0.043/+0.045 ≈ flash_auto), consistent with v1.3.0 H4.
- **Sharpening remains the active ingredient, now sequential.**
  No-sharpen flash (unscored) needs ~1.96 flashes, succeeds
  0.80, delta -0.028 — still past near-lossless, with the best
  novelty retention (0.141, 94%). It is the gentlest repair
  measured here and the natural next primary candidate, but no
  bar was frozen for it in v1.4.0 and none is claimed.
- **Release delta is incubation-inclusive.** Raw pre-flash delta
  (-0.079/-0.077) is reported beside release delta everywhere;
  "birth" was not silently redefined. The child spends ~1 extra
  internal cycle before release; final crystallized and
  child_delta_6 barely move (saturation).
- **Leakage/ceiling warnings stand:** references use target
  signs `h_j` the dynamics already use (sham uses `h_c` too);
  repair inside a target-known toy, not target-free heredity.
  Zero external observations; nothing here is evidence about
  any physical system.

## Next falsifiable (not run, bars not set here)

1. No-sharpen sequential flash as primary: does gentle gated
   consensus (novelty 94%) beat sham on MSE/novelty frontier
   under frozen bars? New prereg, fresh seeds.
2. Target-free flash: reference without `h` (parent-relative
   sign) to remove target leakage; sham predicts most of the
   effect survives saturation alone.
3. Lambda frontier with discovery/confirmation split — lambda
   must not be tuned on these seeds.
4. External withheld-seed replication — see
   `WITHHELD_SEED_REPLICATION.md`. Internal fresh seeds are
   not external replication.

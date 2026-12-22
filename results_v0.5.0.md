<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.5.0 — results (legitimate repair + scaling/fluidity)

Classical toy only; no entanglement, autonomy, or nature claim. FAILs kept, bars frozen in `prereg_v0.5.0.md` before any scored arm ran, bars unchanged from v0.4.0 (residual ≤ 0.10, MI ≥ +0.010 nats, cryst ≥ 0.85). Pilot seeds 990000s disclosed in prereg, excluded. Fresh paired seeds 5410000s/5420000s (n=96+96), three arms + gated ablation; scaling seeds 5430000s/5440000s. Mechanisms: ellipse locked after one cycle, symmetry projection, inertia cooling after lock. v0.4.0 H2/H3 FAILs remain in the record — v0.5.0 corrects the observables (full-cycle return: the drive is not half-period invariant; transient conditional MI: final MI is common-cause dominated) and adds mechanisms, it does not re-score v0.4.0.

**Score: 9/10**

| Hypothesis | Bar | Primary | Robustness | Verdict |
|---|---|---|---|---|
| H1 gated cryst | >= 0.85 | 0.8681 | 0.8676 | PASS |
| H2 full-cycle residual gated (open 0.1940/0.1976) | <= 0.10 and < open | 0.0625 | 0.0602 | PASS |
| H3 transient conditional MI gated − uncoupled | >= +0.010, > 3 SE | +0.0210 (SE 0.0015) | +0.0246 (SE 0.0015) | PASS |
| H4 visibility gated (open 0.8875/0.8809) | >= 0.707, > open+0.10 | 0.9995 | 0.9996 | PASS |
| H5 proper CHSH S all arms | <= 2 | uncoupled 2.000, open 1.701, gated 2.000 | uncoupled 2.000, open 1.590, gated 2.000 | PASS |
| H6 gated − uncoupled cryst | >= +0.030 | +0.1260 | +0.1226 | PASS |
| H7 mechanism full-cycle gain vs ablation | >= 0.05 | +0.1036 | +0.1055 | PASS |
| H8 long horizon 400 steps cryst / last50 / bubbles / gen | >=0.80/0.80/24/3 | 0.8714/0.8707/24/2.69 | 0.8683/0.8688/24/2.69 | FAIL |
| H9 cap scaling 12→96 cryst / gen / time-per-bubble-step ratio | within 0.06 / +1 gen / <=2x | 0.8694→0.8711 / 2.69→4.56 / 0.88x | — | PASS |
| H10 one bubble → cap48 bubbles/gen/cryst | 48 / >=4 / >=0.80 | 48/5.00/0.8703 | 48/5.00/0.8697 | PASS |

Cap scaling (steps=120, this machine): cap 12: cryst 0.8694, gen 1.94, 0.115s/run, 80µs/bubble-step, 14.4ms/spawn; cap 24: cryst 0.8712, gen 2.69, 0.193s/run, 67µs/bubble-step, 9.7ms/spawn; cap 48: cryst 0.8711, gen 3.62, 0.382s/run, 66µs/bubble-step, 8.7ms/spawn; cap 96: cryst 0.8711, gen 4.56, 0.808s/run, 70µs/bubble-step, 8.8ms/spawn. Arrays are O(cap × membranes × 16 × 16); partner coupling is a mean over bubbles, so compute is linear in cap by construction and measured near-linear.

Unscored: half-period PT gated 0.0488/0.0471 (was 0.342 in v0.4.0 protocol); transfer entropy gated−uncoupled +0.0061/+0.0064 nats; final residual MI gated 0.1645 vs uncoupled 0.1757 (common-cause dominated, as diagnosed); symmetry error gated 0.0000 (0 by projection, stated not scored); ablation cryst 0.9131/0.9132 vs mechanism gated 0.8681/0.8676 (projection costs cryst, buys exact symmetry + stationary return). Observer diff 0.0 exact.

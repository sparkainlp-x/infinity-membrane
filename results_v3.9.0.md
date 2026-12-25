<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.9.0 — double symmetry correction (11/12)
Classical toy only. Double symmetry = source averaged over
both mirror axes (D2 group). Target exactly doubly symmetric
by construction (random quadrant mirrored, disclosed).
Observer noise sigma=0.3 read-only. No nature claim. Prereg
frozen before code/run, seeds 20391000+i / 20392000+i,
n=128, ceiling bars. Jean: double symmetry correction.

| mode | sign_acc | net | sym_lr | sym_ud | gate | crystal |
|---|---|---|---|---|---|---|
| double | 0.9387 | 0.8728 | 0.0140 | 0.0150 | 1.0000 | 1.0000 |
| single_lr | 0.9103 | 0.8163 | 0.0104 | 0.3229 | 1.0000 | 0.8406 |
| single_ud | 0.9388 | 0.8731 | 0.2125 | 0.0114 | 1.0000 | 0.8977 |
| sequential | 0.9387 | 0.8728 | 0.0140 | 0.0150 | 1.0000 | 1.0000 |
| sham | 0.7383 | 0.4735 | 0.6439 | 0.7530 | 0.0906 | 0.4311 |
| foreign_gated | 0.6911 | 0.3804 | 0.4917 | 0.5722 | 0.2810 | 0.5887 |
| foreign_open | 0.5000 | 0.0002 | 0.0070 | 0.0074 | 1.0000 | 1.0000 |
| no_correction | 0.7369 | 0.4714 | 0.6826 | 0.7938 | 0.0000 | 0.4243 |
| double_obs | 0.9387 | 0.8728 | 0.0140 | 0.0150 | 1.0000 | 1.0000 |

What holds: double axis closes BOTH symmetry errors
(0.0140/0.0150 vs no-correction 0.6826/0.7938); each single
axis leaves the other axis broken (single_lr sym_ud 0.3229,
single_ud sym_lr 0.2125) — that is what the second mirror
buys. Sequential lr-then-ud equals simultaneous D2 average
exactly here (state_diff 0.0). Sham loses (0.7383 ~ no
correction), seed B replicates (double 0.9399). Observer
read-only state_diff exactly 0.0, est_err 0.0 (saturated:
4-read denoised mean at sigma 0.3, disclosed). Trace
hash-chain verifies, tamper detected.

FAIL kept H7: foreign_gated is NOT do-no-harm here — gate
ends at 0.2810 (bar <= 0.10), acc 0.6911 below no-correction
0.7369. Mechanism: gate alignment is measured against the
CURRENT state on calibration rows; foreign deposit pulls the
state toward the foreign source, agreement rises, gate opens
further — a self-confirming gate. Prior versions' foreign
arms did not expose this because their source/state geometry
differed. Next falsifiable: gate alignment frozen against
the INITIAL calibration state (or a held reference), fresh
seeds; foreign harm should return to do-no-harm.

Caveats: single_ud matches double on acc/net (0.9388/0.8731)
— second axis buys symmetry completeness, not accuracy, in
this geometry (calibration rows make ud the stronger axis,
disclosed). Crystal saturates 1.0000 in double arms.
Total v1.9-v3.9: 214/252, 38 FAILs kept. Tests 263/263.
Local only, not pushed.

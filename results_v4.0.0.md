<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v4.0.0 — calibrator + double symmetry 3-way (9/12)
Classical toy only. Frozen initial calibration reference,
3 column bands median gate, inserted at source / serpentine
/ crystal-lock sites; D2 double-symmetry source. No nature
claim. Prereg frozen before code/run, seeds 20401000+i /
20402000+i, n=128, ceiling bars. Jean: insert calibrator +
double symmetry correction 3 way everywhere it bugs.

| mode | sign_acc | net | sym_lr | sym_ud | gate | crystal |
|---|---|---|---|---|---|---|
| full | 0.9270 | 0.8493 | 0.0120 | 0.0123 | 0.9948 | 0.9722 |
| full_corrupt | 0.9302 | 0.8557 | 0.0128 | 0.0132 | 0.9982 | 0.9888 |
| pooled_corrupt | 0.9336 | 0.8625 | 0.0105 | 0.0108 | 0.5537 | 0.9996 |
| foreign_frozen3 | 0.7064 | 0.4098 | 0.5283 | 0.6288 | 0.0883 | 0.0625 |
| foreign_live | 0.7040 | 0.4063 | 0.5287 | 0.6295 | 0.2031 | 0.1976 |
| foreign_open | 0.4956 | -0.0086 | 0.0088 | 0.0091 | 1.0000 | 0.9784 |
| sham | 0.7402 | 0.4765 | 0.6373 | 0.7517 | 0.0442 | 0.0276 |
| single_lr | 0.8891 | 0.7739 | 0.0116 | 0.3612 | 0.9930 | 0.8002 |
| no_serpentine | 0.9338 | 0.8631 | 0.0138 | 0.0149 | 1.0000 | 1.0000 |
| no_correction | 0.7374 | 0.4726 | 0.6637 | 0.7791 | 0.0000 | 0.0000 |
| full_obs | 0.9270 | 0.8493 | 0.0120 | 0.0123 | 0.9948 | 0.9722 |

What holds: frozen calibrator cuts the self-confirming gate
growth — foreign gate 0.0883 frozen vs 0.2031 live in the
same run (H3 bug reproduction passes; v3.9 live ended
0.2810). 3-way median is fault-tolerant: with band 2
corrupted, gate stays 0.9982 vs pooled 1-way 0.5537 (H4),
acc preserved. Double symmetry closes both axes
(0.0120/0.0123 vs nocorr 0.6637/0.7791); single_lr leaves
sym_ud 0.3612 (H5). Sham loses, foreign_open destroys net,
observer state_diff exactly 0.0, est_err 0.0001, trace
hash-chain verifies, tamper detected. Crystal lock now
requires calibrator gate > 0.5, so no_correction crystal
is 0.0000 by construction (disclosed change from v3.9).

FAILs kept (3):
H2 foreign do-no-harm STILL not achieved: gate 0.0883
passes <= 0.10 but acc 0.7064 is below nocorr 0.7374
- 0.01. A small constant leak over 12 steps accumulates
under tanh sharpening; freezing stops gate GROWTH, it
does not zero the leak. Live acc 0.7040 barely worse —
harm saturates early.
H11 serpentine insertion hurts slightly here: full 0.9270
vs no_serpentine 0.9338, missing the non-inferiority bar
by 0.0002. Own-field elasticity is redundant once D2
double symmetry + frozen gate are in.
H12 seed B replicates H1/H6 but foreign gate 0.1023
exceeds 0.10 and acc 0.7046 harms — same H2 mechanism.
Next falsifiable (fresh seeds, no tuning on scored):
cumulative deposit budget / gate-squared dosing / wider
deadband for the frozen calibrator; drop or re-dose
serpentine when D2 source present.
Total v1.9-v4.0: 223/264, 41 FAILs kept. Tests 267/267.
Local only, not pushed. README/CITATION/MANIFEST stale at
v3.8 push effd88b, update at next Push if Jean says Push.

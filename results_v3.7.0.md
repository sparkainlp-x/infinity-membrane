<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.7.0 — crystallization serpentine + cascade flash holographic copy (12/12)
Classical toy only. Crystallization = locking confident
mirror-agreeing sites; cascade flash = serpentine segments
deposit in sequence; holographic copy = 3 noisy copies mean
rebuilt. No nature claim. Prereg frozen before code/run,
seeds 20371000+i / 20372000+i, n=128, ceiling bars.

| mode | sign_acc | kept | lost | net | sym_error | gate | crystal |
|---|---|---|---|---|---|---|---|
| full | 0.9082 | 0.9035 | 0.0913 | 0.8122 | 0.0115 | 1.0000 | 0.9998 |
| no_crystal | 0.9082 | 0.9022 | 0.0906 | 0.8116 | 0.0329 | 0.9997 | 0.0000 |
| no_cascade | 0.9054 | 0.8983 | 0.0926 | 0.8057 | 0.0248 | 1.0000 | 0.8084 |
| no_holo | 0.9108 | 0.9060 | 0.0887 | 0.8173 | 0.0091 | 1.0000 | 1.0000 |
| symmetry_only | 0.9108 | 0.9062 | 0.0888 | 0.8174 | 0.0000 | 1.0000 | 1.0000 |
| sham | 0.7414 | 0.7359 | 0.2551 | 0.4807 | 0.6241 | 0.0678 | 0.6613 |
| sham_ungated | 0.7603 | 0.7500 | 0.2310 | 0.5190 | 0.4866 | 0.0537 | 0.7079 |
| foreign_gated | 0.7407 | 0.7370 | 0.2581 | 0.4789 | 0.6682 | 0.0000 | 0.6598 |
| foreign_open | 0.5008 | 0.4982 | 0.4964 | 0.0017 | 0.0139 | 1.0000 | 0.9993 |
| no_correction | 0.7407 | 0.7325 | 0.2382 | 0.4943 | 0.5075 | 0.0000 | 0.0000 |

What holds: SHAM PURITY FIXED — gating serpentine stiffness by
source alignment in control arms leaves sham acc 0.7414 ≈
no_correction 0.7407 (H4), foreign_gated exactly 0.7407 (H5),
and v3.6 H3 retest passes: full 0.9082 >= sham + 50% gap.
Leak measured directly: sham_ungated (v3.6 behaviour) acc
0.7603, +0.0189 over pure sham. Cascade flash adds +0.0065 net
over no_cascade. Crystallization locks 99.98% of sites, net
+0.0006 vs no_crystal, sym_error 0.0329 -> 0.0115. Trace
hash-chain verifies, tamper detected; seed B replicates
0.9060 vs 0.7397. Observer diff 0.0. Tests 255/255.

Honest caveats kept: holographic copy slightly HURTS here —
no_holo net 0.8173 > full 0.8122 (within H8 do-not-hurt
tolerance; 8% copy flips are pure noise when source is already
clean — copy redundancy only pays under source corruption,
untested). Crystal_frac saturates ~1.0 in every active arm,
so locking is near-tautological at threshold 0.92 after tanh
sharpening; it preserves, does not repair. Symmetry_only still
edges full on net. Calibration rows undamaged by construction.
Next falsifiable: holographic copy under corrupted source
(copy flip frontier), crystal threshold sweep with wrong-lock
rate, cascade segment count.
Total v1.9-v3.7: 191/228, 37 FAILs kept. Local only, not pushed.

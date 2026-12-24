<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.8.0 — plasticity/silence schedule optimization

Classical toy ONLY. Neuroplasticity/microgravity/silence/brain =
metaphor labels. NO claim about brains, neurons, neurogenesis,
medicine, or living systems. Prereg frozen, seeds
20110000+i/20120000+i, n=128. Local, not pushed.
**Score 12/12, tests 224/224, observer diff 0.0.**

| mode | kept | lost | net |
|---|---|---|---|
| full challenge→reorg→silence | 0.6072 | 0.0132 | **0.5940** |
| no_challenge (uniform) | 0.5869 | 0.0115 | 0.5753 |
| no_correction | 0.5072 | 0.0909 | 0.4163 |
| no_silence (continuous noise) | 0.3538 | 0.0154 | 0.3384 |
| sham reorganization | 0.3151 | 0.0269 | 0.2882 |
| silence_only | 0.2686 | 0.0074 | 0.2612 |
| continuous_foreign | 0.4955 | 0.2611 | 0.2344 |

Seed set B replicates (full net 0.5948).

## What to optimize (in sim only)
1. **Schedule order matters most:** challenge → need-gated
   reorganization → silence/rest consolidation is best net.
2. **Silence is a gate, not a repair:** silence_only lowest lost
   (0.0074, do-no-harm) but kept collapses 0.2686 — smoothing
   decays amplitude without reorganization first. Rest after
   repair, not instead of repair.
3. **Continuous input during consolidation hurts:** no_silence
   net 0.3384 vs full 0.5940; continuous foreign worst lost
   0.2611. Protect the rest window from foreign help.
4. **Challenge targeting is marginal:** full beats uniform
   no_challenge by only +0.0187 net — mismatch detection helps
   a little, neighbour consensus does most work (disclosed).
5. Sham loses: sign alignment is mechanism, not activity amount.

Next falsifiable: silence duration/gain sweep, interleaved
rest vs single block, mismatch magnitude frontier, amplitude-
preserving consolidation (fix silence_only decay). Fresh seeds.
Prior FAILs untouched; total v1.9–v2.8: 99/120, 21 FAILs kept.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.1.0 — Symmetry corrects the curve, holographic crystal imprint, 3-way events

Classical toy ONLY. "Imprint" = reference stored as 3 noisy
distributed copies, majority reconstruction; "curve bent" = row-wise
rolls of the loop pattern. No claim about nature, real crystals,
physical holography, DNA, brains, or living systems. Design frozen
in `prereg_v2.1.0.md` before any scored run; no pilot; fresh paired
seeds A `19410000+i`, B `19420000+i`, i=0..63 (n=128). Local only,
not pushed. Tests: **177/177** (7 new).

## Score: 10/12 — H1 and H3 FAIL, kept

| mode | damage | kept | lost | sym_error | cryst |
|---|---|---|---|---|---|
| sym_imprint (3-way) | 0.1930 | 0.7443 | 0.1202 | 0.5322 | 0.8070 |
| no_correction | 0.1562 | 0.7809 | 0.1448 | 0.6247 | 0.8438 |
| sham (shuffled imprint) | 0.5160 | 0.4498 | 0.3656 | 0.9483 | 0.4840 |
| sym_only | 0.3125 | 0.6361 | 0.0001 | 0.0000 | 0.6875 |
| imprint_raw | 0.1930 | 0.7443 | 0.1202 | 0.5322 | 0.8070 |
| one_event | 0.2840 | 0.6612 | 0.1879 | 0.7155 | 0.7160 |

Imprint accuracy: 3-way 0.8381 vs 1-event 0.7440 (+0.0941, H7
PASS); sham 0.5022 (chance). Observer diff exactly 0.0. Dose:
kept alpha=3.5 exceeds alpha=1.5 by +0.0496 (H9 PASS).

## Honest reading

- **H1/H3 FAIL:** strong correction (alpha=3.5) toward a 16%-wrong
  imprint flips good sites where curve and imprint disagree because
  the IMPRINT is wrong, not the curve. Bend damage was only 0.1562,
  so imprint errors cost more kept/damage than the bend did:
  kept 0.7443 < 0.7809 uncorrected, damage 0.1930 > 0.1562.
  Lost and symmetry error did improve (H2/H4 PASS).
- **Symmetry alone is not enough (H6 PASS):** sym_only reaches
  sym_error exactly 0.0000 — perfectly symmetric — but kept only
  0.6361: symmetric, yet the wrong curve. The imprint content
  matters (sham kept 0.4498, H5 PASS by +0.2945).
- **3-way works as memory (H7 PASS):** majority of 3 noisy copies
  reconstructs 0.8381 vs 0.7440 for one copy; one_event correction
  kept 0.6612 vs 3-way 0.7443.
- **Disclosed flaw:** the frozen symmetrization
  `sign(recon + fliplr(recon))`, ties keep recon, is the identity
  operation on ±1 patterns (mirror disagreement is always a tie),
  so sym_imprint == imprint_raw exactly and H8 passed trivially
  at 0.0. A real symmetry step must average the soft observations
  with their mirrors BEFORE the sign. That is a v2.2 candidate,
  with fresh seeds; nothing re-scored here.
- Next falsifiable candidate: soft-symmetrized imprint + gentler /
  confidence-gated alpha (correct only where all 3 events agree),
  which should stop imprint errors from flipping good sites.

Prior FAILs untouched. README/MANIFEST not updated (push-time).

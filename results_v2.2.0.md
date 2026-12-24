<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.2.0 — Synergy: sequential flash + wormhole portal

Classical toy ONLY. "Wormhole" = crossing-zone portal mask;
"flash" = sequential symmetry-pull repair cycle (no target used).
No claim about nature, real wormholes, spacetime, brains, or
living systems. Design frozen in `prereg_v2.2.0.md` before any
scored run; no pilot; fresh paired seeds A `19510000+i`,
B `19520000+i`, i=0..63 (n=128). Local only, not pushed.
Tests: **184/184** (7 new).

## Score: 4/12 — 8 FAILs kept

Damage first (all modes): open partner impulse E=1.5 through the
crossing zone; none-mode zone damage 0.6731, kept_loop 0.7448.

| mode | kept_loop | lost_loop | kept_zone | damage_zone |
|---|---|---|---|---|
| synergy_gated | 0.7527 | 0.0000 | 0.4651 | 0.6960 |
| synergy_open | 0.6747 | 0.0351 | 0.2571 | 0.7869 |
| flash_only | 0.7524 | 0.0000 | 0.4641 | 0.6970 |
| wormhole_only | 0.7452 | 0.0000 | 0.4489 | 0.6725 |
| none | 0.7448 | 0.0000 | 0.4478 | 0.6731 |
| sham_synergy | 0.8151 | 0.0000 | 0.6313 | 0.4932 |

Interaction (true synergy) = **-0.0001**. Observer diff exactly 0.0.
PASS: H4/H5 (gated beats open portal: kept +0.0780, damage
-0.0908), H11 observer, H12 geometry/damage sanity.

## Honest reading — why synergy failed here

- **No synergy (H1/H2/H3 FAIL):** synergy_gated kept 0.7527 ≈
  flash_only 0.7524; interaction -0.0001, not super-additive.
  The two mechanisms do not feed each other in this design.
- **Damage is amplitude loss, not sign flip:** lost_loop = 0.0000
  in every gated/none mode — the E=1.5 impulse weakens |x| at the
  crossing (cryst damage 0.67) without flipping signs, so there
  is little wrong-sign pattern for a gate to filter or repair
  (H7/H8/H10 FAIL).
- **Gated wormhole deposits where help is not needed:** the gate
  passes partner amplitude only where partner already aligns
  with h — sites where the receiver is already strong. Weakened
  sites get ~nothing. Wormhole_only kept_zone 0.4489 vs none
  0.4478 (+0.0011).
- **Sham wins (H6 FAIL, disclosed):** sign-shuffled sham kept
  0.8151, damage 0.4932 — shuffling signs then gating deposits
  aligned amplitude on weakened sites by chance (~half the
  zone), which is exactly the repair the true partner cannot
  deliver through this gate. The sham is not a null here; it
  exposes that the gate + deposit rule, not partner content,
  limits repair.
- **Flash alone is weak (H9 FAIL):** +0.0076 over none; pulling
  toward the mirror-symmetric component spreads pattern but
  adds no aligned amplitude.
- What did hold: **gate protects** — open portal + flash is
  clearly worst (kept 0.6747, lost 0.0351, damage 0.7869).
  Bubble + gate still stops bad help; it just does not repair
  amplitude damage by itself.
- Next falsifiable candidate (new version, fresh seeds):
  need-gated deposit — portal delivers aligned amplitude
  preferentially where receiver is weak (|x| small) and source
  is aligned, plus sign-flipping damage dose so lost > 0;
  sham must then lose. Nothing re-scored here.

Prior FAILs untouched. README/MANIFEST not updated (push-time).

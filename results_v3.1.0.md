<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.1.0 — need-gated flash x portal (11/12, H3 FAIL kept)
Classical toy only. Prereg frozen, seeds 20231000+i/20232000+i n=128.
| arm | kept_zone | lost_zone | net_zone |
|---|---|---|---|
| portal_only | **0.4890** | 0.0657 | **0.4233** |
| both | 0.4386 | **0.0197** | 0.4189 |
| sham_both | 0.3382 | 0.0546 | 0.2836 |
| open_both | 0.3155 | 0.1012 | 0.2143 |
| none | 0.2452 | 0.1999 | 0.0453 |
| flash_only | 0.2015 | 0.1605 | 0.0410 |
Fixed vs v2.2: sham now LOSES (0.3382 < both 0.4386), sign-flip
damage lost 0.1999 observable, need-addressed portal alone
+0.2438 kept over none, gate beats open. NOT fixed: true synergy
interaction -0.0065 (H3 FAIL) — flash trades kept for lost
(both lost 0.0197 lowest) but adds no net over portal alone.
Synergy scope-bound: mechanisms are substitutes, not multipliers,
in this toy. Final recovery saturates kept_final 0.9255 all arms
(v1.9 saturation reproduced, impact endpoint was right). Observer 0.0.

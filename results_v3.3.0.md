<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.3.0 — masked impulse + amp silence sweep (12/12)
Classical toy only. Prereg frozen, seeds 20251000+i/20252000+i n=128.
Masked impulse: interior_diff exactly 0.0 (unmasked 0.0474 flaw
reproduced), kept 0.7667 >= unmasked 0.7664 — fix costs nothing.
Sham masked kept 0.4210 loses. Amp-preserved silence: amp0 net
0.6163, amp5 0.6415, amp10 **0.6442**, amp20 0.6392 (concave,
peak ~10), full10 plain 0.5381. Preserved silence helps vs stop
(+0.0279) where plain silence hurt (v2.9). Observer 0.0.
Standing rule added: impulse updates addressed sites only.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Infinity Membrane v0.4.0 — results (Checks 8/9 adjudication)

Classical toy only; no entanglement or nature claim. FAILs kept, bars frozen in `prereg_v0.4.0.md` before any v0.4.0 arm ran. Three arms (uncoupled/open/gated), same fresh paired seeds primary 4410000–4410095, robustness 4420000–4420095 (n=96+96). Protocol: canonical dynamics, rotating ellipse, recreate off (fixed 4 bubbles), portals 0.30. The paste's S > 2 pass criterion is backwards (cosine correlator, not CHSH; exceeds 2 for aligned classical phases) and its PT ≤ 1e-3 bar is below the σ=0.03 noise floor (≈0.042); both reported below, not scored. v0.3.0 FAILs (H3 inheritance, H8 scrambled null) remain in the record.

**Score: 4/6**

| Hypothesis | Bar | Primary | Robustness | Verdict |
|---|---|---|---|---|
| H1 gated cryst | >= 0.85 | 0.8907 | 0.8917 | PASS |
| H2 PT residual gated (open 0.6914/0.6862) | <= 0.10 and < open | 0.3420 | 0.3421 | FAIL |
| H3 MI gated − uncoupled (nats) | >= +0.010 and > 3 paired SE | -0.0161 (SE 0.0023) | -0.0150 (SE 0.0022) | FAIL |
| H4 visibility gated (open 0.7653/0.6977) | >= 0.707 and > open + 0.10 | 0.9997 | 0.9996 | PASS |
| H5 proper CHSH S (all arms) | <= 2 | uncoupled 2.0000, open 1.1667, gated 2.0000 | uncoupled 2.0000, open 0.9722, gated 2.0000 | PASS |
| H6 gated − uncoupled cryst | >= +0.030 | +0.1273 | +0.1285 | PASS |

Arms cryst primary: gated 0.8907, uncoupled 0.7633, open 0.4689 (robustness gated 0.8917, uncoupled 0.7632, open 0.4679). PT uncoupled 0.4841/0.4877. MI gated 0.1277/0.1301, uncoupled 0.1438/0.1452, open 0.3383/0.3510 nats; gated − open MI -0.2106/-0.2209 (reported; open drag is a common field, not the null). V uncoupled 0.9969/0.9970 (shared target aligns phase without coupling). Observer diff 0.0 exact.

Paste-original bars (reported, not scored): PT gated 0.3420/0.3421 vs 1e-3 (below noise floor ≈0.042, unreachable at σ=0.03); S_wave primary uncoupled 2.8053, open 1.5135, gated 2.8258 vs 2 (cosine correlator exceeds 2 classically when phases align; proper CHSH above does not).

Game defaults unchanged (canonical dynamics unchanged); subtitle updated with v0.4.0 score.

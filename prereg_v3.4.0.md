<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.4.0 — 3x3 membrane-arena exchange, hold the math
Classical toy ONLY. Metaphor labels, no claim about nature, brains,
quantum mechanics, or living systems. Frozen before code/run for this
version, no pilot on scored seeds. Seeds A 20341000+i B 20342000+i,
n=128 paired (64+64). Jean: "1 bar plafond. 3x3 membrane-arena
exchange information to hold math."

Design: 9 membranes in a 3x3 arena, each a 16x16 field holding the
same target pattern h, damaged independently (30% sign flips to
-0.55h, calibration rows 0-3 undamaged, disclosed). Exchange =
pairwise antisymmetric transfer on the 12 right/down edges, 8 rounds,
alpha=0.30 x gate factor. Transfer d = alpha*(partner - self) is
added to self and subtracted from partner, so the per-site sum over
the arena is the held math invariant. Gate factor from calibration
sign alignment a: sqrt(max(0, rho-0.10)/0.90), rho=2a-1 (v2.7 law).
After exchange, crystallize amp x -> tanh(3.5x) in ALL arms (fair);
invariant is measured after exchange, before amp, disclosed.
Arms: arena_gated, arena_open, arena_sham (partner signs shuffled,
transfer still antisymmetric), no_exchange, foreign_gated (partner
arena holds a different pattern), foreign_open.
Metrics: sign_acc (ceiling 1.0), kept/lost/net (net ceiling 1.0,
lost floor 0.0), invariant_diff = max per-site |sum_after-sum_before|
over the exchanging system, consensus_var = mean per-site variance
across the 9 membranes (floor 0.0), observer_diff.

BAR-PLAFOND RULE (the fix): every bar is a fraction of its analytic
ceiling gap, computed from the ceiling, never above it. No absolute
bar may exceed the maximum the metric can move. Tolerances are
fractions of the metric's full range [0,1].

H1  invariant gated <= 1e-12 (exact conservation up to float round)
H2  invariant sham <= 1e-12 (conservation holds even when content
    is shuffled: math held != information true)
H3  gated sign_acc closes >= 50% of gap to ceiling 1.0 vs
    no_exchange: acc_g >= acc_no + 0.50*(1-acc_no)
H4  gated net closes >= 30% of gap to ceiling 1.0 vs no_exchange
H5  gated sign_acc closes >= 50% of sham's gap to ceiling 1.0:
    acc_g >= acc_sham + 0.50*(1-acc_sham)
H6  foreign_gated do-no-harm: acc >= acc_no - 0.02 (2% of range)
H7  foreign_gated lost <= lost_no + 0.02 (2% of range)
H8  foreign_open acc drops >= 25% of the maximum possible drop
    (acc_no - 0): acc_fo <= acc_no - 0.25*acc_no
H9  gate cost aligned small: net_gated >= net_open - 0.02
H10 consensus_var gated <= 20% of no_exchange var (>=80% of the
    reduction to floor 0.0)
H11 seed B: H3 holds
H12 seed B: invariant gated <= 1e-12 and H6 holds
FAILs kept; prior FAILs historical regardless. Zero external
observations; calibration-undamaged caveat stands.

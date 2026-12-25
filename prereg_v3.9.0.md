<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.9.0 — double symmetry correction
Classical toy ONLY. "Double symmetry" = correction source
averaged over BOTH mirror axes (fliplr + flipud, D2 group:
identity, lr, ud, rot180). NO nature/brain/quantum claim.
Frozen before code/run, no pilot on scored seeds.
Seeds A 20391000+i B 20392000+i, n=128 paired (64+64).
Jean: double symmetry correction. Prior symmetry work was
single-axis (fliplr); v3.9 tests whether the second axis
adds correction power or is redundant, with observer noise
(v3.8) carried in as read-only channel.

Design: 16x16 target h built from a random 8x8 sign quadrant
mirrored on both axes, so h is EXACTLY doubly symmetric by
construction (disclosed, same family as mirror_patterns).
Damage: 35% sign flips outside calibration rows 0-3
(disclosed). 12 steps: source = arm's symmetry average of x;
gate = alignment law gate on calibration rows (v2.7 law);
confidence dosing where mirror pair disagrees; update
pre = weighted past/present/gated-source, tanh(2.2 pre);
crystallization lock |x|>0.92 with both-axis sign agreement;
trace hash-chain. Observer: y = x + 0.3*N(0,1) separate RNG,
read-only, paired state_diff vs no-observer must be 0.0.
Arms: double (D2 avg), single_lr, single_ud,
sequential (lr pass then ud pass per step), sham (source
signs shuffled, gated), foreign_gated (independent quadrant
target source), foreign_open (gate forced 1),
no_correction, double_obs (double + noisy observer).
Metrics: sign_acc/net (ceiling 1), sym_lr, sym_ud (floor 0),
gate, crystal_frac, est_acc/est_err (observer), state_diff
paired (floor 0), trace_ok, tamper.
BAR-PLAFOND: every bar a fraction of analytic ceiling gap.
H1 double beats no_correction: acc >= nocorr + 50% of
   (1 - nocorr) gap
H2 double >= each single axis - 10% of (1 - single) gap
   (non-inferiority; superiority NOT assumed)
H3 double sym both axes: sym_lr and sym_ud each <= 25% of
   no_correction's corresponding sym_error
H4 single_lr leaves ud error: sym_ud single_lr >=
   sym_ud double + 25% of (sym_ud nocorr - sym_ud double)
H5 sequential ~= double: |acc_seq - acc_double| <=
   10% of (1 - acc_double) gap + 0.01
H6 sham loses: acc_sham <= nocorr + 25% of
   (acc_double - nocorr) gap
H7 foreign gated do-no-harm: acc >= nocorr - 0.01 and
   gate_foreign <= 0.10
H8 foreign open hurts: net_open <= net_nocorr
   - 10% of (net_nocorr - 0) gap... scored net_open
   <= 0.90 * net_nocorr (if net_nocorr > 0)
H9 observer read-only: state_diff double_obs == 0.0 exactly
H10 observer estimate close: est_err double_obs <= 0.05
H11 trace verifies, tamper detected (all arms)
H12 seed B: H1, H6, H9 hold
FAILs kept; prior FAILs historical. Zero external observations.

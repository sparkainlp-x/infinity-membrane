<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.8.0 — observer with noise input
Classical toy ONLY. "Observer" = read-only measurement channel;
"noise input" = Gaussian noise added to the observer's read,
never to the state (except the leaky negative-control arm).
NO quantum measurement / brain / nature / consciousness claim.
Frozen before code/run, no pilot on scored seeds.
Seeds A 20381000+i B 20382000+i, n=128 paired (64+64).
Jean: observer need a noise input. Prior observer_diff was
trivially obs-obs; v3.8 makes it a paired-trajectory invariant:
same seed run with and without observer must give bit-identical
final state and metrics at every noise level.

Design: v3.7 full dynamics (16x16 mirror target, 35% flips
outside cal rows 0-3 disclosed, confidence-dosed future,
wormhole rot180, serpentine elasticity, cascade segments,
crystallization, trace hash-chain, 12 steps). Observer reads
y_t = x_t + sigma * N(0,1) each step from a SEPARATE RNG stream
(seed-offset, never the dynamics stream). Final estimate:
sign(y_last) vs target h (est_acc), |est_acc - true sign_acc|
(est_err), mean|y - fliplr(y)| (est_sym). Denoised observer:
mean of last 4 reads, mirror-averaged. Sham observer: signs of
y_last shuffled (magnitudes kept). Leaky observer (negative
control): observer noise sigma=1.0 injected into the state
update, breaking read-only on purpose.
Arms: no_observer, obs_s0, obs_s01, obs_s03, obs_s06, obs_s10,
denoised_s10, sham_obs, leaky.
Metrics: sign_acc/net (ceiling 1), est_acc, est_err (floor 0),
est_sym, state_diff vs paired no-observer run (floor 0),
net_diff vs paired run, trace_ok, tamper.
BAR-PLAFOND: every bar a fraction of analytic ceiling gap.
H1 read-only invariant: state_diff == 0.0 exactly, all obs arms
H2 metric invariant: net_diff == 0.0 exactly, all obs arms
H3 noiseless observer exact: est_err obs_s0 == 0.0
H4 noise degrades estimate: est_acc s10 <= est_acc s01
   - 25% of (est_acc s01 - 0.5 chance gap)
H5 denoising recovers: est_acc denoised_s10 >= est_acc s10
   + 50% of (est_acc s01 - est_acc s10) gap
H6 sham observer at chance: est_acc sham_obs <= 0.60 and
   <= est_acc s03 - 50% of (est_acc s03 - 0.5)
H7 leaky observer breaks invariant detectably:
   state_diff leaky >= 0.05
H8 leaky hurts: net leaky <= net no_observer
   - 10% of (net no_observer - 0) gap... scored as
   net_leaky <= 0.90 * net_no_observer
H9 small noise, small error: est_err s03 <= 0.05
H10 monotone degradation (means): est_acc s0 >= s03 >= s06 >= s10
H11 noise inflates sym estimate, denoising repairs it:
   est_sym s10 >= true sym_error + 0.20 and
   est_sym denoised <= est_sym s10 - 50% of
   (est_sym s10 - true sym_error) gap
H12 seed B: H1 and H4 hold
FAILs kept; prior FAILs historical. Zero external observations.

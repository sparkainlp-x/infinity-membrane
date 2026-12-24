<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.5.0 — symmetry traceable auto-corrector, time ellipses
Classical toy ONLY. "Self-knowing" = a calibration statistic the
corrector computes about its own input; NO consciousness, sentience,
brain, or nature claim. Frozen before code/run, no pilot on scored
seeds. Seeds A 20351000+i B 20352000+i, n=128 paired (64+64).
Jean: symmetry traceable auto corrector self knowing with time
ellipses to fix.

Design: one 16x16 field, mirror-symmetric target h, damaged
(35% sign flips to -0.55h outside calibration rows 0-3, disclosed
undamaged). 12 correction steps. Time ellipse locked thirds
past/present/future = [0.30,0.30,0.30], total 0.9 (avatar config):
past = previous state (memory), present = current state,
future = soft symmetry forecast (x+fliplr(x))/2 (mirror averaged
BEFORE sign, v3.0 lesson). Update x' = tanh(2.2*(w.past+w.present
+ gate*w.future)/0.9) in full arm. Self-knowing gate: calibration
sign agreement a between future-source and present on rows 0-3,
rho=2a-1, gate = sqrt(max(0,rho-0.10)/0.90) (v2.7 law); foreign
future source must close the gate. Traceable: every step appends
{step, weights, gate, sym_error, changed_frac} to a sha256
hash-chained log; verify_chain recomputes; tampering one entry
must be detected. Trace is read-only w.r.t. state.
Arms: full, rotating (ellipse ecc 0.8 weights), symmetry_only
(x'=tanh(2.2*future)), present_only (no future), sham (future
signs shuffled), foreign_gated, foreign_open (gate forced 1),
no_correction. Crystallize tanh(3.5x) all arms before scoring.
Metrics: sign_acc (ceiling 1), kept/lost/net, sym_error
mean|x-fliplr(x)| (floor 0), gate, trace_ok, tamper_detected,
observer_diff, weights_sum.
BAR-PLAFOND: every bar a fraction of analytic ceiling gap.
H1 full acc closes >=50% gap to 1 vs no_correction
H2 full net closes >=30% gap to 1 vs no_correction
H3 full acc closes >=50% of sham gap to 1
H4 foreign_gated do-no-harm acc >= present_only-0.02
H5 foreign_open acc <= present_only - 0.10*(present_only-0)
   (10% of max drop; v3.4 lesson: foreign harm scored small)
H6 sym_error full <= 20% of no_correction sym_error
H7 trace_ok == 1 and tamper_detected == 1 (all seeds)
H8 weights thirds exact, sum 0.9 (tol 1e-12)
H9 gate foreign <= 0.05, gate full >= 0.95 (endpoint, disclosed)
H10 locked thirds net >= rotating net - 0.02 (2% range)
H11 full acc >= symmetry_only acc - 0.05 (past drag bounded)
H12 seed B: H1 and H7 hold
FAILs kept; prior FAILs historical. Zero external observations.

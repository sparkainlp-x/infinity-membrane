<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v4.0.0 — calibrator + double symmetry 3-way
Classical toy ONLY. NO nature/brain/quantum/consciousness
claim. Frozen before code/run, no pilot on scored seeds.
Seeds A 20401000+i B 20402000+i, n=128 paired (64+64).
Jean: insert calibrator + double symmetry correction 3 way
everywhere it bugs.

Bug targeted (v3.9 H7 FAIL): gate alignment measured
against the CURRENT state is self-confirming — foreign
deposit pulls state toward foreign source, agreement rises,
gate opens further (foreign gate ended 0.2810, acc below
no-correction). Fix: CALIBRATOR = alignment measured
against the FROZEN initial calibration state (rows 0-3,
undamaged by construction, disclosed), held fixed all run,
inserted at every gate site: (1) source gate, (2) serpentine
elasticity gate (own-field repair also multiplied by source
gate, v3.7 sham-purity fix), (3) crystal lock (locking
requires calibrator gate > 0.5).
3-WAY: calibration cells split into 3 column bands
(cols 0-5 / 6-10 / 11-15); gate = median of the 3 band
gates (v2.7 deadband-sqrt law per band). Median is the
fault-tolerance mechanism: one corrupted band cannot move
the median. Pooled 1-way calibrator is the comparison arm
under band corruption (band 2 reference signs flipped).
Double symmetry: D2 source average (both mirror axes) as
v3.9. Serpentine neighbour elasticity as v3.6. Observer
noise sigma=0.3 read-only (v3.8). Trace hash-chain.
Damage: 35% sign flips outside calibration rows 0-3.
Target exactly doubly symmetric by construction (disclosed).
Arms: full (D2+serpentine+frozen 3-way everywhere),
full_corrupt (band2 ref flipped), pooled_corrupt (1-way
pooled calibrator, band2 flipped), foreign_frozen3,
foreign_live (gate vs current state, bug reproduction),
foreign_open, sham (shuffled D2 signs, frozen 3-way),
single_lr, no_serpentine, no_correction, full_obs.
Metrics: sign_acc/net (ceiling 1), sym_lr, sym_ud (floor 0),
gate, crystal_frac, est_err, state_diff paired (floor 0),
trace_ok, tamper.
BAR-PLAFOND: every bar a fraction of analytic ceiling gap.
H1 full beats no_correction: acc >= nocorr + 50% of gap
H2 foreign frozen do-no-harm (v3.9 H7 fix): acc_foreign
   >= nocorr - 0.01 and gate_foreign <= 0.10
H3 bug reproduction: gate_foreign_live >= gate_foreign
   + 10% of (1 - gate_foreign) and acc_live < acc_foreign
H4 3-way fault tolerance: gate_full_corrupt >=
   gate_pooled_corrupt + 25% of (1 - gate_pooled_corrupt)
   and acc_full_corrupt >= acc_full - 10% of (1-acc_full)
H5 double buys symmetry: full sym_lr and sym_ud each
   <= 25% of no_correction's; single_lr sym_ud >=
   full sym_ud + 25% of (nocorr sym_ud - full sym_ud)
H6 sham loses: acc_sham <= nocorr + 25% of (full-nocorr)
H7 foreign open hurts: net_open <= 0.90 * net_nocorr
H8 observer read-only: state_diff full_obs == 0.0 exactly
H9 observer estimate close: est_err full_obs <= 0.05
H10 trace verifies, tamper detected (all arms)
H11 serpentine insertion does not hurt: acc_full >=
    acc_no_serpentine - 10% of (1 - acc_no_serpentine)
H12 seed B: H1, H2, H6 hold
FAILs kept; prior FAILs historical. Zero external obs.

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v4.1.0 — Klein frequency modes + deposit budget
Classical toy ONLY. NO nature/quantum/brain/consciousness
claim. Frozen before code/run, no pilot on scored seeds.
Seeds A 20411000+i B 20412000+i, n=128 paired (64+64).
Jean: "Klein frequency are there?" Repo check first:
grep for Klein in infinity-membrane = empty. Not there yet.
This version inserts it.

KLEIN = Klein BOTTLE topology (Felix Klein): 16x16 grid,
left/right periodic; crossing top/bottom wraps to the
opposite row with column j -> (-j mod 16), the twisted
identification. Frequency modes = eigenvalues lambda of
the graph Laplacian; angular frequency omega = sqrt(lambda),
cycles/step f = omega/(2 pi). This is a massless graph
wave/Laplace spectrum. It is NOT the Klein-Gordon equation
(Oskar Klein): that dispersion would be omega^2 = lambda
+ m^2 with a mass term m; here m = 0 and no such claim.
Comparisons: torus (periodic both axes), plain (open
Neumann edges). Spectrum is deterministic (no seeds):
gap = smallest nonzero lambda, max lambda, mean lambda,
gap degeneracy, low-mode count lambda < 0.5, sorted-
spectrum distance Klein vs torus.
Dynamics: v4.0 frozen 3-way calibrator + D2 double-
symmetry source kept, inserted at source gate / topology-
diffusion gate / crystal lock (gate > 0.5). Serpentine
diffusion replaced by topology neighbour diffusion
(v4.0 H11: serpentine hurt under D2). DEPOSIT BUDGET
(v4.0 H2 leak fix): a low-trust source (raw gate < 0.5)
gets a finite cumulative budget B = 0.20 gate-units over
the whole run; effective gate is capped so the cumulative
low-trust deposit never exceeds B, then closes to 0.
Trusted sources (gate >= 0.5) are uncapped. Budget
applies to source and topology deposits. foreign_no_budget
arm reproduces the v4.0 leak for comparison.
Damage 35% flips outside calibration rows 0-3, target
exactly doubly symmetric by construction (disclosed),
observer noise sigma=0.3 read-only, trace hash-chain.
Arms: klein_full, torus_full, plain_full, klein_corrupt
(band2 ref flipped), pooled_corrupt, foreign_budget,
foreign_no_budget, foreign_open, sham, no_correction,
klein_obs.
BAR-PLAFOND: every bar a fraction of analytic ceiling gap.
H1 klein_full beats no_correction: acc >= nocorr +
   50% of (1 - nocorr)
H2 foreign budget do-no-harm (v4.0 H2 fix): acc_foreign
   >= nocorr - 0.01 AND cumulative deposit <= 0.20 + 1e-9
H3 budget cuts the leak: deposit_budget <= 25% of
   deposit_no_budget AND acc_budget >= acc_no_budget +
   25% of (nocorr - acc_no_budget) if that gap is positive
H4 Klein gap: |gap_klein - gap_torus| <= 1e-6 AND
   gap_klein >= gap_plain + 50% of (gap_torus-gap_plain)
H5 twist shifts modes: low_count_klein > low_count_torus
   AND max_klein < max_torus AND gap degeneracy Klein
   < torus AND mean lambda Klein = torus (regular, 4.0)
H6 Klein dynamics non-inferior: acc_klein >=
   max(acc_torus, acc_plain) - 10% of (1 - that max)
H7 3-way fault tolerance: gate_klein_corrupt >=
   gate_pooled_corrupt + 25% of (1 - gate_pooled_corrupt)
H8 sham loses: acc_sham <= nocorr + 25% of (klein-nocorr)
H9 foreign open hurts: net_open <= 0.90 * net_nocorr
H10 observer: state_diff klein_obs == 0.0 exactly AND
    est_err <= 0.05
H11 trace verifies, tamper detected (all arms)
H12 seed B: H1, H2, H8 hold
FAILs kept; prior FAILs historical. Zero external obs.

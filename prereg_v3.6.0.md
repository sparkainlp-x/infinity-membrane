<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.6.0 — wormhole + serpentine elasticity calibration
Classical toy ONLY. "Wormhole" = a portal coupling to a distant
site; "elasticity" = a spring pull along a serpentine path;
"self-knowing" = calibration gate statistic. NO spacetime,
consciousness, brain, or nature claim. Frozen before code/run, no
pilot on scored seeds. Seeds A 20361000+i B 20362000+i, n=128
paired (64+64). Jean: insert wormhole and serpentine elasticity
calibration; future confidence dosing fix for v3.5 starvation.

Design: one 16x16 field, mirror-symmetric target h (patterns also
flipud-symmetric by construction, disclosed), damaged 35% sign
flips to -0.55h outside calibration rows 0-3 (undamaged,
disclosed). 12 correction steps, trace hash-chain as v3.5.
Thirds [0.30,0.30,0.30] total 0.9 kept as identity/config, NOT
as correction dose (v3.5 lesson).
Future confidence dosing: future=(x+fliplr(x))/2 (soft mirror
before sign). Per-site mirror agreement
c=|x+fliplr(x)|/(|x|+|fliplr(x)|+1e-9), disagreement d=1-c.
w_future=0.30+0.90*d (share rises where mirror pair disagrees);
w_past=0.30 only where sign(past) agrees sign(source), else 0;
w_present=0.30. pre = weighted mean with gate on future term.
Self-knowing gate: calibration sign agreement a of source vs
present rows 0-3, rho=2a-1, gate=sqrt(max(0,rho-0.10)/0.90)
(v2.7 law); foreign source must close it.
Wormhole portal: partner = rot180(source field), a distant site
with same target sign by construction. Need-gated deposit
pre += gate*0.35*d*(partner-pre): help delivered where the
mirror pair disagrees (need), through the portal.
Serpentine elasticity calibration: boustrophedon (serpentine)
path over the field; neighbour mean along path (prev/next).
Stiffness k=0.45*gate_serp, gate_serp = v2.7-law gate from
calibration sign agreement of path-neighbour mean vs present;
per-site stretch (0.5+0.5*d). pre += k*(0.5+0.5*d)*(nb-pre).
Then x'=tanh(2.2*pre). Arms: full, no_wormhole, no_serpentine,
fixed_thirds (v3.5 full formula), symmetry_only, sham (source
signs shuffled, portal from shuffled source), foreign_gated,
foreign_open (gate forced 1), no_correction. Foreign source
0.85*h_foreign feeds future+wormhole; serpentine stays own-field.
Crystallize tanh(3.5x) all arms before scoring.
Metrics: sign_acc (ceiling 1), kept/lost/net, sym_error (floor
0), gate, gate_serp, trace_ok, tamper_detected, observer_diff,
weights_sum.
BAR-PLAFOND: every bar a fraction of analytic ceiling gap.
H1 full acc closes >=50% gap to 1 vs no_correction
H2 full net closes >=30% gap to 1 vs no_correction
H3 full acc >= sham + 50% of (1-sham) gap
H4 foreign_gated do-no-harm acc >= no_correction - 0.02
H5 foreign_open acc <= no_correction - 0.10*no_correction
H6 sym_error full <= 20% of no_correction sym_error
H7 trace_ok == 1 and tamper_detected == 1 (all seeds)
H8 insertions do not hurt: full net >=
   max(no_wormhole, no_serpentine) net - 0.02
H9 gate foreign <= 0.05, gate full >= 0.95 (endpoint, disclosed)
H10 starvation fix: full acc >= fixed_thirds +
    25% of (1-fixed_thirds) gap
H11 full acc >= symmetry_only acc - 0.05
H12 seed B: H1 and H7 hold
FAILs kept; prior FAILs historical. Zero external observations.

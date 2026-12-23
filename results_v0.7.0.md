<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.7.0 — Collision deep sweep, observer calibrator
Classical toy ONLY, CERN metaphor only. Fresh seeds 7710000s/7720000s n=96+96.
**9/12 PASS both sets, H6/H7/H12 FAIL kept.**
- Energy threshold: damage E.25 .0002, .5 .014, 1 .109, 1.5 .150, 3 .187, 6 .188 saturation. Threshold between .5-1.
- Impact: b0 .150, b4 .163 (worse, v0.6.2 FAIL confirmed), b8 .075, b12 .038 near-miss protects.
- Gated dose .25 and tau.5: zero damage; gate robust.
- Recovery half-life median 1 step E1.5, 2 steps E3.
- H6 FAIL fatigue: 5 repeats, post .849->.849, final 1.000. No fatigue, full repair between.
- H7 FAIL asymmetry: independent partner gated still zero damage. Gate filters misaligned help; alignment not required.
- Noise sigma.15: cryst_pre .805, post .814 (collision not main harm; noise floor dominates).
- Scaling radius 3/6/9 damage .075/.150/.339.
- Observer shadow diff 0.0 exact, write raises. Calibrator accepts clean, rejects acceptance/moved bar.
- H12 FAIL scattering proxy .500 both gated/open saturated by pattern geometry; proxy invalid, replace next version.
Literature limits: real centrality/impact parameter inferred via Glauber model, not directly measured; overlap geometry, Npart/Ncoll, cross-section/luminosity have no toy analogue. Analogy = geometry vocabulary only.
Sources: ALICE centrality arXiv:1301.4361; LHCb centrality arXiv:2111.01607; CERN heavy-ion overview indico 1182817.

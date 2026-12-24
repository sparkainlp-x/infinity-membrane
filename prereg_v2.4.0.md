<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.4.0 — Multiple membrane cascades, hexagon sharp, superposition drive

Frozen 2026-12-24 before implementing v2.4.0 and before any
v2.4.0 scored arm ran. No pilot arm. Jean's direction:
"47/60 13 x multiple membrane cascades hexagon sharp
superposition drive". Target: the pattern behind the 13 FAILs
of v1.9–v2.3 (47/60), not erasing them — they stay in record:
recovery saturation erasing impact signature (v1.9), sham
without sign shuffle (v1.9), over-strong correction hurting
good sites (v2.1), strength-gate depositing where already
strong + amplitude-only damage + sham winning (v2.2).
Fresh paired seeds A `19710000+i`, B `19720000+i`, i=0..63
(n=128), disjoint from prior splits. Local only; not pushed.

Classical toy ONLY. "Superposition" is a metaphor label for a
weighted linear sum of classical fields before tanh — no
quantum mechanics, no nature claim. "Hexagon sharp" = a sharp
hexagonal ring mask + 6-neighbour hex_mean. "Cascade" =
membranes repaired sequentially, each stage recomputing the
superposition drive from current states. Kept/lost are
dimensionless mean-squared-amplitude proxies.

## Frozen design

- 4 membranes, same target pattern h (mirror_patterns first),
  x0 = -0.85h + 0.10 noise per membrane, 10 pre-steps (_step
  form per membrane). Copies differ by noise/damage only, so
  superposition averaging can denoise — disclosed mechanism.
- Hexagon sharp ring: regular hexagon centre (7.5,7.5),
  radius 6.0; ring = sites within 1.15 of hexagon boundary;
  interior = inside and not ring. Deposit/damage on ring only.
- Damage (all modes, identical): sign-flip impulse ring,
  z += -E_k * h * ring, E_k = [2.6, 2.2, 1.8, 1.4] per
  membrane (cascade gradient: later membranes less damaged).
  lost > 0 by design (v2.2 fix). No recovery phase after
  (v1.9 fix); impact metrics are primary and final.
- Cascade repair: K=4 stages in membrane order 0..3, 2 sweeps
  per stage. Drive d = superposition: mean over membranes of
  hex_mean(x_k). Need gate (v2.2 fix): need = 0.5*(1-|x|) +
  0.5*max(-x*sign(d),0). Confidence gate (v2.1 fix): conf =
  |mean_k sign(hex_mean(x_k))| per site, deposit only scaled
  by conf (correct only where membranes agree). Gain 1.2,
  capped, decaying x0.85 per stage (no over-strong alpha).
  Corrector uses no h.
- Controls, same damage/stages/gain unless stated:
  - sham: drive signs shuffled across ring sites (seed+999983,
    magnitudes kept) — sign sham (v1.9 fix), same gates.
  - single: drive = own membrane hex_mean only, no cascade
    superposition (same gates).
  - square: superposition of cross_mean (4-neighbour) instead
    of hex_mean (geometry control).
  - overstrong: no need/confidence gate, gain 3.5 uniform
    (v2.1-style over-correction control).
  - open: superposition drive, no gates, gain 1.2.
  - no_correction: damage only.
- Metrics: ring kept/lost/cryst, damage = cryst_pre - cryst_post,
  interior kept (untouched check), damaged ring lost.
- Observer: read-only copies, ignored; diff exactly 0.0.

## Hypotheses (bars frozen)

- H1 cascade ring kept >= no_correction + 0.05.
- H2 cascade ring lost <= no_correction - 0.02.
- H3 cascade damage <= no_correction - 0.05.
- H4 sham kept <= cascade - 0.02 (sign sham loses).
- H5 single kept <= cascade - 0.01 (cascade superposition
  beats single membrane).
- H6 overstrong kept <= cascade - 0.01 (confidence/need
  gating beats v2.1-style over-correction).
- H7 open kept <= cascade - 0.01 (gate matters).
- H8 square kept <= cascade + 0.01 (hex not worse than square;
  sharp geometry claim is bounded, not inflated).
- H9 damaged ring lost >= 0.05 (sign-flip sanity).
- H10 observer diff exactly 0.0.
- H11 geometry: 0 < interior, ring < 256, ring+interior < 256,
  ring sites >= 24 (sharp hexagon ring is substantial).
- H12 cascade interior kept == no_correction interior kept
  (ring-only deposit, interior untouched, exact).

FAILs stay. No bar moves after results; fix = new version,
fresh seeds. Disclosed: damage uses h as adversary; corrector
uses no h. Same-h copies + smooth pattern make superposition
averaging informative by construction — mechanism under test,
not a claim about nature. Prior 13 FAILs untouched.

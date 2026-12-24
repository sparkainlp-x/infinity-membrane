<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.1.0 — Symmetry corrects the curve, holographic crystal imprint, 3-way events

Frozen 2026-12-24 before implementing v2.1.0 and before any v2.1.0
scored arm ran. No pilot arm. Jean's direction (FR): "La symmetry
corrige la covle [courbe] avec empreinte holographic crystal events
3 way" — symmetry corrects the curve with a holographic crystal
imprint, 3-way events. Following v2.0.0 pulled crystal (12/12,
tests 170/170, local). Fresh paired seeds A `19410000+i`,
B `19420000+i`, i=0..63 (n=128), disjoint from prior splits.
Local only; nothing pushed by this experiment.

Classical toy ONLY. No claim about nature, real crystals, holography
in physics, DNA, brains, or living systems. "Holographic imprint"
here means only: a reference pattern stored as 3 noisy distributed
copies (one per crystal event / bubble), reconstructed by majority
vote, so no single copy is the whole memory. "Curve" is the
lemniscate loop pattern; "bent" means row-wise column shifts.
Kept/lost are dimensionless mean-squared-amplitude proxies.

## Frozen design

- Geometry/state: 16x16 grid, lemniscate loop mask as v1.9/v2.0
  (64 loop sites, 24 crossing-zone sites). THREE bubbles share one
  mirror-symmetric target h (bands pattern, mirror_patterns index 0),
  x0 = -0.85h + 0.10 noise, 10 strong pre-steps (energy_loop._step)
  to crystallize. Metrics on loop sites unless stated.
- Curve distortion ("la courbe débalancée"): per bubble b in
  {0,1,2}, each row y is rolled by shift s_b(y) =
  round(2*sin(pi*(y+0.5)/16)) with sign (+,-,+) and phase offset
  b*pi/3 in the sine argument. This bends the loop pattern off its
  symmetric target. Measure distorted state (impact baseline).
- 3-way crystal events / imprint: event e in {0,1,2} observes h
  with independent sign flips p=0.25 per site (rng seed+777000+e).
  Reconstruction = sign(sum of 3 observations) (majority; no ties).
  Symmetrized imprint = sign(recon + fliplr(recon)), ties keep recon
  (h is mirror-symmetric, so symmetry is a real constraint).
  Imprint accuracy = fraction of loop sites where imprint == h.
- Correction (canonical alpha=3.5): gated by disagreement — impulse
  alpha*imprint applied in arctanh space ONLY on loop sites where
  sign(x) != imprint (curve deviates from imprint); agreeing sites
  untouched. Modes:
  sym_imprint: symmetrized 3-event imprint (canonical).
  no_correction: alpha=0 (bent curve left as-is).
  sham: imprint signs shuffled across loop sites (rng seed+999983),
    then symmetrized the same way — symmetric, same sign counts
    approx., wrong content. Isolates imprint content vs symmetry.
  sym_only: x replaced by its mirror-symmetric component
    0.5*(x+fliplr(x)) on loop sites, no imprint. Tests whether
    symmetry alone corrects the curve.
  imprint_raw: 3-event majority imprint WITHOUT symmetrization.
  one_event: symmetrized imprint from event 0 only (no 3-way).
- Metrics (loop means over 3 bubbles): cryst = frac |x-h|<0.20;
  damage = cryst_pre_distortion - cryst_post_correction;
  kept/lost = mean(max(+/-x*h,0)^2) post-correction;
  sym_error = mean|x - fliplr(x)| post-correction;
  also distorted-baseline kept/lost/sym_error/cryst.
- Observer: read-only copies, ignored; diff exactly 0.0.
- Dose: alpha in (1.5, 3.5) for sym_imprint kept comparison.

## Hypotheses (bars frozen)

- H1 sym_imprint kept >= no_correction kept + 0.02.
- H2 sym_imprint lost <= no_correction lost - 0.02.
- H3 sym_imprint damage <= no_correction damage - 0.02.
- H4 sym_imprint sym_error <= no_correction sym_error - 0.05.
- H5 sham kept <= sym_imprint kept - 0.02 (content, not just
  symmetry, does the work).
- H6 sym_only kept <= sym_imprint kept - 0.02 (symmetry alone is
  not enough; the imprint says WHICH symmetric curve).
- H7 3-event imprint accuracy >= 1-event accuracy + 0.03
  (3-way redundancy reconstructs better).
- H8 sym_imprint kept >= imprint_raw kept (symmetrization does
  not hurt; bar 0.0, direction only).
- H9 dose: kept(alpha=3.5) >= kept(alpha=1.5) + 0.01.
- H10 observer diff exactly 0.0.
- H11 distortion sanity: no_correction sym_error >= 0.10 and
  no_correction damage >= 0.05 (the bend really bends).
- H12 geometry: 0 < zone < loop < 256, 3 bubbles, 3 events,
  imprint accuracy in (0.5, 1.0).

FAILs stay in the record. No bar moves after seeing results; a fix
would be a new version with fresh seeds. Disclosed by construction:
correction is gated to disagreement sites and the imprint is a
noisy copy of the true h, so some benefit is built in — the
informative contrasts are sham (H5), sym_only (H6), 3-way vs
1-event (H7), and whether damage (H3) actually improves despite
imprint errors flipping some good sites.

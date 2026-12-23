<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.8.0 — Brain–water–electrode membrane (classical toy)
**7/10 both seed sets (n=96+96), FAILs kept.** No brain/medical claim.
- Corr: dry .513/.511, tap .454/.442, saline .727/.704,
  seawater .733/.709, gated .728/.705, open .727/.702.
- PASS: saline > dry, saline > tap, 16 > 4 electrodes,
  thick water worse, drying worse, observer 0.0, safety validator.
- FAIL H3: seawater did NOT shunt below saline at this spatial
  scale — lower impedance noise offset blur. Conductivity optimum
  is not shown by this toy; do not claim saline optimal from it.
- FAIL H4: gated ≈ open (+.001/+.003) — reconstruction
  interpolation dominates water blur for broad source patterns.
  Gate needs finer spatial scale to be testable.
- FAIL H8: differential SNR identical — metric flaw disclosed:
  SNR used variance of error, invariant to constant common-mode
  offset. Fix = MSE, in a future prereg, bars unchanged here.
- Disclosure: first execution scored 6/10 due to observer test
  copying the read-only view (writable copy); bug fixed, same
  frozen seeds rerun, 7/10. Hypothesis bars never moved.

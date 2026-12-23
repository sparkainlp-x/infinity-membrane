<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.9.0 — Crystal symmetry around brain-water electrode (classical toy)
Frozen 2026-12-22 before v0.9 runs. Jean: "Add symmetry with
physical crystal around [brain-water electrode]."
Classical toy ONLY. Geometry and anisotropic-medium mathematics
only. No healing, energy, consciousness, brain, EEG, or medical
claim. A physical crystal in this model is a symmetric shell /
lattice geometry around the electrode ring plus an anisotropic
conductivity tensor. Quartz reference: alpha-quartz is trigonal,
point group 32 (chiral, piezoelectric under mechanical stress in
real physics); piezoelectricity is NOT modelled as a signal or
energy source here, and no stress is applied. Passive sensing
only, no stimulation (v0.8 safety validator carried over).
Fresh paired seeds 9910000+i / 9920000+i, n=96+96. FAILs kept.
Model: synthetic source (asymmetric, or C6-symmetric variant) ->
saline water blur -> crystal shell (isotropic / anisotropic
aligned / anisotropic misaligned 30 deg / chiral mirror L vs R)
-> electrode ring layout (C2/C3/C4/C6 orbits, square grid, hex
lattice, random) -> optional symmetry projection (orbit-average
electrode values under the group) -> inverse-distance
reconstruction. Metrics: corr with source, MSE, noise variance
of projected values. Gated vs open membrane from v0.8 retained.
- H1 C6 projection on C6-symmetric source corr > no projection +0.02
- H2 C6 projection on asymmetric source corr < no projection -0.02
  (symmetry has a cost when the source lacks the symmetry)
- H3 projection order on symmetric source: C6 >= C3 >= C2 corr
  (more orbit averaging, more noise reduction)
- H4 hex lattice layout corr >= square grid corr - 0.01 (equal k=16,
  saline; hexagonal sampling not worse)
- H5 C3 ring layout (quartz-like trigonal) corr > random layout
  same k=12 + 0.02
- H6 anisotropic shell aligned corr > misaligned 30deg corr + 0.01
- H7 chirality null: |corr left-handed - corr right-handed| < 0.01
  (mirror geometry alone changes nothing in this toy)
- H8 gated + C6 projection (symmetric source) corr >= open + C6
  projection corr - 0.01 (gate not harmful under projection)
- H9 observer shadow diff exact 0.0; write attempt raises
- H10 claim validator: configs claiming healing/energy/stimulation
  or crystal-as-signal-source are rejected; geometry-only accepted

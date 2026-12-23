<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.9.0 — Crystal symmetry around brain-water electrode (toy)
Frozen prereg `prereg_v0.9.0.md`, fresh paired seeds
9910000+i / 9920000+i, n=96+96. **8/10 both seed sets, FAILs kept.**
Classical toy ONLY: crystal = symmetric shell geometry +
anisotropic tensor. No healing/energy/brain/medical claim;
quartz piezoelectricity not modelled as signal or energy.

| arm | corr A | corr B |
|---|---|---|
| symmetric source, no projection | .496 | .532 |
| symmetric + C6 projection | .543 | .618 |
| symmetric + C3 projection | .537 | .600 |
| symmetric + C2 projection | .523 | .581 |
| asymmetric, no projection | .686 | .652 |
| asymmetric + C6 projection | .256 | .265 |
| hex lattice k=16 | .755 | .761 |
| square grid k=16 | .736 | .726 |
| C3 ring (quartz-like) k=12 | .541 | .499 |
| random k=12 | .596 | .593 |
| anisotropic aligned | .680 | .648 |
| anisotropic misaligned 30deg | .680 | .647 |
| chiral left / right | .678/.680 | .647/.647 |

- H1 PASS projection helps symmetric source (+.047/+.086).
- H2 PASS projection destroys asymmetric source (-.430/-.387):
  symmetry is a strong prior, costly when wrong.
- H3 PASS order monotonic C6 >= C3 >= C2 on symmetric source.
- H4 PASS hex lattice >= square (+.019/+.035), consistent with
  hexagonal sampling geometry literature.
- H5 FAIL C3 ring loses to random same k (-.055/-.094): ring
  leaves centre and corners uncovered; symmetry of layout alone
  does not beat coverage.
- H6 FAIL aligned approx misaligned (+.0003/+.0005): source
  statistics are isotropic, so crystal axis alignment has
  nothing to align with in this toy.
- H7 PASS chirality null |L-R| <= .002: mirror geometry alone
  changes nothing here (real quartz chirality/piezoelectricity
  is materials physics, not modelled).
- H8 PASS trivially: gated vs open corr identical under C6
  projection (MSE differs slightly); gate invisible in corr
  once orbit averaging radializes the field. Stated, not hidden.
- H9 PASS observer diff 0.0, write raises.
- H10 PASS claim validator rejects healing/energy/crystal-as-
  signal-source/stimulation configs.

Reading: crystal symmetry around the electrode is useful ONLY as
(1) a noise-averaging prior when the true pattern shares the
symmetry, and (2) hexagonal sampling geometry. It is harmful as
a blanket prior, and layout coverage beats layout symmetry.
Next falsifiable: coverage-matched hex vs square at finer scale;
anisotropic source (oriented pattern) for shell alignment;
projection strength partial (shrinkage) instead of full averaging.

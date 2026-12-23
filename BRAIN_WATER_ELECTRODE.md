<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Brain–Water–Electrode Membrane — concept (classical toy, passive only)

Jean's concept, 2026-12-22: a synthetic source field, a simulated conductive layer, and a
simulated electrode array (Jean's brain-water-electrode metaphor). Modelled here ONLY as a
classical toy simulation. **No claim about brains, EEG, consciousness,
medicine, healing, or living systems. No stimulation. Not a device
design and not instructions to build or wear anything.**

## Concept architecture (metaphor -> mechanism)
1. **Source membrane** ("brain"): synthetic pattern field on a grid.
2. **Water layer**: conductivity sigma + thickness. Water spreads
   potential (blur/shunt) and lowers contact impedance noise.
   Literature orders: tap ~0.02 S/m, 0.9% saline ~1.6 S/m
   (15.8 mS/cm at 25 C), seawater ~5 S/m (50 mS/cm).
3. **Membrane interface**: gated = aligned channels (less blur),
   open = free mixing. v0.8 measured gated ≈ open at broad scale.
4. **Electrode array**: geometry (4 vs 16 sites), sampling,
   common-mode proxy, contact dropout, drying drift.
5. **Reconstruction**: inverse-distance interpolation, correlation
   and SNR vs source. Observer read-only, diff 0.0.

## Literature reality check
- Wet Ag/AgCl electrodes use saline/gel to increase contact area,
  decrease impedance, best SNR; drying over time degrades signal.
  Dry electrodes: higher, variable impedance, motion sensitive.
- EEG scalp signals are microvolts; impedance imbalance converts
  common-mode mains into differential noise. Differential/reference
  design matters as much as the medium.
- Safety: no current/voltage is applied in this lane, ever.
  Stimulation literature exists and is explicitly out of scope;
  no parameters are reproduced here. Validator rejects any
  stimulation config outright.
- Any real human work = credentialed researchers, ethics approval,
  certified equipment, data-use agreements. None exists here.

## Measured v0.8.0 (7/10, FAILs kept)
Saline beats dry and tap; more electrodes help; thick water and
drying hurt. Seawater shunt and gated-membrane advantage did NOT
appear at this spatial scale; differential SNR metric was flawed
(variance invariant to offset). See results_v0.8.0.md.

## Next falsifiable steps
Finer spatial source scale for gate/shunt; MSE-based SNR;
impedance-imbalance common-mode model; electrode spacing sweep;
phantom (salt-water tank + signal generator) only under a
credentialed lab — zero human contact in this project lane.

## v0.9.0 crystal symmetry around the electrode (Jean, 2026-12-22)
Physical crystal = symmetric shell geometry + anisotropic tensor
only. Alpha-quartz reference: trigonal, point group 32, chiral;
real piezoelectricity (stress -> charge) is materials physics and
is NOT modelled as signal/energy here. Measured 8/10 both seed
sets, FAILs kept: C6 orbit projection helps a C6-symmetric source
(+.047/+.086) and destroys an asymmetric one (-.43/-.39); hex
lattice beats square; C3 ring loses to random (coverage beats
layout symmetry, H5 FAIL); shell alignment null on isotropic
source (H6 FAIL); chirality null. See results_v0.9.0.md,
game crystal-symmetry-game.html.

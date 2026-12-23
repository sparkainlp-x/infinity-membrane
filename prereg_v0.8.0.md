<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.8.0 — Brain–water–electrode membrane concept (classical toy)
Frozen 2026-12-22 before v0.8 runs. Classical toy ONLY.
"Brain" = a synthetic source pattern on a grid. No claim about
brains, EEG, consciousness, medicine, or living systems.
Passive sensing only: no stimulation current is modelled as applied
to a person; safety section is literature limits for any future
credentialed hardware path, not a build instruction.
Fresh paired seeds 8810000+i / 8820000+i, n=96+96. FAILs kept.
Model: source field -> water layer (conductivity sigma, thickness)
blur/shunt + impedance noise + contact dropout -> electrode array
sampling -> inverse-distance reconstruction. Metrics: reconstruction
correlation with source, SNR dB, crosstalk (neighbour correlation).
Arms: dry / tap water / saline 0.9% / seawater / saline+gated
membrane / saline+open membrane.
- H1 saline corr > dry corr + 0.05
- H2 saline corr > tap-water corr + 0.02
- H3 seawater corr < saline corr - 0.02 (high conductivity shunts/blurs)
- H4 gated membrane corr > open membrane corr + 0.02
- H5 electrodes 16 corr > electrodes 4 corr + 0.05 (saline)
- H6 thick water (3x) corr < thin corr - 0.02 (saline)
- H7 drying drift (impedance x3 over run) corr < fresh - 0.02
- H8 differential (common-mode removed) SNR > raw SNR + 3 dB
- H9 observer shadow diff exact 0.0; write attempt raises
- H10 safety validator: passive-only config accepted; any config
  requesting stimulation current > 0, or patient auxiliary current
  above 10 uA DC / 100 uA AC normal-condition summary limits,
  is rejected

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.2.0 — alignment-gain cascade, independent obs, per-site blend dosing
Classical toy ONLY. Frozen before code/run, no pilot.
Seeds A 20241000+i B 20242000+i, n=128 paired. Hex ring family v2.4.
Arms: cascade_align (alignment-estimated gain, calibration interior),
cascade_old (v2.4 need x confidence), single, overstrong,
independent (drive from 4 independent noisy observations),
same_target (drive re-reads same field), sham_align,
blend_global (v2.7 sqrt law), blend_persite (per-site alignment dose),
blend_overstrong, no_correction.
H1 cascade_align kept > cascade_old kept +0.05 (v2.5 transplant)
H2 cascade_align kept >= overstrong kept -0.05 (un-starved)
H3 cascade_align damage < cascade_old damage -0.02 (ceiling-bounded)
H4 independent kept > same_target kept (multiplicity needs independence)
H5 cascade_align kept > single kept
H6 cascade_align kept > sham_align kept +0.05
H7 blend_persite net > blend_global net (remaining v2.7 gap, uncertain)
H8 blend_persite net >= blend_overstrong net -0.02
H9 blend_persite lost < blend_overstrong lost
H10 observer diff == 0.0, interior untouched in cascade arms
H11 seed B cascade_align kept > cascade_old kept +0.05
H12 seed B blend_persite net >= blend_global net -0.01
FAILs kept; v2.4/v2.6/v2.7 FAILs stay historical regardless.

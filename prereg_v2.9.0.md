<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v2.9.0 — silence sweep, interleaved rest, amplitude-preserving consolidation
Classical toy ONLY, metaphor labels, no brain/medical claim.
Frozen before code/run, no pilot on scored seeds.
Seeds A 20211000+i B 20212000+i, i=0..63, n=128 paired.
Base = v2.8 full schedule. Arms: full10 (v2.8), silence0, silence5,
silence20, interleaved (4x[reorg2+silence2]+silence2, equal totals),
amp_preserve (silence10 with mean|x| restored each step),
silence_only_amp, silence_only, sham, no_correction.
Metrics kept/lost/net, observer diff exactly 0.0.
H1 silence5 net > silence0 net +0.01 (ceiling: v2.8 silence effect ~0.25)
H2 full10 net >= silence5 net -0.01
H3 silence20 net < full10 net +0.01 (concavity/no endless gain)
H4 interleaved net > full10 net (any, uncertain)
H5 amp_preserve kept > full10 kept
H6 amp_preserve net >= full10 net -0.01
H7 silence_only_amp kept > silence_only kept +0.02
H8 silence_only_amp lost <= silence_only lost +0.02
H9 full10 net > sham net +0.05
H10 observer diff == 0.0 all arms
H11 seed B: silence5 net > silence0 net
H12 seed B: interleaved net >= full10 net -0.01
FAILs kept, bars unmoved.

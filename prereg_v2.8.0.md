<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v2.8.0 — plasticity / silence optimization (toy metaphor)

Classical toy ONLY. "Neuroplasticity", "microgravity", "silence",
"brain" are metaphor labels from Jean's screenshots. No claim
about brains, neurons, neurogenesis, medicine, or living systems.
Question: in our sim, what schedule optimizes recovery after
sensory mismatch — challenge, reorganization, silence/rest?

Frozen before code/run. Seeds 20110000+i / 20120000+i, n=128 paired.
Grid pattern h, sign-flip damage, phases:
input challenge (mismatch detection) -> reorganization
(need-gated neighbour consensus) -> silence/rest gate
(no external input, consolidation) vs continuous input noise.
Modes: full, no_silence, silence_only, no_challenge,
sham (sign-shuffled reorganization), continuous_foreign,
no_correction.
Metrics kept/lost/net, observer diff exactly 0.0.

H1 full kept > no_correction +0.05
H2 full net > no_silence net +0.02 (silence helps)
H3 full lost < no_silence lost
H4 full kept > silence_only +0.05 (silence alone not enough)
H5 full kept > sham +0.05
H6 sham net < full net
H7 continuous_foreign lost > full lost +0.02
H8 no_challenge kept <= full kept +0.01 (challenge not harmful)
H9 observer diff == 0.0
H10 silence_only lost <= no_correction lost +0.01 (rest do-no-harm)
H11 full net > 0
H12 both seed sets full net > no_silence net
Bars ceiling-aware, FAILs kept, no pilot scored.

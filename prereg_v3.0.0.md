<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.0.0 — confidence-gated imprint (fix v2.1 H1/H3 root cause)
Classical toy ONLY. Frozen before code/run, no pilot.
Seeds A 20221000+i B 20222000+i, n=128 paired. Same bend/imprint
family as v2.1, flip p=0.25, 3 events.
Arms: unanimous (correct only 3/3-agree disagreements, alpha 3.5),
soft_sym (continuous obs averaged with mirror before sign, alpha by
agreement), old_majority (v2.1 mechanism), no_correction,
sham_unanimous (sign-shuffled), one_event.
Analytic: unanimous conditional accuracy 0.964, coverage 0.438.
H1 unanimous kept > no_correction kept +0.01 (v2.1 old was -0.037)
H2 unanimous damage < no_correction damage (v2.1 old was worse)
H3 unanimous kept > old_majority kept +0.01
H4 unanimous lost < old_majority lost
H5 soft_sym kept > no_correction kept
H6 soft_sym sym_error < no_correction sym_error
H7 unanimous accuracy-on-corrected > 0.90 (analytic 0.964)
H8 coverage unanimous in [0.35,0.55] (analytic 0.438)
H9 unanimous kept > sham_unanimous kept +0.05
H10 observer diff == 0.0
H11 seed B unanimous kept > no_correction kept
H12 seed B unanimous kept > old_majority kept
FAILs kept; v2.1 FAILs stay historical regardless.

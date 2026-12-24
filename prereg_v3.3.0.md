<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v3.3.0 — masked impulse (interior untouched) + amplitude-preserved silence sweep
Classical toy ONLY. Frozen before code/run for this version, no pilot
on scored seeds. Seeds A 20251000+i B 20252000+i, n=128 paired.
Root causes: v3.2 H10 interior_diff 0.0457 — global tanh(arctanh(clip))
rewrite saturates unaddressed sites; v2.9 amp_preserve net 0.6435
beat full10 0.5369 and silence0 0.6163.
Arms: cascade_align_masked, cascade_align_unmasked, sham_masked,
amp0, amp5, amp10, amp20, full10, sham_amp10.
H1 masked interior_diff == 0.0 exactly
H2 unmasked interior_diff > 0.01 (flaw reproduces)
H3 masked kept >= unmasked kept - 0.01 (fix costs nothing)
H4 masked kept > sham_masked kept + 0.05
H5 amp10 net > full10 net + 0.02
H6 amp10 net > amp0 net (preserved silence helps vs stop)
H7 amp5 net >= amp0 net - 0.01
H8 amp20 net < amp10 net + 0.01 (concavity bound)
H9 amp10 kept > full10 kept + 0.02
H10 observer diff == 0.0 all arms
H11 seed B masked interior_diff == 0.0 and amp10 net > full10 net
H12 seed B amp10 net >= amp0 net - 0.01
FAILs kept; prior FAILs historical regardless.

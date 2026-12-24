<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v2.3.0 — Serpentine hollow self-corrector

Classical toy ONLY. "Quantum" in Jean's direction is a metaphor
label only — no quantum mechanics simulated, no claim about
nature, quantum systems, spacetime, brains, or living systems.
"Serpentine" = sine-curve path mask (shell 44 sites, hollow
core 37); corrector = neighbour-consensus field, need-gated
where weak/disagreeing, no target h used. Design frozen in
`prereg_v2.3.0.md` before any scored run; no pilot; fresh paired
seeds A `19610000+i`, B `19620000+i`, i=0..63 (n=128).
Local only, not pushed.

## Score: 12/12

Sign-flip damage on shell (all modes): kept 0.1287, lost 0.0999,
damage 0.8774 with no correction — lost > 0 as designed
(v2.2 damage was amplitude-only, lost 0.0000).

| mode | kept_shell | lost_shell | cryst_shell | kept_core | damage_shell |
|---|---|---|---|---|---|
| self_corrector | **0.6557** | **0.0014** | 0.6772 | 0.9233 | **0.3228** |
| sham | 0.3010 | 0.2981 | 0.2773 | 0.9233 | 0.7227 |
| strength_gated | 0.2908 | 0.0119 | 0.2885 | 0.9233 | 0.7115 |
| uniform_need | 0.6409 | 0.0052 | 0.6107 | 0.9233 | 0.3893 |
| filled_core | 0.6555 | 0.0014 | 0.6775 | 0.9373 | 0.3225 |
| no_correction | 0.1287 | 0.0999 | 0.1226 | 0.9233 | 0.8774 |

Observer diff exactly 0.0.

## Honest reading

- **Need-gating fixes the v2.2 flaw:** help delivered where
  sites are weak/disagreeing repairs kept 0.1287 -> 0.6557
  (+0.5270), lost 0.0999 -> 0.0014. Strength-gated (v2.2-style,
  help where already strong) kept only 0.2908.
- **Sham loses now (H4/H12):** sign-shuffled field kept 0.3010,
  lost 0.2981 — worse than no correction on lost. Content of
  the neighbour field matters once deposit is need-targeted.
- **Targeting matters, modestly (H6):** uniform need kept
  0.6409 vs targeted 0.6557 (+0.0148) — real but small; most
  of the repair is neighbour consensus itself.
- **Hollow shell not worse (H7):** filled_core shell kept
  0.6555 ≈ hollow 0.6557; hollow core untouched (kept_core
  0.9233 = no_correction exactly). Caveat: filled core kept
  0.9373 > hollow 0.9233 — filling helps the core itself;
  hollow preserves, it does not improve.
- **Repair is partial:** cryst_shell only 0.6772, residual
  damage 0.3228 after 6 sweeps. 12/12 = mechanics consistency
  of the need-gated design, not full recovery.
- Mechanism disclosed: patterns are smooth by construction, so
  neighbour consensus carries real information; damage used h
  as adversary, corrector used no h. No nature claim.
- Next falsifiable candidates: more sweeps vs saturation,
  need-gate on non-smooth patterns (consensus should fail),
  serpentine path length/curvature dose.

Prior FAILs untouched (v2.2 4/12 stays). README/MANIFEST not
updated (push-time if Jean says Push).

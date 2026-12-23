<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Architecture — two layers, plugin-ready

## Layer 1: scientific core (`infinity.py`, `checks_*.py`)

Pure, extensible, holographic-metaphor membrane frame
with crystallization. No avatar, commerce, or UI concepts inside
the core. Classical toy only; measured, preregistered, FAILs kept.

### Core API

```python
import infinity as I
out = I.run(seed, **I.V03_CANONICAL)          # canonical dynamics
out = I.run(seed, ellipse="locked",           # v0.5.0 mechanisms
            symmetry_project=True, anneal_at=20,
            portal_mode="gated", recreate=True, bmax=96)
# out: crystallized, symmetry_error, D_final, inheritance_delta,
# portal_flux, bubbles_final, spawns, max_generation, traj, ...
agg = I.arm(seeds, **kw)                      # mean over seeds
```

Mechanism parameters (each ablatable, defaults canonical):
`portal_mode` none/gated/open · `portals` density ·
`ellipse` rotating/fixed/present/scrambled/locked ·
`ellipse_period/ecc/total` · `calib` soft symmetry field ·
`symmetry_project` hard projection · `alpha` self-knowing gain ·
`inertia` + `anneal_at` momentum cooling · `relax`
under-relaxation (pilot-rejected, kept for ablation) ·
`recreate/bmax/spawn_theta/spawn_cooldown` self-recreation ·
`cull_at/cull_frac` resilience control · `observer_hook`
read-only per-step state (exact-zero diff audited).

### Plugin rule — add any software idea, scientifically

1. New idea = new named parameter/field, default off, canonical
   bit-identical when off (test required).
2. New frozen prereg before any scored arm: hypotheses, bars,
   fresh disjoint seeds, controls (three-arm portal matrix
   where coupling is claimed), pilot seeds disclosed/excluded.
3. Bars never move after a FAIL; corrected observables need a
   mechanical diagnosis in the prereg (see v0.5.0).
4. Results MD+JSON, README section, tests, then push.
   Workflow files never in snapshot pushes (GitHub App limit).

### Performance / benchmarks

Partner coupling is a mean over bubbles: compute O(cap ×
membranes × 16²) per step, memory O(cap × membranes × 16²) —
linear in cap by construction. Measured v0.5.0 H9 (steps=120,
this machine; exact numbers in `results_v0.5.0.md`): cap
12→96 crystallization invariant within bar, generation depth
grows, seconds/run and µs/bubble-step reported per cap.
Long-horizon fluidity H8: 400 steps stable. One-bubble
infinity H10: 1 → 48 bubbles, generation ≥ 4. "Infinity" is
the recursion rule; the cap is honest and priced in compute.

## Layer 2: avatar creation software (on top)

`avatar-frame.html` + `UNIVERSAL_AVATAR_FRAME.md`. Consumes
Layer 1 concepts only through a config surface: bubble
membranes = persona/memory states, crystallization = internal alignment score (uncalibrated),
gated portals = aligned-help coupling, ellipse = past/present/
future weighting, self-recreation = variant states. Empathy
gates, cultural authority, human approval, audit ledger live in
Layer 2 — never inside the scientific core, so the science stays
clean and the product stays governed.

## Support / investor surface

`SUPPORT.md` one-pager: what is measured, what is prototype,
what is proposal (Matrix Zenodo 25546972), commercial paths,
honest limits, terms-in-writing / no-up-front-fee rule.

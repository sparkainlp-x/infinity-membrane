<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.6.0–v0.6.2 — Membrane Collision (CERN metaphor only)

Classical toy ONLY. No particle/nature claim. Fresh paired seeds
n=96+96 each version, FAILs kept forever.

## v0.6.0 — 6/9, FAILs kept
Pre-collision field too weak (cryst 0.125): impulse was the main
crystallization driver. H1 gated-open −0.0003 FAIL, H3 off-axis
−0.185 FAIL, H5 energy helped +0.361 FAIL (bar: harm). H2/H4/H6/
H7/H8/H9 PASS. Design flaw disclosed, not hidden.

## v0.6.1 — 4/9, FAILs kept
Strong pre-phase: final cryst saturates 1.000 every arm after
15 recovery steps, so final endpoint cannot see the collision.
Immediate cryst_post: gated 1.000, open 0.849. Endpoint flaw
disclosed; v0.6.2 freezes cryst_post as primary.

## v0.6.2 — 8/9, H3 FAIL kept
Seeds 6610000s/6620000s. Primary / robustness:

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1 gated−open cryst_post | +0.150 | +0.150 | PASS |
| H2 gated−none cryst_post | 0.000 | 0.000 | PASS |
| H3 open b=4 − b=0 cryst_post | −0.012 | −0.012 | **FAIL** |
| H4 deposited E .5/1.5/3 | .132/1.190/4.759 | same | PASS |
| H5 open E3−E0.5 cryst_post | −0.173 | −0.173 | PASS |
| H6 symmetry projection | −100% err | −100% | PASS |
| H7 overlap−outside damage | +0.344 | +0.343 | PASS |
| H8 open recovery | +0.150 | +0.150 | PASS |
| H9 observer diff | 0.0 | 0.0 | PASS |

Finding: a gated collision between crystallized membranes does
zero damage (cryst_post 1.000 = no collision), open collision
damages only the overlap footprint (−0.150, overlap damage
exceeds outside by 0.344), damage grows with energy proxy, and
15 recovery steps fully repair it. Off-axis does NOT protect
(H3 FAIL: b=4 slightly worse, mask lands on a more fragile
pattern region) — impact parameter is not a shield in this toy.

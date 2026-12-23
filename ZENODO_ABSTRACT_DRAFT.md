<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Zenodo abstract — DRAFT, ON HOLD

> **Status: HOLD. Do not upload.** This file is a local draft
> prepared 2026-12-22 for Jean's review. Nothing has been
> submitted to Zenodo, no DOI has been minted or claimed for
> this repository, and no deposit should be made until Jean
> approves the exact title, abstract, version, and file list.
> The Spark AI Matrix record (https://zenodo.org/records/25546972)
> is a separate proposal/design deposit; it is not a deposit of
> this code or these results.

## Proposed title

Infinity Membrane: a preregistered classical toy simulation of
gated coupling, symmetry calibration, and recursive spawning
between array groups — with FAILs kept

## Proposed abstract

Infinity Membrane is an open-source classical toy simulation
(Python, AGPL-3.0-only) built around a single update equation
for groups of 16×16 arrays. Evocative names in the code —
"bubble universes", "wormhole portals", "time ellipse",
"self-knowing factor", "self-recreation", "collision" — are
metaphor labels for plain mechanisms: array groups, gated
coupling masks between groups, weight allocation across
memory/state/target pattern, a carrier-crystallization
statistic that scales coupling gain, recursive spawning of
mutated duplicates up to a stated cap, and overlap-footprint
damage between two array groups. No claim is made about
nature, real universes, wormholes, spacetime, gravity,
quantum mechanics, brains, consciousness, or living systems;
everything measured is synthetic, produced by the code on
stated seeds.

Each version (v0.1.0–v1.1.0) was preregistered with frozen
pass/fail bars before its scored runs, evaluated on fresh
paired primary and robustness seed sets (typically n=96+96),
and reported with FAILs retained. Headline measured results:
gated coupling beats no coupling and open coupling, and open
coupling at 30% density collapses crystallization
(0.378 vs 0.899 gated, v0.2.0, 8/8); allocating weight to
past+future beats present-only, but ellipse rotation itself
adds nothing (v0.1.0 H4 FAIL, confirmed by a scrambled null
in v0.3.0, 7/9); more duplicate membranes per group do not
help (v0.1.0 H8 FAIL); inheritance at spawning is lossy
(−0.16 crystallized at birth, v0.3.0 H3 FAIL) and recovery
is by re-crystallization; no PT invariance and no residual
mutual-information signature of gated coupling (v0.4.0, 4/6),
repaired legitimately as full-cycle stationary return and
transient conditional MI without moving the bars (v0.5.0,
9/10, generation-depth FAIL kept); proper CHSH S saturates
the classical ceiling at 2.000 and never exceeds it; the
observer shadow-read difference is exactly 0.0 in every
version. Later toy modules extend the same discipline:
collision damage/repair (v0.6.2 8/9, v0.7.0 9/12, FAILs
kept), a passive synthetic source→conductive-layer→electrode
reconstruction chain (v0.8.0 7/10), crystal-symmetry
projection geometry (v0.9.0 8/10), a passive microvolt
sensing chain with noise/CMRR/clipping/quantization
arithmetic (v1.0.0 7/10), and binaural beat recovery with
Kuramoto phase-locking of synthetic oscillators (v1.1.0
9/10). None of these is a physical, medical, entrainment,
healing, or stimulation measurement; validators in the code
reject stimulation and healing/energy configurations. A
second layer, a universal avatar-frame config schema,
validator, and HTML prototype with empathy and
cultural-authority gates, is included as draft software;
story packs are pending and no performance or deployment
claim is made. The deposit would contain the code, frozen
preregistrations, result tables (JSON + Markdown), browser
games, and a 74-test suite, so every number above can be
re-run and checked.

## Proposed keywords

classical toy simulation; preregistration; falsifiable
benchmarks; gated coupling; symmetry calibration; recursive
spawning; negative results; synthetic data; avatar frame;
open science

## Proposed metadata (blanks are Jean's to fill/approve)

- Resource type: Software (to confirm)
- Creator: Jean-Francois Brisson (Spark AI NLP)
- Affiliation: ____ (leave blank unless Jean states one)
- ORCID: ____ (only if Jean provides it)
- Version: ____ (tag the exact commit deposited)
- Licence: AGPL-3.0-only
- Related identifier (proposal/design, not results):
  10.5281/zenodo.25546972 — relation type to confirm before
  use; do not imply this deposit is that proposal or vice
  versa.
- Communities: ____ (Jean's choice; none assumed)

## What a deposit would contain (proposed, not assembled)

- Source code and browser games at one pinned commit
- `prereg_v*.md` frozen bars and `results_v*.md/.json` tables,
  FAILs included
- README with metaphor-vs-falsifiable and synthetic-vs-physical
  separation tables; `METHODS_LIMITS.md`
- Test suite (74 tests) and run commands

## Claims this abstract deliberately does NOT make

- No physical, quantum, gravitational, cosmological, brain,
  consciousness, medical, healing, entrainment, or
  stimulation claim.
- No external validity: passing these synthetic tests does
  not validate real-world human, cultural, economic, or
  hardware performance.
- No traction, funding, partnership, or endorsement claim.
- No DOI, download, or citation claim for this repo until a
  deposit actually exists.

## Checklist before any upload (all Jean-gated)

1. Jean approves exact title/abstract/keywords above.
2. Version and commit pinned; README numbers re-checked
   against that commit; tests run green at that commit.
3. File list assembled from the pinned commit only; no
   workflow files, no private material.
4. Metadata blanks filled by Jean (affiliation/ORCID/
   communities) or left blank.
5. Upload and publish are Jean's steps; only then is a DOI
   real and citable.

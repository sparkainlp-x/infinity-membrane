<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Universal Avatar Frame — spec

**Input idea / context / culture / commerce → guided arrow →
empathetic performing avatar.** Two layers, cleanly separated:

## Layer 1 — Pure scientific core (Infinity Membrane)

Holographic membrane frame, crystallization, extensible structure.
Classical toy simulation, measured with frozen preregistrations,
FAILs kept. Duplicate membranes → bubble universes → gated
wormhole portals → past–present–future time ellipse → symmetry
calibration (projection) → self-knowing determinative factor →
self-recreation (spawned child bubbles, honest cap). Ultra-
performant by construction: partner coupling is a mean over
bubbles, arrays O(cap × membranes × 16 × 16), compute linear in
cap (measured in v0.5.0 H9). Ready for modifications: every
mechanism is a named parameter with an ablation; new software
ideas plug in as new fields/arms under a new frozen prereg,
never by moving old bars. See `ARCHITECTURE.md` for the
API/plugin surface and benchmarks.

Philosophical/conceptual frame: the holographic frame is light
between humans. A personal character created by the community
carries its language and stories; crystallization is when the
character's state aligns with its approved target — confidence
you can measure, not a feeling you claim. Gated portals are the
ethics of the system in one rule: pass aligned help, refuse drag.

## Layer 2 — Avatar creation software (on top)

`avatar-frame.html` is the working prototype: input form
(idea, context, culture/community, commercial mode, language,
persona, portal mode) → avatar config JSON → live bubble-
membrane core (persona/memory states, crystallization
confidence, generation depth, ellipse weights) → performing
avatar panel with empathy gates. Input → config mapping:

| Input | Avatar config |
|---|---|
| Idea | Performance goal (future anchor of the ellipse) |
| Context | Present anchor: place, audience, constraints |
| Culture/community | Memory anchor + cultural-authority gate; story/language packs only with approval |
| Commercial mode | Community centre / retail window / museum / gym / restaurant / education / events / accessibility |
| Language | Global language packs; Indigenous languages community-led only |
| Persona | Name, face, voice, approved script set |
| Portal mode | Gated (default) / open / none — coupling between persona-state bubbles |

Bubble membranes as persona states: each bubble is a persona/
memory state (greeting, story, offer, accessibility help…);
crystallization per bubble is confidence in that state; gated
portals let confident states help forming ones; self-recreation
spawns variant states (new language, new sector) from
crystallized parents, generation-tracked, capped.

## Empathy gates (hard rules, not vibes)

1. Dignity first — never mock, rush, shame, or pressure.
2. Accessibility — captions, plain language, large text, audio.
3. Cultural authority approves stories, language, imagery.
4. Refuse instead of guessing — low crystallization asks a human.
5. No medical/financial/safety advice beyond approved scripts.
6. Audit ledger — every performance logged with approver.
7. Human approval of exact content before public performance.

## Config schema + validation (0.1-draft)

Example: `examples/avatar-museum-sparky.json` (Sparky, community
museum, EN/FR, New Brunswick). Structural schema:
`examples/avatar-config.schema.json`. Semantic validator:
`avatar_config.py` (`python avatar_config.py CONFIG.json`) —
valid ≠ performance-ready: pending/unversioned story packs are
a valid draft that must not perform publicly. Cultural
validation sheet: `examples/cultural-validation-sparky-nb-musee-001.md`
(SPARKY-NB-MUSEE-001, signature blanks blank).

Adjudication of the first pasted draft (2026-12-22), against
the measured core:

- **Ellipse weights [0.37, 0.46, 0.07] sum to 0.90 — correct,
  not an error.** Canonical `ellipse_total` is 0.9, not 1.0;
  never renormalize to 1 (validator errors on sum 1.0 at total
  0.9). But those weights are a rotating snapshot (range
  0.06–0.54 at ecc 0.8); with `lock_policy` locked after
  1 cycle the locked allocation is equal thirds
  [0.30, 0.30, 0.30]. Example uses the locked thirds and
  states `ellipse_total` explicitly.
- **Escalation threshold 0.40 is too low.** Crystallization
  scale: canonical gated mean ~0.87, confident ≥0.85, forming /
  spawn floor 0.60, event theta 0.55. At 0.40 a low-confidence
  state performs instead of escalating (browser nodes starting
  ~0.33–0.38 would escalate, then perform while still
  unformed). Example threshold is 0.60; validator warns below
  0.60. `avatar-frame.html` enforces it on approval.
- **`generation_depth_cap: 0` disables self-recreation** —
  initial bubbles only, bubble-cap headroom unused. Legitimate
  only as an explicit governance choice
  (`recreate_enabled: false`). The core itself bounds recursion
  by bubble cap, not generation. Example: cap 3,
  `recreate_enabled: true`, `spawn_theta: 0.60`.
- Kept as pasted: bilingual EN/FR with fallback, accessibility
  all true, cultural authority required, story packs pending,
  gated aligned-help-only portals, autonomy disclosure,
  prohibited medical/financial/safety advice, audit ledger
  (plus `config_hash`, `escalation_reason`). Flagged:
  `visual_asset_ref` is opaque until resolved to an approved
  asset.

## Honest autonomy limits

The avatar is a governed software character. "Empathetic" =
designed behaviour rules + approved scripts + confidence gating,
not felt emotion. "Autonomous" = it runs an approved performance
loop and spawns persona-state bubbles in calculation; a human
owns content, culture, commerce terms, and the decision to
perform. No consciousness, sentience, or medical claim. The
scientific core is a classical toy; it does not prove anything
about brains, universes, or quantum mechanics.

## Commercial paths

Avatar software licence; holographic frame + monthly content;
AI Community Centre (Matrix proposal,
https://zenodo.org/records/25546972 — proposal/design, not
results); audit/replication sprint on the measured core;
conference & education. No traction, funding, partnership, or
endorsement claimed. Terms in writing before any payment; no
up-front fee to intermediaries; Jean approves every send.

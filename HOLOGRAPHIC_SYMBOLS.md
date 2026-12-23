<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Holographic Symbols Index — duplicate symbols, linked

One canonical registry (`holographic_symbols.py`); each symbol is duplicated as a linked card in every module where it carries meaning. Same glyph, same meaning, links back to definition, code, page, and results. Classical toy / governed software only — symbols label simulation mechanics and governance rules, not nature, brains, or healing.

Visual page: [holographic-symbols.html](holographic-symbols.html)

## Symbols

### ∞ Infinity recursion (`infinity`)

Recursion rule with an honest cap: a crystallized bubble spawns a mutated child, capped (24 canonical). Not literal infinity.

Aliases: infinity membrane, self-recreation.

- **Infinity core** — duplicate membranes, bubble cap: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Universal Avatar Frame** — generation depth, capped autonomy: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)
- **Membrane collision** — colliding bubble membranes: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)

### ◯ Bubble universe (`bubble`)

A group of membrane arrays. Metaphor label only; not a universe.

Aliases: bubble, membrane group.

- **Infinity core** — group of membranes: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Membrane collision** — one colliding partner: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)
- **Universal Avatar Frame** — persona/memory state holder: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

### ⦿ Gated portal (`portal-gate`)

Coupling mask passing only aligned help (max(partner, 0)); open portals also pass drag. The gate is the mechanism that makes growth safe.

Aliases: gate, gated, aligned help only.

- **Infinity core** — gated wormhole portals: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Membrane collision** — gated impulse: zero damage: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)
- **Brain-water electrode** — gated membrane interface: [code](brain_water.py) · [page](brain-water-game.html) · [doc/results](BRAIN_WATER_ELECTRODE.md)
- **Universal Avatar Frame** — empathy/human gate, aligned help only: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

### ◐ Time ellipse (`time-ellipse`)

Past (memory), present (x), future (target h) weights; canonical total 0.9, locked thirds 0.30/0.30/0.30. Allocation wins, rotation adds nothing (FAIL kept).

Aliases: ellipse, past present future.

- **Infinity core** — past/present/future weights: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Universal Avatar Frame** — memory / live moment / goal weights: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

### ❄ Crystallization (`crystallization`)

Fraction of sites crystallized on target, in [0, 1]; spawn theta 0.60, confident >= 0.85. In the avatar frame it is confidence: below 0.60, ask a human.

Aliases: cryst, confidence.

- **Infinity core** — cryst metric, spawn rule: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Membrane collision** — cryst_post damage/recovery: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)
- **Universal Avatar Frame** — confidence, human escalation: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

### ◎ Shadow observer (`observer`)

Read-only shadow copy each step; write raises, no RNG, return ignored. Measured diff 0.0: watching changes nothing.

Aliases: observer diff, watching.

- **Infinity core** — observer diff 0.0: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Membrane collision** — observer shadow 0.0: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)
- **Brain-water electrode** — observer 0.0: [code](brain_water.py) · [page](brain-water-game.html) · [doc/results](BRAIN_WATER_ELECTRODE.md)
- **Crystal symmetry** — observer 0.0: [code](crystal_symmetry.py) · [page](crystal-symmetry-game.html) · [doc/results](results_v0.9.0.md)
- **Voltage chain** — observer 0.0: [code](voltage.py) · [page](voltage-game.html) · [doc/results](results_v1.0.0.md)
- **Binaural beat** — observer 0.0: [code](binaural.py) · [page](binaural-game.html) · [doc/results](results_v1.1.0.md)

### ✦ Membrane collision (`collision`)

Two crystallized bubbles exchange an impulse over an overlap mask; impact parameter and energy proxy set damage. CERN is a geometry metaphor only.

Aliases: impact, CERN metaphor.

- **Membrane collision** — impact, damage footprint, recovery: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)

### 💧 Water medium (`water`)

Passive medium layer between synthetic source and electrodes; saline reconstructs best, tap worst, drying hurts. No brain/EEG claim.

Aliases: saline, conductivity.

- **Brain-water electrode** — tap/saline/seawater layer: [code](brain_water.py) · [page](brain-water-game.html) · [doc/results](BRAIN_WATER_ELECTRODE.md)
- **Crystal symmetry** — medium inside crystal shell: [code](crystal_symmetry.py) · [page](crystal-symmetry-game.html) · [doc/results](results_v0.9.0.md)
- **Voltage chain** — saline path to ring electrodes: [code](voltage.py) · [page](voltage-game.html) · [doc/results](results_v1.0.0.md)

### ⊙ Electrode ring (`electrode`)

Passive sensing contacts; more electrodes and better coverage beat layout symmetry. Nothing is applied to a human.

Aliases: electrode array, ring layout.

- **Brain-water electrode** — electrode array geometry: [code](brain_water.py) · [page](brain-water-game.html) · [doc/results](BRAIN_WATER_ELECTRODE.md)
- **Crystal symmetry** — ring inside symmetric shell: [code](crystal_symmetry.py) · [page](crystal-symmetry-game.html) · [doc/results](results_v0.9.0.md)
- **Voltage chain** — C6 ring, impedance divider: [code](voltage.py) · [page](voltage-game.html) · [doc/results](results_v1.0.0.md)
- **Binaural beat** — ring senses beat-modulated pattern: [code](binaural.py) · [page](binaural-game.html) · [doc/results](results_v1.1.0.md)

### ⬡ Crystal symmetry (`crystal`)

Symmetric shell geometry (C6/C3/C2 orbit projection). Helps a truly symmetric source, destroys an asymmetric one: symmetry is a strong prior, costly when wrong. Geometry only, no healing/energy claim.

Aliases: C6, hex lattice, quartz geometry.

- **Crystal symmetry** — orbit projection, hex lattice: [code](crystal_symmetry.py) · [page](crystal-symmetry-game.html) · [doc/results](results_v0.9.0.md)
- **Voltage chain** — C6 projection in volts: [code](voltage.py) · [page](voltage-game.html) · [doc/results](results_v1.0.0.md)
- **Binaural beat** — C6 projection of beat pattern: [code](binaural.py) · [page](binaural-game.html) · [doc/results](results_v1.1.0.md)
- **Universal Avatar Frame** — symmetry: projection in config: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

### ⚡ Passive voltage (`voltage`)

Sensed microvolt signal chain only: divider, noise floor, CMRR, gain/offset, ADC. No voltage or current applied to a human; validator rejects stimulation configs.

Aliases: microvolts, signal chain.

- **Voltage chain** — uV chain, clipping, common-mode: [code](voltage.py) · [page](voltage-game.html) · [doc/results](results_v1.0.0.md)
- **Binaural beat** — 50 uV pattern over 1 uV floor: [code](binaural.py) · [page](binaural-game.html) · [doc/results](results_v1.1.0.md)

### ∿ Binaural beat (`binaural`)

Left/right carriers fc -/+ delta/2; envelope oscillates at delta, recovered exactly, mono null. Software phase-locking only; no entrainment claim.

Aliases: beat frequency, delta.

- **Binaural beat** — beat recovery, Kuramoto locking: [code](binaural.py) · [page](binaural-game.html) · [doc/results](results_v1.1.0.md)

### 💙 Sparky blue heart (`sparky-heart`)

Avatar persona mark: dignity first, cultural authority approves stories, human owns content and culture. Persona, not consciousness.

Aliases: Sparky, blue heart.

- **Universal Avatar Frame** — persona, empathy gates, audit ledger: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

### ✗ FAIL kept (`fail-kept`)

Preregistered bars never move; failed items stay in the record with exact numbers. The discipline is the asset.

Aliases: negative result, honest limits.

- **Infinity core** — v0.1/v0.3/v0.4/v0.5 FAILs kept: [code](infinity.py) · [page](infinity-game.html) · [doc/results](README.md)
- **Membrane collision** — off-axis, fatigue, scattering FAILs: [code](collision.py) · [page](collision-game.html) · [doc/results](results_v0.7.0.md)
- **Brain-water electrode** — shunt/gate/SNR FAILs: [code](brain_water.py) · [page](brain-water-game.html) · [doc/results](BRAIN_WATER_ELECTRODE.md)
- **Crystal symmetry** — coverage/alignment FAILs: [code](crystal_symmetry.py) · [page](crystal-symmetry-game.html) · [doc/results](results_v0.9.0.md)
- **Voltage chain** — divider/impedance/ADC FAILs: [code](voltage.py) · [page](voltage-game.html) · [doc/results](results_v1.0.0.md)
- **Binaural beat** — projection-benefit FAIL: [code](binaural.py) · [page](binaural-game.html) · [doc/results](results_v1.1.0.md)
- **Universal Avatar Frame** — pending story packs: not ready: [code](avatar_config.py) · [page](avatar-frame.html) · [doc/results](UNIVERSAL_AVATAR_FRAME.md)

## Duplicated per module

- **Infinity core** (core): ∞ ◯ ⦿ ◐ ❄ ◎ ✗
- **Membrane collision** (collision): ∞ ◯ ⦿ ❄ ◎ ✦ ✗
- **Brain-water electrode** (brain-water): ⦿ ◎ 💧 ⊙ ✗
- **Crystal symmetry** (crystal): ◎ 💧 ⊙ ⬡ ✗
- **Voltage chain** (voltage): ◎ 💧 ⊙ ⬡ ⚡ ✗
- **Binaural beat** (binaural): ◎ ⊙ ⬡ ⚡ ∿ ✗
- **Universal Avatar Frame** (avatar): ∞ ◯ ⦿ ◐ ❄ ⬡ 💙 ✗

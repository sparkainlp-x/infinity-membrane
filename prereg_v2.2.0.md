<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v2.2.0 — Synergy: sequential flash + wormhole portal

Frozen 2026-12-24 before implementing v2.2.0 and before any v2.2.0
scored arm ran. No pilot arm. Jean's direction: "Synergie flash
worn hole" (synergy flash wormhole). Following v2.1.0 (10/12,
tests 177/177, local; H1/H3 FAILs stay). Fresh paired seeds
A `19510000+i`, B `19520000+i`, i=0..63 (n=128), disjoint from
prior splits. Local only; nothing pushed by this experiment.

Classical toy ONLY. No claim about nature, real wormholes,
spacetime, brains, consciousness, or living systems. "Wormhole"
labels a portal coupling mask (the lemniscate crossing zone);
"flash" labels a sequential internal repair cycle in software,
never a visual/screen flash. Kept/lost are dimensionless
mean-squared-amplitude proxies.

## Frozen design (2x2 factorial + controls)

- Geometry/state as v1.9/v2.0: 16x16, lemniscate loop (64 sites),
  crossing zone (24 sites), 2 bubbles, hB = flipud(hA),
  x0 = -0.85h + 0.10 noise, 10 pre-steps to crystallize.
- Damage event (all modes, identical): open partner impulse
  E=1.5 through the crossing zone (v1.9 open collision), applied
  in arctanh space. Measure post-damage baseline. No recovery
  _step phase afterwards (v1.9/v2.0 lesson: recovery saturates
  and erases the signature); repair is only the mechanisms below.
- Wormhole portal (factor W): one-shot partner transfer through
  the crossing zone only, gain 1.5. Gated: impulse =
  1.5 * max(partner*h, 0) * h (aligned help only, as v1.9/v2.0).
  Open: impulse = 1.5 * partner (ungated). Sham: partner signs
  shuffled across zone sites (rng seed+999983, magnitudes kept,
  v2.0 sign-sham), then the same gate.
- Sequential flash (factor F): K=6 sequential flashes on loop
  sites, each flash pulls x toward its own mirror-symmetric
  component: z += 0.35 * (0.5*(x+fliplr(x)) - x) in arctanh
  space, recomputed each flash. No target h is used by flash;
  it propagates/spreads whatever pattern is present.
- Order in synergy modes: wormhole deposit first, then the
  6 sequential flashes (portal deposits aligned pattern at the
  crossing; flashes spread it along the loop).
- Modes: synergy_gated (W gated + F), synergy_open (W open + F),
  flash_only (F), wormhole_only (W gated), none (damage only),
  sham_synergy (W sham + F).
- Metrics: loop kept/lost, zone kept, cryst loop/zone;
  damage = cryst_pre_damage - cryst_post_repair (zone and loop).
- Observer: read-only copies, ignored; diff exactly 0.0.

Synergy is scored as a true interaction, not just "both help":
interaction = kept(synergy_gated) - kept(flash_only)
            - kept(wormhole_only) + kept(none), loop kept.

## Hypotheses (bars frozen)

- H1 synergy_gated loop kept >= flash_only + 0.02.
- H2 synergy_gated loop kept >= wormhole_only + 0.02.
- H3 interaction >= +0.01 (super-additive synergy).
- H4 synergy_gated zone damage <= synergy_open zone damage - 0.05.
- H5 synergy_gated loop kept >= synergy_open + 0.02.
- H6 sham_synergy loop kept <= synergy_gated - 0.02.
- H7 synergy_gated loop lost <= none loop lost - 0.02.
- H8 synergy_gated zone damage <= none zone damage - 0.05.
- H9 flash_only loop kept >= none + 0.01.
- H10 wormhole_only zone kept >= none zone kept + 0.02.
- H11 observer diff exactly 0.0.
- H12 geometry 0 < zone < loop < 256 and damage sanity:
  none zone damage >= 0.05.

FAILs stay in the record. No bar moves after seeing results; a
fix would be a new version with fresh seeds. Disclosed by
construction: the wormhole gate uses h (aligned-help filter as
in v1.9/v2.0), so gated-vs-open contrasts are partly built in;
the informative contrasts are the interaction H3 (flash uses no
h), sham H6, and whether flash alone (H9) does anything.

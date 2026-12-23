<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Claim Audit — infinity-membrane (local tree, 2026-12-22 AST)

Audit of tests, preregistrations, results, and claim tiers in
`~/workspace/infinity-membrane`. Local only; nothing pushed.
The local tree has no `.git`, so no commit was verified here;
`METHODS_LIMITS.md` pins `main@6254ccc` (see Stale items).

**Headline verdict:** every scored claim in this repo is a claim
about synthetic arrays / software arithmetic. There are **zero
external/physical observations** — no hardware, human, animal,
EEG, water, crystal, particle, or field measurement anywhere in
the tree. Physical vocabulary (wormhole, bubble universe, CERN,
brain, crystal, voltage, binaural) is metaphor or textbook-formula
arithmetic on synthetic inputs, and the repo says so consistently.
That boundary is the repo's strongest feature; keep it verbatim
in any public copy.

## 1. Test inventory — 74 tests, 74/74 pass

Run 2026-12-22: `pytest` is not installed in this environment
(`python3 -m pytest` → "No module named pytest", Python 3.12.3,
numpy 1.26.4), so the suite was executed with a minimal harness
that stubs only `pytest.raises` (the sole pytest feature used,
3 calls in `test_infinity.py`) and calls each `test_*` function
directly. Result: **74/74 passed, 0 failed**, ~3.2 s. Re-run with
real pytest before citing externally; the harness does not test
fixtures/parametrization (none are used).

| File | Tests | Covers (all synthetic/software) |
|---|---:|---|
| `test_infinity.py` | 28 | Core `infinity.py`: mirror patterns, ellipse weights (sum 0.9, rotation), determinism, observer read-only exact-zero, recreation cap, portal ablation, invalid args, cryst/D bounds, v0.2/v0.3/v0.4/v0.5 canonical-frozen fields, seed disjointness, scrambled matched null, cull/regrow, inheritance delta, CHSH ceiling, PT/MI/visibility synthetic, projection exact symmetry + locked weights, scaling |
| `test_avatar_config.py` | 7 | Avatar config validator: example valid but not performance-ready, approved packs → ready, pasted-draft flags, weights≠0.9 error, cap-0 contradiction, governance hard rules, schema JSON valid |
| `test_holographic_symbols.py` | 8 | Symbol registry: clean + links exist, required modules covered, duplicate glyph/id/alias/module-link detection, unknown module/broken link, intentional sharing not an error, generated index files match registry |
| `test_collision.py` | 6 | v0.6.2 collision: gated no damage, open damage, deposited-energy monotonic, observer zero, recovery, bad mode |
| `test_voltage.py` | 6 | v1.0 voltage chain: Johnson-noise scale, divider, ADC LSB, offset clipping, passive-only safety validator, observer read-only |
| `test_binaural.py` | 5 | v1.1 binaural: beat recovery, mono null, phase-locking, ring/observer, validator |
| `test_collision_v070.py` | 5 | v0.7 collision sweep: energy, gated zero, near-miss, observer, radius |
| `test_crystal_symmetry.py` | 5 | v0.9 crystal symmetry: orbit projection averaging, ring layout symmetry, symmetric-source std, claim validator, observer read-only |
| `test_brain_water.py` | 4 | v0.8 brain-water: saline beats dry, safety validator, observer read-only, electrode geometry |
| **Total** | **74** | |

Test character: unit/property checks of the toy code and its
validators. Passing them verifies the software does what the
preregs say; it validates nothing about nature, devices, or
people (`METHODS_LIMITS.md` states this correctly).

## 2. Preregistrations and results — 13 versions, 94/122, 28 FAILs kept

13 preregs (`prereg_v0.1.0` … `prereg_v1.1.0`, incl. v0.6.1/v0.6.2),
13 `results_*.json`, 11 `results_*.md` (v0.6.0/v0.6.1 have no
standalone MD; both are reported inside `results_v0.6.2.md`).
Pattern per version: bars frozen before scored arms, fresh paired
seeds (typically n=96+96, primary + robustness, both must pass),
pilot seeds disclosed/excluded where used, FAILs retained and
never re-scored under moved bars.

| Version | Score | FAILs kept (hypothesis) |
|---|---:|---|
| v0.1.0 core mechanisms | 8/10 | H4 rotation (−0.0030), H8 duplication M8−M2 (−0.0207) |
| v0.2.0 pilot lessons confirmed | 8/8 | — (v0.1.0 FAILs remain in record) |
| v0.3.0 audit adjudication | 7/9 | H3 inheritance delta (−0.159), H8 rotating−scrambled null (−0.005) |
| v0.4.0 Checks 8/9 adjudication | 4/6 | H2 PT residual (0.342 > 0.10 bar), H3 residual MI gated−uncoupled (−0.016 nats) |
| v0.5.0 repair + scaling | 9/10 | H8 long-horizon mean generation 2.69 < bar 3 at cap 24 (stability itself passed) |
| v0.6.0 collision | 6/9 | H1 gated−open, H3 off-axis, H5 energy (weak pre-phase; impulse drove cryst — disclosed) |
| v0.6.1 collision, strong pre-phase | 4/9 | H1, H3, H5, H7, H8 (final endpoint saturated at 1.000 — disclosed; endpoint flaw) |
| v0.6.2 collision, immediate endpoint | 8/9 | H3 off-axis does not protect (−0.012) |
| v0.7.0 collision deep sweep | 9/12 | H6 fatigue (none), H7 partner-asymmetry, H12 scattering proxy saturated/invalid |
| v0.8.0 brain-water-electrode | 7/10 | H3 seawater shunt not shown, H4 gated≈open, H8 differential-SNR metric flaw (disclosed) |
| v0.9.0 crystal symmetry | 8/10 | H5 C3 ring loses to random layout, H6 axis alignment null |
| v1.0.0 voltage chain | 7/10 | H3 divider, H4 electrode impedance, H5 ADC bits (bars do not bite at 50 µV / gain 100) |
| v1.1.0 binaural frequency | 9/10 | H8 projection benefit on symmetric source (+0.013/+0.008 < +0.02 bar) |
| **Total** | **94/122** | **28 FAILs, all retained in results files and README** |

Disclosed irregularities (good practice, keep visible):
- v0.8.0 first execution scored 6/10 from an observer-test bug
  (writable copy of read-only view); bug fixed, same frozen seeds
  rerun → 7/10, bars never moved (`results_v0.8.0.md`).
- v1.1.0 pilot on excluded 900000s seeds disclosed in prereg;
  bars frozen after pilot, before fresh runs.
- v0.4.0/v0.3.0 rejected external bars (S>2 cosine correlator,
  PT ≤1e-3 below noise floor, audit G4/G5/G8 thresholds) are
  reported unscored with reasons, not silently dropped.
- v0.5.0 corrects observables (full-cycle return, transient
  conditional MI) with mechanical diagnosis; it does not
  re-score v0.4.0, whose FAILs stand.

## 3. Claim tiers — synthetic vs physical

### Tier S — Synthetic / software claims (supported, as scoped)
All 122 scored hypotheses and all 74 tests live here: properties
of the arrays and code (crystallization fractions, portal gating
effects, ellipse weight allocation, symmetry projection helping
symmetric and destroying asymmetric synthetic patterns, observer
exact-zero diffs, cap scaling ~linear in bubble cap, registry/
config validator behaviour, avatar confidence gating rules).
Supported only with their scope attached: "in this classical toy,
on these seeds, against these frozen bars."

### Tier F — Textbook-formula arithmetic on synthetic inputs
(Formula fidelity only; no device was measured.)
- v1.0.0 voltage: Johnson noise, impedance divider, ADC LSB/
  quantization, CMRR mismatch conversion, gain/offset clipping —
  computed at EEG-like scales (50 µV source, 1 µV analog floor)
  on a synthetic pattern. Shows which terms dominate *in the
  model chain*; it is not an electrode/amplifier measurement.
- v1.1.0 binaural: envelope beat recovery (exact, by arithmetic),
  mono null, Kuramoto phase-locking of software oscillators
  (PLV ~0.81 at Δ=10 Hz). Not brain entrainment.
- v0.9.0 crystal: C2/C3/C4/C6 orbit projection, hex-vs-square
  sampling geometry, anisotropic tensor blur. Quartz
  piezoelectricity/chirality explicitly not modelled.
- v0.8.0 brain-water: blur/noise medium labelled dry/tap/saline/
  seawater. Conductivity ordering is a model parameter choice,
  not a measured property of water; H3 FAIL (no seawater shunt)
  already blocks any "saline optimal" reading.
- v0.4.0/v0.5.0 CHSH: proper CHSH S saturates at 2.000 and never
  exceeds it — a classical-ceiling consistency check, the
  opposite of an entanglement claim. S_wave > 2 is documented as
  a cosine-correlator artifact.

### Tier P — Physical / empirical claims: NONE
No claim in the repo is backed by, or (read in full) asserts,
physical evidence: no real universes/wormholes/spacetime/gravity,
no quantum mechanics, no brains/EEG/consciousness, no healing/
energy/medical effect, no stimulation, no particle/CERN result,
no avatar performance with real users/cultures, no traction/
clients/funding/partnership (`SUPPORT.md` disclaims the last
explicitly). Any of those would require external observation
that does not exist yet — zero external observations is the
bottleneck, and no PASS count changes that.

### Tier M — Metaphor vocabulary (labels, not claims)
"Bubble universe" = group of arrays; "wormhole portal" = coupling
mask; "self-knowing" = carrier statistic D; "future" = target
pattern h; "infinity" = capped recursion (24 canonical, tested
to 96); "brain" = synthetic source grid; "crystal" = symmetric
shell geometry; "CERN" = collision-geometry vocabulary (real
centrality/impact-parameter inference has no toy analogue,
`results_v0.7.0.md`). Safe only while the Tier-S scope sentence
travels with the metaphor; stripped of it, these words overclaim.

### Validators — what they are and are not
Safety/claim validators (`brain_water.validate_safety`,
`crystal_symmetry.validate_claim`, `voltage.validate_voltage`,
`binaural.validate_binaural`, avatar governance rules) reject
config strings/flags for stimulation, applied voltage/current,
healing/energy, entrainment/medical claims, volume > −12 dBFS,
flash > 3 Hz. They are software guardrails encoding the claim
boundary — useful and tested — not safety certification, ethics
approval, or medical-device compliance. Real human work remains
credentialed-lab + ethics territory (`BRAIN_WATER_ELECTRODE.md`).

## 4. Stale / inconsistent items found

1. `README.md` Run section: "35 tests (28 core + 7 avatar
   config)" and lists only `run_v010.py`–`run_v050.py`. Actual:
   74 tests, runners through `run_v110.py`. Update before any
   external citation of test count.
2. `METHODS_LIMITS.md`: pinned to `main@6254ccc` with `35/35`
   and `9/10` examples — predates v0.6–v1.1 and the symbols
   index. Its own instruction says update the pin when the
   commit changes.
3. `SUPPORT.md` links Zenodo record 23644437; `README.md` links
   Matrix v1.3 record 25546972. One of them is stale — align.
4. `SUPPORT.md` marketing words "infinite … ultra-performant"
   sit next to the honest cap/linear-scaling numbers; keep the
   numbers, consider softening the adjectives to match Tier S.
5. `results_v0.6.0.md` / `results_v0.6.1.md` do not exist as
   standalone files (covered in `results_v0.6.2.md`); JSONs do.
   Fine if intentional — a reader globbing `results_*.md` sees
   11 of 13 versions.
6. AGPL header present on every `.py`/`.md`/`.html` file checked;
   the two `examples/*.json` files have none (JSON has no comment
   syntax — note only, not a defect).

## 5. Bottom line for public copy

Safe: "Classical toy simulation; 13 frozen preregistrations,
94/122 hypotheses passed, 28 FAILs kept; 74/74 unit tests;
observer exact-zero; gated portals / symmetry priors measured
in-silico." Unsafe without new external evidence: any sentence
implying effects on brains, bodies, crystals, water, particles,
universes, consciousness, healing, or real avatar users.

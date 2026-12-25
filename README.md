<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# ∞ Infinity Membrane

**Duplicate membranes → bubble universes → wormhole portals →
time ellipse → symmetry calibration → self-knowing factor →
self-recreation.** Jean's concept (2026-12-22), modelled literally
as a classical toy simulation, built on the SETIE core equation.

> **Honest limits.** Classical toy ONLY. No claim about nature,
> real universes, wormholes, spacetime, gravity, quantum
> mechanics, brains, consciousness, or living systems.
> "Bubble universe" = a group of arrays. "Wormhole portal" = a
> coupling mask between groups. "Self-knowing" = a carrier
> statistic. "Future" = the target pattern h. "Infinity" = a
> recursion rule with an honest cap (24 bubbles canonical).

## For a 5-year-old, then for a reviewer

Soap bubbles. Each bubble is a little world. Bubbles talk
through tiny doors. Good doors open, bad doors stay closed.
That picture is exact — here is its translation:

| 5-year-old words | Formal spec (`FORMAL_SPEC.md`) | Invariant / test |
|---|---|---|
| Bubble 🫧 | Group of 16×16 arrays, one update equation | Crystallized fraction vs frozen bar (v0.1 H1) |
| Good door opens 🚪✅ | `gate(s, eps)`: `s > eps` → aligned, passes `s` | `test_gate_aligned_misaligned_borderline` |
| Bad door stays closed 🚫 | `s < -eps` → misaligned, passes `0` | Legacy `eps=0` = `max(s, 0)` |
| Not sure door 🤔 | `|s| <= eps` → **borderline**, passes `0`, named, never guessed | `test_gate_threshold_adjacent_is_borderline_not_leak` |
| Broken doorbell 🔕 | Invalid input (NaN, ∞, wrong type) → named rejection, passes `0` | `test_gate_fuzz_deterministic_named_buckets` |
| Watcher who never touches 👀 | Read-only observer, return ignored, errors isolated | Diff exactly `0.0`, even if observer throws/floods (`test_adversarial.py`) |
| Notebook of mistakes ✗📒 | Append-only hash-chained negative log, no delete API | Tamper/reorder/delete detected (`verify_log.py`) |

**Reproduce in one command (offline, under a minute):**

```
git clone https://github.com/sparkainlp-x/infinity-membrane
cd infinity-membrane && python3 reproduce.py
```

That checks environment, verifies the negative-log hash chain
and `MANIFEST.sha256`, then runs the full test suite.
`python3 verify_log.py --gate-demo` walks the log alone.

### What this system refuses to do

- No claim about nature, universes, wormholes, spacetime,
  gravity, quantum mechanics, brains, consciousness, healing,
  entrainment, or stimulation. Metaphors are labels only.
- The gate is a **deterministic rule**, not statistical
  alignment, moral judgement, or AI safety certification.
  Borderline is named and passed as `0`, never guessed.
- Passing synthetic tests validates **nothing** physical,
  medical, cultural, or commercial. Zero external observations.
- Zenodo DOI 10.5281/zenodo.25590317 is the v2.7.0 deposit;
  this v4.3.0 code has no new Zenodo deposit yet. The Zenodo
  Matrix record (25546972) is a separate proposal, not this code.
- Negative results are never deleted or rewritten; a
  correction is a new entry that supersedes, old FAIL stays.

## How to read this README — metaphor vs falsifiable

Every evocative name in this repo is a **metaphor label** for a
plain mechanism in code. The science content is only the
**falsifiable** column: a preregistered bar, fresh seeds, and a
result that could have come out the other way — several did, and
those FAILs stay in the record below. If a sentence cannot be
restated without the metaphor, it is not a claim of this repo.

| Metaphor label | What the code actually does | Falsifiable statement (how it could fail) |
|---|---|---|
| Bubble universe | A group of 16×16 arrays ("membranes") updated by one equation | Gated coupling raises crystallized fraction vs no coupling by a frozen bar (v0.1 H1, v0.3 H4) — could have been ≤ 0 |
| Wormhole portal | A coupling mask: 10–30% of sites copy a partner bubble's value; "gated" keeps only aligned help (`max(partner,0)`) | Gated beats open portals (v0.1 H2, v0.2 H3); open portals at 0.30 collapse — drag is measurable, not assumed |
| Time ellipse / future | Weights on past (exponential memory), present (x), target pattern h, summing to 0.9 | Allocating weight to past+future beats present-only (v0.1 H3); **rotation itself failed** (v0.1 H4, v0.3 H8 scrambled null) |
| Self-knowing factor D | Fraction of a bubble's carrier sites crystallized on target; gains scale by (1+α·D) | α > 0 helps when carriers are scarce, f=0.05 (v0.1 H6) — could have been neutral or harmful |
| Infinity / self-recreation | A bubble ≥ 0.60 crystallized spawns a mutated duplicate, recursively, to a stated cap (12/24/48/96) | One bubble reaches cap with mean generation ≥ bar (v0.1 H9, v0.5 H10); generation depth is cap-limited (v0.5 H8 FAIL kept) |
| Crystallization | Fraction of sites within a hit threshold of the target pattern | Every hypothesis above is scored on this number against frozen bars, primary + robustness seed sets |
| CERN collision (v0.6–v0.7) | Two crystallized array groups overlap; damage = crystallized-fraction drop in the overlap footprint | Gated impulse = zero damage, open = energy-scaled damage, repaired in 15 steps (v0.6.2 8/9, H3 FAIL kept); no fatigue / no alignment requirement (v0.7 H6/H7 FAILs kept) |
| Brain-water-electrode (v0.8) | Synthetic source pattern → simulated conductive layer → simulated electrode array → reconstruction correlation | Saline beats dry/tap, 16 electrodes beat 4 (7/10, FAILs kept); seawater shunt **not** shown |
| Crystal symmetry (v0.9) | Symmetry projection (C2/C3/C4/C6) applied to the simulated electrode ring | Projection helps a symmetric source and destroys an asymmetric one (8/10); C3 ring loses to random (H5 FAIL kept) |
| Voltage chain (v1.0) | Passive-sensing arithmetic: µV scaling, impedance divider, Johnson/amplifier noise, CMRR, clipping, ADC quantization | 50 µV beats 10 µV, gain×offset clips, CMRR mismatch collapses correlation (7/10, FAILs kept); nothing is applied to a person |
| Binaural beat (v1.1) | Left/right synthetic carriers fc∓δ/2, envelope beat, Kuramoto phase-locking statistic (PLV) | Beat recovered exactly 4–40 Hz, mono null, PLV peaks near δ=10 Hz (9/10, H8 FAIL kept); no entrainment claim |
| Holographic symbols | One registry of glyphs duplicated as linked cards across modules, with a duplication validator | Validator separates intentional sharing from accidental duplication (tests in `test_holographic_symbols.py`) |
| Universal avatar (Layer 2) | Config schema + validator + HTML prototype: idea/context → avatar configuration, empathy/cultural-authority gates | Validator accepts/rejects configs against stated rules (ellipse weights sum 0.9, escalation threshold 0.60); story packs pending = draft only, no performance claim |

## Synthetic vs physical — separation table

Everything measured in this repo is **synthetic**: numbers
produced by the code above on stated seeds. Nothing here is a
physical measurement. The right-hand column names what a
physical claim would require — none of it has been done, and no
result below should be read as evidence for it.

| Domain | Synthetic (in this repo, measured) | Physical (NOT measured; would require) | Status |
|---|---|---|---|
| Membranes / bubbles | Array dynamics, crystallized fraction, spawn generations | Any real membrane, universe, or spacetime behaviour | Toy only; no physical analogue claimed |
| Portals | Coupling-mask gain/drag between array groups | Wormholes, nonlocal coupling, faster-than-light anything | Metaphor only |
| Time ellipse | Weight allocation across memory/state/target | Time travel, precognition, physical time structure | Metaphor only; rotation FAIL kept |
| Collision | Overlap-footprint damage and repair steps | Particle collisions, cross-sections, detector data (real centrality is inferred via Glauber modelling — no toy analogue) | Geometry vocabulary only |
| Brain-water-electrode | Reconstruction correlation through a simulated conductive layer | EEG on a person, electrode hardware, saline/seawater bench tests | Passive simulation only; no stimulation, no medical claim |
| Crystal symmetry | Projection gain/loss on simulated ring geometry | Quartz/crystal devices, healing or energy effects | Geometry only; claim validator rejects healing/energy configs |
| Voltage chain | Noise/clipping/quantization arithmetic at µV scale | Bench measurement with real amplifiers, electrodes, ADCs | Arithmetic only; no voltage/current applied to a human |
| Binaural | Beat recovery and PLV of synthetic oscillators | Human listening studies, EEG entrainment measurement | Signal toy only; demo volume capped, no flash |
| Avatar / culture | Config validation, gate rules, prototype UI | Community deployment, cultural-authority review, user outcomes | Draft; story packs pending, human-gated |
| Observer | Shadow-read difference exactly 0.0; writes raise | Any claim about consciousness or observation in nature | Software invariant only |

## Formal contract — gate, observer, negative log

🫧 + 🚪 + 💙, specified in `FORMAL_SPEC.md`, implemented in
`formal_spec.py`, tested in `test_formal_spec.py`:

- **Aligned, exactly:** per site `s = mean over other active
  bubbles of (x_j * h_j)`. `s > eps` aligned (passes `s`),
  `s < -eps` misaligned (passes `0`), `|s| <= eps`
  **borderline** (passes `0`, named, never guessed). Legacy
  gate is `eps=0`, i.e. `max(s, 0)`. Invalid input (NaN, ∞,
  wrong type, negative eps) is rejected by name, passes `0`.
- **Observer, no feedback:** read-only copy, return ignored,
  no RNG, dynamics never branch on observer state; diff
  exactly `0.0`. `ObserverChannel.emit()` never blocks — a
  full queue drops telemetry (counted), sink errors are
  isolated — so logging/timing/backpressure cannot feed back.
- **Negative log, append-only:** structured JSONL entries
  (metric, bar, observed, seeds, commit, failure mode),
  SHA-256 hash-chained, schema in `negative_log.schema.json`.
  No update/delete API; a correction is a new entry pointing
  `supersedes` at the old FAIL, which stays readable.

## The concept, mechanism by mechanism

1. **Duplication** — each bubble holds M=4 membranes (16×16),
   transformed duplicates (flip variants) of mirror-symmetric
   target patterns: bands, stripes, disc, rings.
2. **Bubble universes** — 4 initial bubbles, each a group of
   membranes evolving under the SETIE-form update:
   `x(t+1)=tanh(beta·mean(x)+G·f·u−4·c_res·h+portal+ellipse+calib+inertia)+eta`,
   carriers (f=0.11) emit only their own state into the broadcast.
3. **Wormhole portals** — 10% of sites couple bubbles at the same
   membrane/site; gated portals pass only aligned help
   (`max(partner,0)`), open portals pass drag too.
4. **Time ellipse** — past (exponential memory), present (x) and
   future (target h) weights sit 120° apart on a rotating ellipse
   (period 20, ecc 0.8, total weight 0.9).
5. **Symmetry calibration** — field pulls x toward its
   mirror-symmetric component; targets are mirror-symmetric by
   construction, so calibration and target agree.
6. **Self-knowing determinative factor** — D = fraction of a
   bubble's carriers crystallized on target; broadcast and portal
   gain scale by (1+α·D), α=1. Knowing determines strength.
7. **Self-recreation** — a bubble crystallized ≥0.60 spawns a
   child bubble: transformed duplicate + mutation noise,
   generation+1, recursively, until the cap of 12. One bubble
   alone recreates the whole infinity (mean generation 3.0).

## Measured results — v0.1.0 prereg, 8/10 PASS, FAILs kept

Frozen bars in `prereg_v0.1.0.md`, fresh seeds n=96+96, pilot
seeds excluded. Full table in `results_v0.1.0.md`.

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1 gated portals − none | +0.0387 | +0.0375 | PASS |
| H2 gated − open portals | +0.0496 | +0.0487 | PASS |
| H3 ellipse − present-only | +0.0667 | +0.0660 | PASS |
| H4 rotating − fixed ellipse | −0.0030 | −0.0037 | **FAIL** |
| H5 symmetry error reduction | −41.2% | −41.1% | PASS |
| H6 self-knowing α (f=0.05) | +0.0138 | +0.0136 | PASS |
| H7 recreation cap rate / mean gen | 100% / 1.77 | 100% / 1.77 | PASS |
| H8 membranes 8 − 2 | −0.0207 | −0.0217 | **FAIL** |
| H9 one bubble mean generation | 3.0 | 3.0 | PASS |
| H10 observer diff | 0.0 exact | — | PASS |

Canonical crystallized ≈ 0.780. The two FAILs are the honest
findings: **rotation itself adds nothing** (the ellipse win is
allocating weight to past+future, fixed thirds do as well), and
**more duplicate membranes per bubble do not help** (M=2 beats
M=8; repeated patterns dilute). Infinity grows by spawning new
bubbles, not by stuffing more copies into one.

Exploratory pilot sweeps (not scored): portal density 0.30 →
0.846; calib 3.0 → symmetry error 0.048, cryst 0.798; cap 24 →
mean generation 2.59; scarce carriers f=0.05 is where the
self-knowing factor earns most. Those pilot lessons were then
tested, not assumed, in v0.2.0:

## Measured results — v0.2.0 prereg, 8/8 PASS

Frozen bars in `prereg_v0.2.0.md`, written before any v0.2.0 arm
ran; fresh paired seeds n=96+96 (2410000s/2420000s), disjoint
from v0.1.0 and pilot seeds. Full table in `results_v0.2.0.md`.
v0.2.0 candidate canonical: membranes=2, fixed ellipse, portals
0.30 gated, calib 3.0, cap 24. Canonical crystallized
**0.899/0.898** (primary/robustness) vs v0.1.0 canonical
0.781/0.780 on the same fresh seeds.

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1 v0.2 − v0.1 cryst (bar +0.030) | +0.1183 | +0.1174 | PASS |
| H2 portals 0.30 − 0.10 gated (bar +0.020) | +0.0702 | +0.0701 | PASS |
| H3 gated − open at 0.30 (bar +0.020) | +0.5210 | +0.5238 | PASS |
| H4 fixed − rotating (bar −0.005) | +0.0056 | +0.0055 | PASS |
| H5 membranes 2 − 4 (bar +0.005) | +0.0240 | +0.0218 | PASS |
| H6 calib 3.0 sym reduction vs 0.6 (bar 35%) | −51.2%, cryst +0.0289 | −51.7%, cryst +0.0286 | PASS |
| H7 cap24 − cap12 mean generation (bar +0.50) | +0.708 | +0.750 | PASS |
| H8 observer diff | 0.0 exact | — | PASS |

Every pilot lesson confirmed on fresh seeds, and gating matters
far more at high density: open portals at 0.30 collapse to
cryst 0.378 and spawn nothing (drag triples), while gated reach
0.899 and fill all 24 bubbles. Fixed ellipse again beats rotating
(+0.0056), confirming the v0.1.0 H4 FAIL lesson. The v0.1.0 FAILs
(H4 rotation, H8 duplication) stay in the record above.

## Measured results — v0.3.0 audit adjudication, 7/9, FAILs kept

Jean uploaded an external audit HTML proposing gates G1–G8. It was
adjudicated line by line in `prereg_v0.3.0.md` (frozen before any
v0.3.0 arm ran; fresh paired seeds 3410000s/3420000s, n=96+96).
The HTML engine is a different binary model (8×8 L/R lattices, no
SETIE equation/carriers/target, D with alpha baked into the metric)
and its scrambled null is confounded (scrambled also raised noise
and cut calibration), so its controls were ported *matched* into
this Python model and its ungrounded thresholds (portal 0.25,
calib 0.15, null 0.20) are reported in `results_v0.3.0.md`, not
scored. Canonical dynamics unchanged (bit-identical to v0.2.0 on a
stored seed).

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1 canon cryst >= 0.85 | 0.897 | 0.897 | PASS |
| H2 D_final >= 0.80 (saturated, pinned carriers) | 0.999 | 0.999 | PASS |
| H3 inheritance delta > 0 | −0.159 | −0.160 | **FAIL** |
| H4 canon − portal_none >= +0.030 | +0.117 | +0.116 | PASS |
| H5 canon − calib0.5, sym reduction | +0.030, −54% | +0.030, −54% | PASS |
| H6 cull best half, recovery 15 steps >= 0.80 | 0.896 | 0.895 | PASS |
| H7 \|cap24 − cap48\| <= 0.06 | 0.001 | 0.002 | PASS |
| H8 rotating − scrambled matched null >= +0.003 | −0.005 | −0.006 | **FAIL** |
| H9 observer diff | 0.0 exact | — | PASS |

The two FAILs are the findings. **Inheritance is lossy at birth:**
a mutated duplicate is born −0.16 crystallized below its parent
(mutation noise 0.15 pushes sites across the 0.20 hit threshold);
recovery to ~0.90 happens by re-crystallization, not by improving
inheritance. **Ellipse identity does not matter:** randomly
permuting past/present/future weights each step (0.897) matches
fixed thirds (0.897) and beats coherent rotation (0.892) — the
ellipse win is allocating weight across past+present+future, not
which anchor gets which weight, confirming the v0.1.0 rotation
FAIL from the null side. Portals are causal at canonical density
(gated 0.897 vs none 0.780), culling the best half costs only
−0.001 vs no-cull after 15 steps (bubbles regrow to cap), and
cap 48 changes cryst by ~0.001 while generation rises to ~3.5.

## Measured results — v0.4.0 Checks 8/9 adjudication, 4/6, FAILs kept

Jean pasted a Checks 8/9 proposal (PT/time-ellipse invariance,
cross-bubble mutual information, visibility, a "wave correlator"
S > 2 pass criterion, three-arm uncoupled/open/gated matrix).
Adjudicated in `prereg_v0.4.0.md`, frozen before any v0.4.0 arm
ran; fresh paired seeds 4410000s/4420000s, n=96+96, three arms
same seeds. Protocol: canonical dynamics, rotating ellipse,
recreate off (fixed 4 bubbles), portals 0.30. Two paste bars were
rejected with reasons and reported, not scored: **S > 2 is
backwards** — its correlators are cosines of a phase difference,
not dichotomic CHSH outcomes, and reach 2.83 for aligned
classical phases here while proper CHSH stays ≤ 2 exactly; and
**PT ≤ 1e-3 is below the σ=0.03 noise floor** (≈0.042). The model
state is real; there is no complex ψ or holonomy. v0.3.0 FAILs
(H3 inheritance, H8 scrambled null) remain, not re-scored.

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1 gated cryst >= 0.85 | 0.891 | 0.892 | PASS |
| H2 PT residual gated <= 0.10 and < open (0.691/0.686) | 0.342 | 0.342 | **FAIL** |
| H3 MI gated − uncoupled >= +0.010 nats, > 3 paired SE | −0.016 | −0.015 | **FAIL** |
| H4 visibility gated >= 0.707 and > open + 0.10 | 1.000 | 1.000 | PASS |
| H5 proper CHSH S <= 2, all arms | gated 2.000, open 1.167, uncoupled 2.000 | gated 2.000, open 0.972, uncoupled 2.000 | PASS |
| H6 gated − uncoupled cryst >= +0.030 | +0.127 | +0.128 | PASS |

The FAILs are the findings. **No PT invariance:** mirror symmetry
error is small (0.041) but the state moves a lot in half an
ellipse period (PT residual 0.342 gated, still lowest vs
uncoupled 0.484 / open 0.691) — temporal dynamics, not mirror
asymmetry, break the invariance. **Residual MI does not show
gated coupling:** gated 0.128/0.130 nats is *below* uncoupled
0.144/0.145 (paired −0.016/−0.015, SE 0.002), and open drag —
a common field — has the highest MI (0.338/0.351). Crystallization
suppresses residual variance and the shared-noise/common-target
correlation dominates the uncoupled null; portal causality shows
in crystallization (+0.127 vs uncoupled, open collapses to
0.469), not in residual MI. Visibility is ~1.0 even uncoupled
(shared target aligns phase), so V alone proves no coupling.
Paste-original values: S_wave gated 2.826, uncoupled 2.805 —
above 2 with no entanglement anywhere; proper CHSH S = 2.000
saturates the classical ceiling and never exceeds it.

## Measured results — v0.5.0 legitimate repair + scaling, 9/10, FAIL kept

Jean asked how the v0.4.0 PT/MI FAILs can legitimately succeed,
then clarified the direction: maximize bubble universes creating
bubbles, fluid indefinitely in calculation, two layers (pure
scientific frame + avatar software on top), support quickly.
Frozen in `prereg_v0.5.0.md` before any scored arm ran; pilot
seeds 990000s disclosed and excluded; **bars unchanged from
v0.4.0**. Diagnosis: half-period PT tests a symmetry the ellipse
drive does not have (weights at t+T/2 are not a permutation of
w(t)); final residual MI is common-cause dominated. Repairs:
full-cycle stationary return + transient conditional MI, plus
mechanisms — ellipse locked after one cycle, symmetry
projection, inertia cooling after the lock. Fresh seeds
5410000s/5420000s n=96+96, three arms + ablation; scaling
5430000s/5440000s. Full table `results_v0.5.0.md`.

| Hypothesis | Primary | Robustness | Verdict |
|---|---|---|---|
| H1 gated cryst >= 0.85 | 0.868 | 0.868 | PASS |
| H2 full-cycle residual <= 0.10, < open | 0.062 | 0.060 | PASS |
| H3 transient conditional MI >= +0.010 | +0.021 | +0.025 | PASS |
| H4 visibility | 1.000 | 1.000 | PASS |
| H5 CHSH ceiling S <= 2 | 2.000 | 2.000 | PASS |
| H6 gated − uncoupled cryst >= +0.030 | +0.126 | +0.123 | PASS |
| H7 mechanism gain vs ablation >= 0.05 | +0.104 | +0.105 | PASS |
| H8 long horizon 400 steps | cryst 0.871, gen 2.69 | 0.868, 2.69 | **FAIL** |
| H9 cap scaling 12→96 | cryst 0.869→0.871, gen 2.69→4.56, 0.88× time/bubble-step | — | PASS |
| H10 one bubble → 48 | gen 5.0, cryst 0.870 | gen 5.0, 0.870 | PASS |

H8 FAIL is precise: 400-step stability passes (cryst 0.871,
last-50 0.871, cap reached) but mean generation at cap 24 is
2.69, below the frozen bar 3 — generation depth is cap-limited,
as H9/H10 show (cap 96 gen 4.56; one bubble to cap 48 gen 5.0).
Compute is fluid and near-linear: 80µs/bubble-step at cap 12,
70µs at cap 96, ~8.8ms/spawn at cap 96. Projection costs cryst
(ablation 0.913 vs mechanism 0.868) and buys exact symmetry +
stationary return (ablation residual 0.166 vs 0.062).
Transfer entropy unscored +0.006/+0.006 nats. v0.4.0/v0.3.0
FAILs remain in the record above.

## Two layers — science frame + avatar software

Layer 1 (this repo core): pure, extensible, ultra-performant
holographic membrane frame; add any software idea as a
preregistered plugin (`ARCHITECTURE.md`). Layer 2:
`avatar-frame.html` Universal Avatar Frame prototype — input
idea/context/culture/commerce/language → config → empathetic
performing avatar, empathy gates, cultural authority,
human-gated autonomy (`UNIVERSAL_AVATAR_FRAME.md`). Avatar
config example + schema + validator: `examples/` +
`avatar_config.py` (ellipse weights sum to canonical total
0.9, not 1.0; escalation threshold 0.60; pending story packs
= draft only, no public performance).
Support/investor one-pager: `SUPPORT.md` (no invented traction/
funding; terms in writing, no up-front fee). Methods and
limits: [`METHODS_LIMITS.md`](METHODS_LIMITS.md) — inputs,
units, preregistered thresholds, and what this cannot prove.
Matrix / AI Community Centre proposal:
https://zenodo.org/records/25546972 (v1.3, proposal/design,
not results).

## Play

Open `infinity-game.html` — bubbles orbit on the time ellipse,
wormhole lines connect them, children spawn live. Defaults are
the v0.2.0 canonical (2 membranes, fixed ellipse, 30% gated
portals, calib 3.0, cap 24). Sliders for portal mode/density /
ellipse / calibration / α / recreation: break each mechanism —
try open portals at 30% — and watch crystallization fall,
exactly as measured.

## Run

```
python3 run_v010.py       # v0.1.0 frozen prereg, writes results
python3 run_v020.py       # v0.2.0 frozen prereg, writes results
python3 run_v030.py       # v0.3.0 audit adjudication, writes results
python3 run_v040.py       # v0.4.0 Checks 8/9 adjudication, writes results
python3 run_v050.py       # v0.5.0 repair + scaling, writes results
python3 run_v062.py       # v0.6.2 collision immediate endpoint
python3 run_v070.py       # v0.7.0 collision deep sweep
python3 run_v080.py       # v0.8.0 brain-water-electrode (toy, passive)
python3 run_v090.py       # v0.9.0 crystal symmetry (toy, geometry)
python3 run_v100.py       # v1.0.0 voltage chain (toy, passive)
python3 run_v110.py       # v1.1.0 binaural frequency (toy signal)
python3 run_v130.py       # v1.3.0 inheritance repair (CIs+Holm)
python3 run_v140.py       # v1.4.0 sequential flash auto-crystallization
python3 run_v150.py       # v1.5.0 sync/symmetry/calibration
python3 run_v160.py       # v1.6.0 suppression + relink
python3 run_v170.py       # v1.7.0 wormhole observer + schedule
python3 run_v180.py       # v1.8.0 interval binaural 3:2
python3 run_v190.py       # v1.9.0 energy collision infinity loop
python3 run_v200.py       # v2.0.0 pulled crystal collision
python3 run_v210.py       # v2.1.0 symmetry imprint 3-way
python3 run_v220.py       # v2.2.0 flash + wormhole synergy
python3 run_v230.py       # v2.3.0 serpentine hollow corrector
python3 run_v240.py       # v2.4.0 hexagon cascade superposition drive
python3 run_v250.py       # v2.5.0 23 serpentine springs propulsion
python3 run_v260.py       # v2.6.0 gate law analytic
python3 run_v270.py       # v2.7.0 deadband sqrt gate
python3 run_v280.py       # v2.8.0 plasticity/silence schedule (toy)
python3 run_v290.py       # v2.9.0 silence sweep
python3 run_v300.py       # v3.0.0 confidence imprint
python3 run_v310.py       # v3.1.0 need-gated synergy
python3 run_v320.py       # v3.2.0 alignment cascade/blend
python3 run_v330.py       # v3.3.0 masked impulse/amp-silence
python3 run_v340.py       # v3.4.0 3x3 membrane arena
python3 run_v350.py       # v3.5.0 symmetry traceable corrector, time ellipses
python3 run_v360.py       # v3.6.0 wormhole + serpentine elasticity
python3 run_v370.py       # v3.7.0 crystallization serpentine cascade flash
python3 run_v380.py       # v3.8.0 observer with noise input
python3 run_v390.py       # v3.9.0 double symmetry correction
python3 run_v400.py       # v4.0.0 calibrator + double symmetry 3-way
python3 run_v410.py       # v4.1.0 Klein frequency + deposit budget
python3 run_v420.py --out-dir /tmp/v420-out  # v4.2.0 falsification bench
python3 run_v430.py --out-dir /tmp/v430-out  # v4.3.0 secret rotating calibration
python3 replay.py run_v410.py --out-dir /tmp/replay-v410  # non-destructive legacy replay
python3 reproduce.py       # one command: log+manifest+tests
python3 -m pytest -q      # 281 tests
```

## Measured results — v0.6.x membrane collision (CERN metaphor only)

Two crystallized bubble membranes collide: impact parameter,
energy proxy, gated/open/none portal impulse, scattering damage
footprint, recovery, symmetry, observer. Classical toy ONLY, no
particle claim. v0.6.0 6/9 and v0.6.1 4/9 FAILs kept (weak
pre-phase, saturated final endpoint — both disclosed in
`results_v0.6.2.md`). v0.6.2 immediate endpoint: **8/9, H3 FAIL
kept** — gated collision zero damage (cryst_post 1.000), open
−0.150 in overlap footprint only, energy-scaled, fully repaired
in 15 steps; off-axis does not protect (−0.012). Game:
`collision-game.html`.

## Measured results — v0.7.0 collision deep sweep (CERN metaphor only)

Energy/impact/dose/recovery sweep plus observer calibrator,
fresh seeds 7710000s/7720000s n=96+96. **9/12 PASS both sets,
H6/H7/H12 FAILs kept**: damage threshold between energy 0.5–1,
saturating ≈0.188; near-miss impact (b12) protects, off-axis
b4 is worse (confirming the v0.6.2 FAIL); gated dose robust at
zero damage; recovery half-life 1–2 steps. FAILs: no fatigue
over 5 repeats (full repair between), independent partner
still zero damage under gating (alignment not required), and
the scattering proxy saturates at 0.500 for gated and open
alike — proxy invalid, to be replaced. Observer shadow diff
0.0 exact. Full table `results_v0.7.0.md`. Analogy limit:
real centrality/impact parameter is inferred via Glauber
modelling, not directly measured; overlap geometry,
Npart/Ncoll and cross-section/luminosity have no toy analogue.

## Measured results — v0.8.0 brain-water-electrode membrane (toy, passive only)

Synthetic source pattern -> water layer (dry/tap/saline/seawater,
gated vs open membrane) -> electrode array -> reconstruction.
Classical toy ONLY, no brain/EEG/medical claim, no stimulation.
**7/10 both seed sets, FAILs kept**: saline corr .727/.704 beats
dry .513/.511 and tap .454/.442; 16 electrodes beat 4; thick
water and drying hurt; observer 0.0; safety validator rejects
stimulation configs. FAILs: seawater shunt not shown, gated
approx open at broad spatial scale, differential-SNR metric flaw
disclosed. Concept: `BRAIN_WATER_ELECTRODE.md`, game:
`brain-water-game.html`, results: `results_v0.8.0.md`.

## Measured results — v0.9.0 crystal symmetry (toy, geometry only)
Crystal shell (C2/C3 trigonal quartz-like/C4/C6) around the
brain-water electrode ring: symmetry projection, hex vs square
layout, anisotropic shell, chirality, gated, observer.
**8/10 both seed sets, FAILs kept**: projection helps symmetric
source, destroys asymmetric; hex >= square; C3 ring loses to
random (H5 FAIL); alignment null (H6 FAIL); chirality null;
observer 0.0; claim validator rejects healing/energy configs.
No healing/energy/brain claim. `results_v0.9.0.md`,
`crystal-symmetry-game.html`.

## Measured results — v1.0.0 voltage chain (toy, passive only)
Passive sensing voltage added to the crystal brain-water
electrode: source uV scaling, impedance divider, Johnson +
amplifier noise floor, CMRR mismatch conversion, gain/DC-offset
clipping, ADC bits/quantization, C6 projection in microvolts.
No voltage/current applied to a human, no stimulation, no
brain/medical claim. **7/10 both seed sets, FAILs kept**:
50 uV beats 10 uV, 1 mV = 100 uV ceiling, 16-bit = 24-bit
plateau, gain 1000 x 100 mV offset clips 100%, CMRR 60 dB at
Vcm 1 V collapses corr to .02, projection helps symmetric /
destroys asymmetric. FAILs: divider, electrode-impedance, and
12-bit bars do not bite at 50 uV / gain 100 — chain too robust
there. `results_v1.0.0.md`, `voltage-game.html`.

## Measured results — v1.1.0 binaural frequency (toy audio/signal)
Left/right carriers fc-/+delta/2, envelope beat, Kuramoto
membrane phase-locking, C6 ring passive microvolt sensing.
No brain entrainment/medical/stimulation claim; demo volume
capped, no flash. **9/10 both seed sets, H8 FAIL kept**: beat
recovered exact 4-40 Hz, mono null, carrier invariant, PLV
.81/.80 at delta=10 vs .16 at 4 Hz and .03 at 40 Hz (Arnold
tongue), symmetry prior destroys asymmetric. FAIL: projection
benefit on symmetric source +.013/+.008, below +.02 bar at
50 uV. `results_v1.1.0.md`, `binaural-game.html`.

## Holographic symbols index — duplicate symbols, linked

One canonical registry (`holographic_symbols.py`); each symbol is
duplicated as a linked card in every module where it carries meaning
(collision, brain-water, crystal, voltage, binaural, avatar, core).
Same glyph, same meaning. Validator separates intentional sharing
from accidental duplication (duplicate glyph/id/alias, repeated or
broken links). Index: `HOLOGRAPHIC_SYMBOLS.md`, visual page
`holographic-symbols.html`, tests `test_holographic_symbols.py`.

## Zenodo abstract — draft, on hold

`ZENODO_ABSTRACT_DRAFT.md` holds a draft title/abstract/keywords
for a possible future Zenodo deposit of this repo. **Hold: not
uploaded, no DOI minted or claimed for this repo.** The Matrix /
AI Community Centre proposal linked above
(https://zenodo.org/records/25546972) is a separate record and
is not a deposit of this code or these results.

## Measured results — v1.2.0 confounding controls (toy, passive only)

Synthetic time-series confound model for the brain-water /
voltage / crystal / binaural chain: mains hum 50/60 converted
by impedance mismatch and CMRR, polarization offset+settling,
leakage (bias current x impedance; insulation resistance),
drift, reference noise/drift and mixed-metal galvanic offset,
ground loop, sampling aliasing of mains and binaural carrier,
electrode material sets. Controls: correct vs wrong notch,
AC coupling + settling discard, average re-reference,
balancing, shielding, anti-alias before sampling, matched
reference, sham. **17/17 both fresh seed sets**: wrong notch
leaves 100% hum, post-alias notch is a no-op, stainless DC
clip .60 vs Ag/AgCl 0, mixed reference clips 100%, sham floor
controlled 1.2 uV vs uncontrolled 19 uV, HP cost on true
0.2 Hz signal 87% loss. Residual: stainless settling-tail
broadband 353-368 uV despite narrowband rescue. Parameters
are illustrative synthetic orders, not measurements; no
brain/EEG/medical/stimulation claim. Catalogue:
`CONTROLS.md`, results: `results_v1.2.0.md`.

## Measured results — v1.3.0 inheritance repair, 6/11, FAILs kept

Frozen prereg `prereg_v1.3.0.md` before implementation, no pilot,
fresh paired seeds 13110000+i / 13120000+i n=96+96, paired
bootstrap CIs + sign-flip p-values + Holm across H1-H10
(`paired_stats.py`). The v0.3.0 birth deficit (-0.159) is cut to
-0.077 by consensus + symmetry + fixed tanh sharpening (H1 PASS,
CI [+0.081, +0.083]) but not to the near-lossless bar -0.05
(H2 FAIL). Raw consensus improves child MSE (+0.023 → -0.118)
yet worsens thresholded inheritance (-0.237, H3 FAIL):
averaging shrinks amplitude across the crystallized threshold;
saturation restoration is the active ingredient (H5 PASS).
Symmetry alone ~0.000 (H4 FAIL); mutation 0.05 nearly lossless
(-0.007, H6 PASS); diversity cost -0.0048, real but below the
-0.01 bar (H8 FAIL); pin inheritance ~0.000 (H10 FAIL); observer
diff 0.0. Consensus uses target signs the dynamics already use —
repair inside a target-known toy, not target-free heredity.
Ranked next experiments: `NEXT_EXPERIMENTS_RANKED.md`; external
withheld-seed protocol (design only):
`WITHHELD_SEED_REPLICATION.md`. Full table `results_v1.3.0.md`.

## Measured results — v1.4.0 sequential flash auto-crystallization, 9/11, FAILs kept

Frozen prereg `prereg_v1.4.0.md` before implementation, no pilot,
fresh paired seeds 15110000+i / 15120000+i n=96+96, CIs + Holm
H1-H10. Jean's outside-box fix for the v1.3.0 6/11 (which stays
6/11, FAILs unchanged): spawn becomes sequential gated repair
"flashes" (internal software cycles, never visual flashing),
partial projection lambda=0.35 toward a gated consensus+symmetry+
sharpened reference, auto-stopping when child crystallized reaches
parent-0.02, max 6 flashes, charged for flashes/novelty/diversity.
Release delta +0.044/+0.045 (raw pre-flash -0.079/-0.077) passes
the unmoved near-lossless bar -0.05 (H1 PASS), success 0.982 in
~1.06 flashes, novelty retention 73% (H4 PASS), diversity loss
-0.0056 inside guardrail (H7 PASS), auto-stop buys +0.067 novelty
over fixed-6 (H10 PASS). Attribution FAILs kept: gated vs open
+0.0004 (H8 FAIL, gate decorative at spawn) and sham
self-sharpening beats gated flash by +0.006 (H9 FAIL) — sequential
saturation restoration is the active ingredient, not gated help.
Unscored no-sharpen flash is gentlest (delta -0.028, novelty 94%).
Target-known toy; zero external observations. Full table
`results_v1.4.0.md`.

## Measured results — v1.5.0 crystallization synchronization, spooky symmetry correction, observer + calibration, 8/13, FAILs kept

Frozen prereg `prereg_v1.5.0.md` before implementation, no pilot,
fresh paired seeds 16110000+i / 16120000+i n=96+96, CIs + Holm
H1-H10, exact H11-H13. Jean's direction after v1.4.0 (9/11,
unchanged): gentle no-sharpen flash becomes primary spawn, plus
dynamics-level crystallization-synchronization coupling
(kappa=0.10, gated consensus) and partial symmetry correction
(s=0.5), under observer + calibrator discipline. Primary holds
gentle frontier: delta -0.018 (bar -0.05 PASS), novelty 0.138
(92% retention), success 0.82, +0.027 novelty over sharpened
flash (H9 PASS); symmetry error halved 0.039 -> 0.017 (H6 PASS).
Synchronization FAILs as frozen: dispersion worse +0.0017
(H4 — symcorr worsens dispersion, sync-only improves it), lag
-0.13 vs -0.5 bar (H5), phase spread -0.0047 vs -0.005 bar
(H7, visibility saturated 0.9998), sync gate decorative
-0.0001 (H8), diversity -0.035 breaches -0.02 guardrail
(H10, homogenization). "Spooky" metaphor only: proper CHSH
S = 2.000 every arm/split, classical ceiling saturated, wave
correlator 2.826 unscored, never entanglement evidence.
Observer diff 0.0 exact; calibrator (`calibrator.py`) accepts
frozen bars, rejects moved bar / acceptance claim / nonzero
observer diff by name. Target-known toy; zero external
observations. Full table `results_v1.5.0.md`.

## Measured results — v1.6.0 inefficient-bubble suppression + relink best, 8/12, FAILs kept

Frozen prereg `prereg_v1.6.0.md` before implementation, no pilot,
fresh paired seeds 17110000+i / 17120000+i n=96+96, CIs + Holm
H1-H10, exact H11-H12. Jean's direction: bubbles not efficient +
suppression to relink best. Bottom quartile by crystallized
suppressed at t=12/24/36 (15.3/15.6 per run, slots refill by
self-recreation), portal partners weighted eff^8 toward best
bubbles, sham-rotated weights for attribution, mass/diversity/
novelty guardrails frozen against selection gaming. Headline
FAILs: survivor mean falls -0.0024/-0.0027 vs gentle (H1 —
refill children immature at final), floor falls -0.014 (H3),
diversity -0.046 breaches guardrail worse than v1.5.0 sync
(H4, homogenization), relink assignment decorative vs sham
(H7). Passes: mass -0.06 (H2), novelty 0.124 (H5), delta -0.011
(H6), efficiency ratio +0.0027 partly denominator (H9),
population recovers to 24 (H10), observer 0.0 (H11), calibrator
(H12). Gate H8 PASS +0.46 disclosed as open-arm initial-condition
collapse (final 0.44, no spawns), not fine filtering. Local
only, not pushed. Full table `results_v1.6.0.md`.

## Measured results — v1.7.0 wormhole-inside observer + calibration + scheduled suppression, 9/13, FAILs kept

Frozen prereg `prereg_v1.7.0.md` + plan
`SUPPRESSION_SCHEDULE_PLAN.md` before implementation, fresh
paired seeds 18110000+i / 18120000+i n=96+96, CIs + Holm
H1-H10, exact H11-H13; one-seed smoke disclosed in results.
Jean's direction: wormhole inside for observer and
calibration, plan for schedule suppression. Schedule:
suppression events t=12/24 only (16-step maturation, v1.6.0's
late t=36 event removed), frac 0.125, age protection
min_age=12. Schedule repairs v1.6.0 damage: mass +0.044/+0.047
(H2 PASS, was -0.06), diversity -0.013 inside unmoved -0.02
guardrail (H4 PASS, was -0.046), novelty 0.133, delta -0.019,
population recovers. Headline bars still miss, FAILs kept:
mean +0.0018/+0.0020 vs +0.002 bar (H1), floor +0.004 vs
+0.01 (H3), efficiency +0.00097 in split A vs +0.001 (H9).
Attribution: earlier last event is the floor mechanism
(primary-late +0.0115/+0.0080, H8 PASS); age protection
decorative at this frac (H7 FAIL, young-protected 0.4/run).
Wormhole-inside observer samples portal sites only,
read-only: bit-identical across all 192 seeds, diff 0.0
under throwing/mutating hooks (H11); interior portal cryst
0.900, coverage 0.268 (H13). Schedule calibration validator
accepts frozen schedule, rejects moved time / removed age
protection / late last event / observer diff / acceptance
claim by name (H12); observer never triggers suppression —
audit only. Local only, not pushed. Full table
`results_v1.7.0.md`.

## Measured results — v1.8.0 interval (phonetic) binaural sync, 8/13, FAILs kept

Frozen prereg `prereg_v1.8.0.md` before implementation, no pilot,
fresh paired seeds 19110000+i / 19120000+i n=96+96, CIs + Holm
H1-H10, exact H11-H13. Jean's direction: make interval phonetic
binaural to fix — rotation number / frequency ratio / music
interval (3:2), fixing v1.5.0's diversity breach and decorative
gate. Mechanism: bubbles in 4 interval classes (unison 1:1 do,
fourth 4:3 fa, fifth 3:2 sol, octave 2:1 do'), sync toward
class consensus only (kappa=0.10), borderline gate eps=0.30
(consensus <= eps passes 0, named), symmetry correction 0.5.
Gate fixed at this site: gated - open crystallized
+0.0035/+0.0036 (H6 PASS, bar +0.002 unmoved), gate pass
fraction 0.878, observer diff 0.0 (H11). Diversity improved vs
global sync +0.0109/+0.0098 (H4 FAIL, split B just under +0.01)
with crystallized higher than global (H10 PASS), but vs legacy
still -0.025/-0.027, breaching unmoved -0.02 guardrail (H3
FAIL). Dispersion worsens (H5 FAIL), phase below bar (H9 FAIL);
unscored interval_only (no symmetry correction) best final +
dispersion — corrections still fight. Sham attribution FAIL by
design flaw: rotated class assignment is the same partition
collection, bit-identical to primary (H7 exact 0.0, disclosed;
interval naming vs mere locality untested). Interval/binaural
exact (H12): fifth 701.955 cents, carriers 100/150 Hz beat
50 Hz, unison beat 0, rotation locking 1.500 coupled vs 1.850
uncoupled — arithmetic only, no hearing/entrainment claim.
Calibrator H13 PASS. 5 FAILs appended to negative log (29
entries, chain verified). Local only, not pushed. Full table
`results_v1.8.0.md`.

## Measured results — v1.9.0 to v2.7.0, FAILs kept

Classical toy only. v1.9.0 energy loop 9/12 (gated damage 0, open
0.6705, sham flaw kept). v2.0.0 pulled crystal 12/12 (gated kept
0.9840, damage 0, sign-sham fixed). v2.1.0 symmetry imprint 3-way
10/12 (accuracy 0.8381, strong correction H1/H3 FAILs kept).
v2.2.0 flash+wormhole 4/12 (no synergy, sham wins, 8 FAILs kept).
v2.3.0 serpentine hollow corrector 12/12 (need-gated kept 0.6557
vs 0.1287 none; quantum = metaphor only). v2.4.0 hexagon cascade
8/12 (superposition averaging adds nothing here; gated cascade
starved when help aligned, FAILs kept). v2.5.0 23 serpentine
springs 11/12 (alignment-estimated gain: aligned kept 0.4856,
foreign help throttled; H8 FAIL kept). v2.6.0 gate law 10/12
(g = 3.5*max(0, 2a-1): aligned kept 0.4895, foreign gain 0.0108
do-no-harm; H4/H9 FAILs kept, derivation
`GATE_LAW_ANALYSIS_v2.6.md`). v2.7.0 deadband sqrt gate 11/12
(blend net 0.1730 vs linear 0.1568, foreign gain 0.0000; H6 FAIL
kept, bar above ceiling). Total v1.9.0-v2.7.0: 87/108, 21 FAILs
kept. Observer diff 0.0 in all. Tests 216/216 at v2.7.0. Full tables
`results_v1.9.0.md` … `results_v2.7.0.md`; audits
`LAUNCH_AUDIT_v2.3.0.md`, `LAUNCH_AUDIT_v2.6.0.md`. Zenodo
v2.7.0 deposit DOI 10.5281/zenodo.25590317; replication hold,
zero external observations.

## Measured results — v2.8.0 to v3.8.0, FAILs kept

Classical toy only; brain/quantum/wormhole words are metaphor
labels, no nature claim. v2.8.0 plasticity/silence schedule 12/12
(full net 0.5940; silence is a gate, not repair). Fail-fix series:
v2.9.0 silence sweep 7/12 (plain silence smoothing hurts, FAILs
kept), v3.0.0 confidence imprint 12/12, v3.1.0 need-gated synergy
11/12 (true synergy still not super-additive, interaction -0.0065),
v3.2.0 alignment cascade/blend 10/12, v3.3.0 masked
impulse/amp-silence 12/12. v3.4.0 3x3 membrane arena 11/12
(antisymmetric exchange, per-site sum invariant, gated sign
accuracy 0.9817). v3.5.0 symmetry traceable corrector with time
ellipses 6/12 (fixed thirds starve future correction, FAILs kept;
hash-chain trace verifies). v3.6.0 wormhole + serpentine
elasticity calibration 11/12 (future confidence dosing fixes
starvation, accuracy 0.9017; sham-purity FAIL kept). v3.7.0
crystallization of serpentine + cascade flash holographic copy
12/12 (sham purity fixed, accuracy 0.9082; holographic copy
slightly hurts on a clean source, caveat kept). v3.8.0 observer
with noise input 12/12 (noise degrades only the estimate,
state diff exactly 0.0 at every sigma; leaky-observer negative
control breaks the invariant detectably). Total v1.9.0-v3.8.0:
203/240, 37 FAILs kept. Observer/state diff 0.0 in all. Tests
259/259. Full tables `results_v2.8.0.md` … `results_v3.8.0.md`;
fail-fix audits `FAIL_FIX_ANALYSIS_v2.9.md`,
`FAIL_FIX_AUDIT_v3.3.md`, `METHODS_AUDIT_CARD_v2.7.md`. No new
Zenodo deposit for v3.8.0 yet; v2.7.0 DOI above. Zero external
observations, replication hold.

## Measured results — v3.9.0 to v4.3.0, FAILs kept

Classical toy only. v3.9.0 double symmetry correction 11/12
(accuracy 0.9387; foreign gate self-confirming FAIL kept).
v4.0.0 frozen calibrator + double symmetry 3-way 9/12
(foreign gate 0.0883 frozen vs 0.2031 live; constant small
leak FAILs kept). v4.1.0 Klein-bottle frequency modes +
deposit budget 10/12 stored (97 distinct frequencies vs 41
torus; foreign false-accept 5/64 and max-mode FAILs kept).
Reproducibility catch 2026-12-24: replaying run_v410.py
scores 11/12 because H5 compares max Klein < max torus with
a strict inequality and both maxima are mathematically 8.0;
eigensolver floating noise (~1e-15) flips that one bit.
Dynamics replay bit-identical; the stored 10/12 FAIL stands
(conservative), and strict spectral comparisons need a
tolerance in any future version. v4.2.0 falsification bench
10/12: baseline ladder (static allow/deny, EMA-cosine,
pooled sign, oracle bound), adaptive calibration-mimicry
sweep, stale calibration, asymmetric targets, frozen-spec
unseen regimes (5/6 vs deny), log/observer mutation bench.
Preregistered kill criteria: K1 TRIGGERED — mimicry copying
50% of calibration signs false-accepts 92.19% of seeds,
net 0.1548 vs deny 0.4646; calibration-only gating is
killed as a defence against an attacker who knows the
calibration zone. K2 TRIGGERED — lift over best non-oracle
baseline averaged aligned/foreign is -0.0011 (< 0.02 bar);
complexity is not justified by lift in this toy, its value
is foreign protection vs allow/EMA/sign only. K3 not
triggered (stale v41 - EMA = -0.0081, inside -0.02). K4
scoped — edit/reorder/delete-middle detected 3/3, but
truncate-tail / append-forged / edit+rehash-all are
undetectable by a bare hash chain without an externally
committed head/length/signature. H4 FAIL kept (sign-overlap
oracle is not an upper bound: foreign net 0.3322 < v41
0.4628). H12 FAIL kept (seed B foreign do-no-harm missed:
0.7228 < 0.7397 - 0.01). Total v1.9.0-v4.2.0: 243/288,
45 FAILs kept. Tests 277/277. Full tables
`results_v3.9.0.md` ... `results_v4.2.0.md`; external
review `EXTERNAL_REVIEW_v4.2.md`. v4.3.0 secret rotating
calibration + challenge-response 11/12: mimicry
false-accept 92.19% (v4.2) -> 0.00% at p=0.50 and
p=1.00 without the key; replay/stale/sham fail closed
to deny net; regional quadrant gate partial-attack net
0.6550 vs global 0.4713; external head commitment
detects 6/6 log mutations (leaked external key scoped
undetected); simplified gate (bands/topology dropped)
mean net aligned+foreign+mimicry50 0.6025 vs v41
0.5053, best single baseline EMA 0.4797, lift +0.1228,
scenario-oracle regret 0.0001. H6 FAIL kept: leaked-key
mimicry trusted 0.6719 < 0.90 bar (wide content
deadband still partially protects). Secret is a shared
key assumption, measured by leaked/stale arms, not an
emergent property. Total v1.9.0-v4.3.0: 254/300, 46
FAILs kept. Tests 281/281. External review
`EXTERNAL_REVIEW_v4.3.md`. Public main: v4.3.0
(v3.9.0-v4.3.0 pushed 2026-12-24; prior head v3.8.0 `effd88b`).
Zenodo DOI 10.5281/zenodo.25590317 remains the v2.7.0
deposit only. Zero external observations.

## Licence

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP). See LICENSE.


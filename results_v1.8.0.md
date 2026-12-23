<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.8.0 — Interval (phonetic) binaural sync, diversity + gate fix (toy, FAILs kept)

Frozen prereg `prereg_v1.8.0.md` (SHA-256
`d6247528ac59db8052c12011bc0634b460346796b1fabc4241cf06ece9a82ec4`),
written before v1.8.0 mechanisms were implemented and before any
scored arm ran. No pilot. Fresh paired seeds A 19110000+i /
B 19120000+i, n=96+96. Per-seed values, bootstrap CIs, sign-flip
p-values and Holm adjustment are in `results_v1.8.0.json`
(SHA-256
`07925959598d13638b28101a8f73a661bc95eb56b0742371efcba99da4b39cec`).
Classical toy ONLY; ratio / interval / rotation number are
arithmetic, the binaural part is signal arithmetic on synthetic
tones, never a hearing, entrainment, brain, or nature claim.
Local only, not pushed. Prior scores unchanged (v1.3.0 6/11,
v1.4.0 9/11, v1.5.0 8/13, v1.6.0 8/12, v1.7.0 9/13, FAILs kept).

Disclosures: (1) the prereg wrote harmonic coupling as
sin(2*theta_drive - 3*theta_follower), which locks to the
inverse ratio 2/3; implementation uses sin(p*theta_drive -
q*theta_follower) to lock at the stated p/q target. No bar, arm,
seed, kappa, or eps changed. (2) The sham arm is a design flaw:
rotating class assignment by one slot permutes class labels but
the partition sets are the same collection, so sham_classes is
bit-identical to primary (H7 observed exactly 0.0). Interval
attribution is therefore untested this version; a real sham
needs a different partition (e.g. contiguous blocks), new
prereg, fresh seeds.

**Score: 8/13 — the gate fix works, the diversity fix is
partial.** Interval-class sync (4 classes by slot, kappa=0.10
toward class consensus, borderline gate eps=0.30, symmetry
correction 0.5) vs v1.5.0 global sync: gate now matters —
primary - primary_open crystallized +0.0035/+0.0036 (H6 PASS,
bar +0.002 unmoved; v1.5.0 gate was -0.0001 decorative), gate
pass fraction 0.878 both splits, strictly inside (0.05, 0.95)
(H11 PASS, observer diff exactly 0.0). Diversity improves vs
global sync by +0.0109/+0.0098 (H4 FAIL, bar +0.01 — split B
just under) and primary crystallized is non-inferior, in fact
higher, than global (+0.0027/+0.0028, H10 PASS), but diversity
vs legacy is still -0.025/-0.027, breaching the unmoved -0.02
guardrail (H3 FAIL; global sync here -0.036). Locality buys
about a third of the homogenization back, not all of it.
Dispersion worsens again (+0.0019/+0.0022, H5 FAIL, bar -0.005
unmoved) and phase spread improves below bar (-0.0022/-0.0030,
H9 FAIL). Unscored interval_only (no symmetry correction) has
the highest final crystallized (0.8996/0.9008) and lower
dispersion (0.0165/0.0164) than primary — the v1.5.0 reading
that symmetry correction fights sync stands; no bar was set for
that arm, so it is a next-prereg candidate, not a result.
Interval/binaural exactness (H12 PASS): fifth sol 3:2 =
701.955 cents, rotation number 0.5; binaural carriers 100/150 Hz
recovered ratio 1.5, beat 50 Hz; unison beat exactly 0; rotation
locking measured 1.500 coupled vs 1.850 uncoupled detuned
control. Calibrator (H13 PASS): accepts frozen, rejects moved
bar / acceptance claim / observer_diff != 0 by name.

## Arm means (final / dispersion / pairwise / delta / novelty / symerr / phase / gatepass / bubbles)

| Arm | Final A/B | Disp A/B | Pairwise A/B | Delta A/B | Novelty A/B | SymErr | Phase A/B | GatePass | Bubbles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| legacy | 0.8962/0.8974 | 0.0168/0.0164 | 1.0678/1.0683 | -0.160/-0.159 | 0.150/0.150 | 0.0444 | 0.0249/0.0258 | 0 | 24.0 |
| gentle | 0.8982/0.8998 | 0.0174/0.0168 | 1.0628/1.0624 | -0.026/-0.027 | 0.1415/0.1416 | 0.0398 | 0.0244/0.0250 | 0 | 24.0 |
| global_sync | 0.8941/0.8956 | 0.0183/0.0181 | 1.0317/1.0314 | -0.016/-0.018 | 0.1372/0.1379 | 0.0174/0.0173 | 0.0204/0.0205 | 0 | 24.0 |
| primary | 0.8969/0.8984 | 0.0193/0.0190 | 1.0426/1.0412 | -0.025/-0.028 | 0.1400/0.1411 | 0.0179/0.0178 | 0.0222/0.0220 | 0.878 | 24.0 |
| primary_open | 0.8934/0.8948 | 0.0186/0.0184 | 1.0383/1.0369 | -0.024/-0.027 | 0.1396/0.1406 | 0.0178/0.0177 | 0.0216/0.0217 | 0.878 | 24.0 |
| sham_classes | = primary bit-identical (design flaw, disclosed) | | | | | | | | |
| interval_only | 0.8996/0.9008 | 0.0165/0.0164 | 1.0389/1.0385 | -0.023/-0.024 | 0.1400/0.1403 | 0.0356/0.0355 | 0.0204/0.0208 | 0.888 | 24.0 |

## Hypotheses (bar both splits + Holm p < 0.05, family H1-H10)

| ID | Contrast | A | B | Pooled 95% CI | Holm p | Verdict |
|---|---|---:|---:|---|---:|---|
| H1 | delta >= -0.05 | -0.0251 | -0.0283 | [-0.0286, -0.0248] | 0.0005 | PASS |
| H2 | novelty >= 0.12 | 0.1400 | 0.1411 | [0.1396, 0.1415] | 0.0005 | PASS |
| H3 | primary-legacy pairwise >= -0.02 | -0.0252 | -0.0270 | [-0.0271, -0.0251] | 1.0 | **FAIL** |
| H4 | primary-global pairwise >= +0.01 | +0.0109 | +0.0098 | [0.0095, 0.0112] | 0.0005 | **FAIL** |
| H5 | primary-gentle dispersion <= -0.005 | +0.0019 | +0.0022 | [0.0016, 0.0025] | 1.0 | **FAIL** |
| H6 | primary-open crystallized >= +0.002 | +0.0035 | +0.0036 | [0.0032, 0.0039] | 0.0005 | PASS |
| H7 | primary-sham pairwise >= +0.005 | 0.0000 | 0.0000 | [0.0, 0.0] | 1.0 | **FAIL** |
| H8 | primary-gentle symmetry_error <= -0.01 | -0.0219 | -0.0219 | [-0.0221, -0.0217] | 0.0005 | PASS |
| H9 | primary-gentle phase_spread <= -0.005 | -0.0022 | -0.0030 | [-0.0031, -0.0021] | 1.0 | **FAIL** |
| H10 | primary-global crystallized >= -0.002 | +0.0027 | +0.0028 | [0.0022, 0.0034] | 0.0005 | PASS |
| H11 | observer diff == 0.0, gate pass in (0.05, 0.95) | 0.0, 0.878 | 0.878 | — | — | PASS |
| H12 | interval/binaural exactness | fifth 701.955c, beat 50 Hz, locking 1.500 vs 1.850 | — | — | — | PASS |
| H13 | calibrator discipline | accept frozen; reject moved/acceptance/observer | — | — | — | PASS |

## Reading, with the frozen warnings applied

- **Gate: fixed at this site.** A borderline band eps=0.30 makes
  the formal-spec gate bind on ~12% of class-sites and buys
  +0.0035 crystallized over open — the first sync-site gate
  effect that is not decorative or collapse-driven. Borderline
  passes 0, named, never guessed.
- **Diversity: improved, not repaired.** Class-local consensus
  recovers ~0.010 of global sync's ~0.036 homogenization and
  raises crystallized, but the unmoved -0.02 guardrail still
  breaches. More classes or smaller kappa are the obvious next
  knobs — under a new prereg, not retuned here.
- **Attribution untested.** Sham partition flaw (above) means
  "interval structure vs mere locality" remains open. The
  phonetic names (do/fa/sol) are labels; nothing measured here
  shows the 3:2 naming itself does work in the dynamics.
- **Symmetry correction still fights sync** on dispersion
  (interval_only unscored is better on final + dispersion);
  phase visibility remains near ceiling.
- **Leakage/ceiling warnings stand:** consensus uses target
  signs `h` the dynamics already use; zero external
  observations; beat/rotation numbers are arithmetic identities
  of synthetic signals. 3:2 is a ratio, not a place.

## Next falsifiable (not run, bars not set here)

1. Interval sync without symmetry correction as primary
   (interval_only frontier), real sham partition (contiguous
   blocks vs interleaved classes), fresh seeds.
2. Class count / kappa frontier priced against the -0.02
   diversity guardrail (8 classes, kappa 0.05), discovery /
   confirmation split.
3. Heterogeneity first (mixed-efficiency population) before
   more saturation-regime sync variants; external withheld-seed
   replication remains the bottleneck.

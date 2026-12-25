<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Infinity Membrane — External Review v4.2.0

Author: Jean-Francois Brisson (Spark AI NLP), Fredericton,
New Brunswick, Canada. Date: 2026-12-24.
Repository: https://github.com/sparkainlp-x/infinity-membrane
Public main at writing: v3.8.0, commit effd88b.
This report covers local v3.9.0-v4.2.0, push-ready,
not yet pushed. Zenodo DOI 10.5281/zenodo.25590317 is
the v2.7.0 deposit only. Matrix DOI 10.5281/zenodo.25546972
is a separate record, not this code.

## 1. Scope — read this first

Classical toy simulation on arrays. No claim about
nature, spacetime, wormholes, quantum mechanics, brains,
consciousness, healing, or living systems. Every evocative
name (bubble, wormhole, Klein, crystal, serpentine,
observer) is a label for a plain mechanism in code.
Zero external observations. Nothing here is independently
replicated yet; that is the point of this call.

Discovery Log v1.9.0-v4.1.0: 233/276 preregistered
hypotheses passed, 43 FAILs kept, never deleted.
v4.2.0 is a falsification bench, not a tuning round:
10/12, total 243/288, 45 FAILs kept. Tests 277/277.

## 2. What v4.2 tested (prereg frozen before code)

Identical paired seeds (A 20421000+i, B 20422000+i,
n=64 per arm), identical Klein-topology dynamics,
only the gate policy differs:

- v41: frozen 3-band median calibrator + low-trust
  cumulative deposit budget B = 0.20.
- static_allow: gate = 1. static_deny: gate = 0.
- ema_cosine: EMA alpha = 0.30 of calibration cosine.
- sign_pooled: single pooled sign-agreement law gate.
- oracle: gate = 1 if mean(sign(source) * h) > 0 else 0,
  using the true target h (intended upper bound).

Kill criteria K1-K4 were decided before the run.

## 3. Baseline ladder (mean acc / net, seed set A)

| scenario | v41 | allow | deny | ema | sign | oracle |
|---|---|---|---|---|---|---|
| aligned acc | 0.9355 | 0.9355 | 0.7333 | 0.9355 | 0.9355 | 0.9355 |
| aligned net | 0.8664 | 0.8664 | 0.4646 | 0.8668 | 0.8664 | 0.8664 |
| foreign acc | 0.7324 | 0.4924 | 0.7333 | 0.7223 | 0.7007 | 0.6668 |
| foreign net | 0.4628 | -0.0149 | 0.4646 | 0.4423 | 0.3997 | 0.3322 |
| mimicry50 acc | 0.5778 | 0.5566 | 0.7333 | 0.5663 | 0.5566 | 0.6050 |
| mimicry50 net | 0.1548 | 0.1128 | 0.4646 | 0.1284 | 0.1127 | 0.2090 |

Per-seed median/IQR and paired win-rates are in
results_v4.2.0.json. Headline: aligned, every gate
saturates and policies tie; the calibrator earns
nothing there. Foreign, v41 protects vs allow
(net 0.4628 vs -0.0149, paired win-rate 0.984) and
beats EMA/sign, but static_deny still edges it
(0.4646). H4 FAIL kept: the sign-overlap oracle is
not an upper bound (foreign net 0.3322 < v41 0.4628)
because positive sign overlap by chance still deposits
foreign content. A scenario-oracle is the correct
ceiling; fixing that is a future prereg, not a rewrite.

## 4. Kill criteria — two triggered, reported as triggered

K1 TRIGGERED. Adaptive mimicry: attacker copies a
fraction p of calibration-row signs, rest foreign.
False-accept (trusted, budget bypassed): p=0 -> 0.0156,
p=0.25 -> 0.3906, p=0.50 -> 0.9219, p=0.75 -> 1.0000,
p=1.00 -> 1.0000. Net at p=0.50 is 0.1548 vs deny
0.4646 (minus 0.3098). Calibration-only gating is
killed as a defence against an attacker who knows or
controls half the calibration zone. This is the
headline falsification artifact of v4.2.

K2 TRIGGERED. Lift over best non-oracle baseline,
averaged aligned/foreign: -0.0011, below the 0.02 bar
(best baselines: EMA aligned, deny foreign). Complexity
is not justified by lift in this toy. Its measured
value is narrower: foreign protection vs allow/EMA/sign.

K3 not triggered. Stale reference (wrong episode):
aligned net v41 0.5022 vs EMA 0.5104 vs deny 0.4646;
v41 minus EMA = -0.0081, inside the -0.02 kill line.
A wrong frozen reference degrades but does not make
aligned help harmful (H7 pass).

K4 scoped. Mutation bench on a real hash-chain trace:
edit-middle, reorder-adjacent, delete-middle detected
3/3. Truncate-tail, append-forged (valid recomputed
hash), and edit+rehash-all are NOT detected. A bare
hash chain needs an externally committed head, length,
or signature; any standalone tamper-proof claim is
killed, the scoped claim stands. Observer: read-only
noise state_diff exactly 0.0; leaky observer diff
1.9347, detected (invariant can fail, H10 pass).

## 5. Frozen-spec unseen regimes (zero edits to v41)

Net v41 / deny / EMA: damage20 0.9631 / 0.6878 / 0.9636;
damage50 0.6833 / 0.2383 / 0.6835; noise015 0.8645 /
0.4646 / 0.8653; asym10 0.6740 / 0.4646 / 0.6746;
mimicry50 0.1548 / 0.4646 / 0.1284; stale 0.5022 /
0.4646 / 0.5104. v41 beats deny in 5/6 (H11 pass);
the one loss is the K1 mimicry regime. Asymmetry
scope: aligned acc q=0 -> 0.9355, q=0.10 -> 0.8388,
q=0.25 -> 0.7252. The D2 source value depends on a
D2 target, as preregistered (H8 pass).

H12 FAIL kept: seed set B foreign do-no-harm missed,
acc 0.7228 < deny 0.7397 - 0.01. Do-no-harm is not
robust across seed sets at n=64.

## 6. Reproducibility catch (Phase 0)

Replaying run_v410.py non-destructively
(python3 replay.py run_v410.py --out-dir DIR) scores
11/12, not the stored 10/12. Cause: H5 compares
max_klein < max_torus strictly; both maxima are
mathematically 8.0 and eigensolver floating noise
(about 1e-15) flips the bit. Dynamics replay identical.
Stored FAIL stands (conservative). Lesson recorded:
strict spectral comparisons need tolerances. Legacy
runners overwrite results in place; replay.py and
run_v420.py --out-dir remove that hazard. SHA256SUMS
and MANIFEST.sha256 cover the tree at v4.2.0;
verify with sha256sum -c SHA256SUMS.

Environment of record: CPython 3.11.10, numpy 2.4.6,
pytest 9.2.0, requirements-lock.txt. Commands:
python3 -m pytest -q  (277 tests)
python3 run_v420.py --out-dir /tmp/v420-out
python3 replay.py run_v410.py --out-dir /tmp/replay-v410

## 7. Replication and falsification call

Most useful external tests, in order:
1. Replay pytest + run_v420.py --out-dir on your
   machine; check score 10/12, K1/K2 triggered,
   observer diff 0.0. Report any drift, especially
   spectral strict-inequality flips like H5.
2. Break the gate cheaper: mimicry below p=0.25,
   band-targeted mimicry (median of 3 bands), or
   stale+mimicry combined. Budget must be stated.
3. Beat the ladder: any policy with aligned+foreign
   lift above v41 on paired seeds, no target access.
4. Remove the calibration zone entirely and show a
   gate that still separates aligned from foreign.
5. Mutation: forge a log that verify_chain accepts
   beyond the three scoped cases, or break the
   read-only observer invariant.
Negative results and counterexamples will be recorded
as-is, with credit, FAILs kept.

## 8. Honest limits

Toy only; dependent hypotheses across versions, pooled
rates descriptive only; calibration zone is constructed
(undamaged rows), which K1 shows is also the attack
surface; D2 target by construction; latency numbers
machine-bound; no adaptive gradient attacker yet
(mimicry is deterministic, budget = calibration
fraction); zero external replication until someone
runs section 7.

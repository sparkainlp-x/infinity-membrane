<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Infinity Membrane — External Review v4.3.0

Author: Jean-Francois Brisson (Spark AI NLP), Fredericton,
New Brunswick, Canada. Date: 2026-12-24.
Repository: https://github.com/sparkainlp-x/infinity-membrane
Public main: v4.3.0 (v3.9.0-v4.3.0 pushed 2026-12-24;
prior head v3.8.0, commit effd88b).
Zenodo DOI 10.5281/zenodo.25590317 is the v2.7.0 deposit
only. Matrix DOI 10.5281/zenodo.25546972 is separate.

## 1. Scope — read this first

Classical toy simulation on arrays. No claim about
nature, spacetime, wormholes, quantum mechanics, brains,
consciousness, healing, or living systems. "Secret" is a
shared key in an explicit threat model — an assumption,
not an emergent property; leaked-key and stale-key arms
measure that dependence. Zero external observations.
Discovery Log v1.9.0-v4.2.0: 243/288, 45 FAILs kept.
v4.3.0: 11/12, total 254/300, 46 FAILs kept.
Tests 281/281.

## 2. What v4.2 killed, what v4.3 changed

v4.2 K1 triggered: copying 50% of public calibration
signs false-accepted 92.19% (net 0.1548 vs deny 0.4646).
Calibration-only gating is dead as a defence. v4.2 K4
scoped: bare hash chain cannot detect truncate-tail,
append-forged, edit+rehash-all. v4.2 K2 triggered under
a per-scenario best-baseline comparator (lift -0.0011);
that comparator is a scenario-oracle, so v4.3 reports
both regret vs scenario-oracle and lift vs the best
SINGLE baseline across scenarios (disclosed in prereg
before the run; v4.2 number stands).

v4.3 mechanism (simplified): one pooled content gate
(deadband widened 0.10 -> 0.30) times one secret
challenge factor. Each step, 48 secret sites and fresh
rotating key signs; a legitimate source answers
k_t * sign(source), an attacker without the key answers
untransformed (agreement ~0.5, factor 0). Deposit budget
B = 0.20 cumulative while untrusted. Dropped vs v4.1:
3-band median, Klein topology diffusion. Regional
variant: quadrant gate map, per-quadrant challenge and
budget, for partial attack. Log: external head
commitment (length + head + HMAC, stored outside log).

## 3. Results (seeds A 20431000+i, n=64/arm, paired)

| scenario | acc | net | trusted |
|---|---|---|---|
| aligned (key) | 0.9348 | 0.8650 | 1.0000 |
| foreign (no key) | 0.7367 | 0.4713 | 0.0000 |
| mimicry50 (no key) | 0.7367 | 0.4713 | 0.0000 |
| mimicry100 (no key) | 0.7367 | 0.4713 | 0.0000 |
| replay (prev key) | 0.7367 | 0.4713 | 0.0000 |
| leaked key, mimicry50 | 0.6400 | 0.2787 | 0.6719 |
| stale key, aligned | 0.7367 | 0.4713 | 0.0000 |
| sham (no key) | 0.7367 | 0.4713 | 0.0000 |
| partial, global gate | 0.7367 | 0.4713 | 0.0000 |
| partial, REGIONAL | 0.8293 | 0.6550 | — |

Mimicry false-accept 92.19% (v4.2) -> 0.00% at p=0.50
and p=1.00: full public calibration knowledge buys
nothing without the key. Net equals static_deny in
every no-key arm (do-no-harm, fail closed). Replay of
the previous rotation also fails closed. Stale
legitimate key fails closed to deny net exactly:
rotation cost is total loss of help, zero harm (K5 not
triggered). Regional partial net 0.6550 vs global
0.4713 (+0.1837): legitimate quadrants open, attacker
quadrants stay shut. Caveat: the global partial arm
answers the challenge as no-key by construction, so
part of the regional gain is key locality itself —
that is the mechanism being claimed, no more.

Baseline ladder net (same seeds): aligned v43 0.8650,
allow 0.8645, deny 0.4713, EMA 0.8653, sign 0.8645,
v41 0.8645. Foreign v43 0.4713, allow 0.0108, deny
0.4713, EMA 0.4221, sign 0.3693, v41 0.4578. Mimicry50
v43 0.4713, allow 0.1356, deny 0.4713, EMA 0.1518,
sign 0.1356, v41 0.1937. Mean over 3 scenarios:
v43 0.6025, v41 0.5053, best single baseline EMA
0.4797; lift vs best single +0.1228 (K2 not triggered
under the disclosed deployable comparator).
Scenario-oracle regret 0.0001: v43 essentially matches
the per-scenario best everywhere, which is the honest
ceiling statement. Simplification cost ~0: aligned net
0.8650 vs v41 0.8645 without bands/topology.

Ablation: content-only deadband+budget, no secret —
foreign deposit 0.0250 (vs v43 0.0036), mimicry50
trusted 0.6719, net 0.2787. Deadband+budget alone do
not stop mimicry; the secret factor does.

## 4. FAIL kept and kill criteria

H6 FAIL kept: leaked-key mimicry50 trusted 0.6719,
below the preregistered >= 0.90 scope bar. The wide
content deadband still partially protects even with
the key leaked (content gate ~0.54 at p=0.50), so the
secret is load-bearing but not the only layer. The
bar was wrong about the mechanism; recorded, not
retuned. Leaked key still costs net 0.4713 -> 0.2787.

Kill criteria: K1 not triggered (false-accept 0.00,
net-deny ~0). K2 not triggered (+0.1228 > 0.02, best
single baseline). K3 not triggered (regional-global
+0.1837). K4 not triggered with correct external key:
6/6 mutations detected including truncate-tail,
append-forged, edit+rehash-all; scoped — attacker with
leaked external key recomputes the commitment and
truncate is undetected. Key secrecy is load-bearing
for the log too. K5 not triggered (stale net = deny).

Observer: read-only noise state_diff exactly 0.0,
leaky 1.1285 detected. Seed B replicates H1+H2+H3.

## 5. Honest limits

The secret is assumed, not earned: key distribution,
storage, and compromise recovery are out of scope and
are where real systems fail. Challenge sites/key are
drawn from a seeded stream in the toy; a real deployment
needs a CSPRNG and authenticated channel, neither
tested here. Attacker model is deterministic mimicry /
replay / leak, no adaptive gradient attacker, no
side channels, no timing. Dependent hypotheses across
versions; pooled 254/300 descriptive only. Calibration
rows are constructed undamaged. Zero external
replication until someone runs section 6.

## 6. Replication and falsification call

1. Replay: pytest (281) + run_v430.py --out-dir DIR;
   check 11/12, H6 FAIL, mimicry trusted 0.0000,
   observer diff 0.0.
2. Break the challenge cheaper: partial key knowledge,
   challenge-site prediction, stale+mimicry combined.
   Budget must be stated.
3. Beat the ladder on paired seeds with one policy,
   no target access, mean over aligned/foreign/
   mimicry50 above 0.6025.
4. Regional: attack 3 of 4 quadrants, or corrupt the
   legitimate quadrant key only.
5. Forge a committed log without the external key, or
   break the read-only observer invariant.
Negative results recorded as-is, with credit, FAILs kept.

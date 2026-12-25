<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v4.3.0 — secret rotating calibration,
# challenge-response, simplification, regional gate,
# external head commitment
Classical toy ONLY. No nature/quantum/brain/
consciousness claim. "Secret" = a shared key in the
threat model, an assumption, not an emergent property.
Frozen before code/run, no pilot on scored seeds.
Seeds A 20431000+i, B 20432000+i, n=64/arm paired
unless stated. Local only, no push, no send.
Jean 2026-12-24: "Go" on the v4.2 fix list (secret
rotating calibration, simplify, external head,
deposit budget + deadband, regional calibrator).

## Why v4.2 forces this design
v4.2 K1 triggered: copying 50% of the public
calibration signs false-accepts 92.19%. Any gate whose
whole evidence is public calibration content is
mimicry-broken. v4.2 K2 triggered under a
per-scenario best-baseline comparator (lift -0.0011);
that comparator is a scenario-oracle (allow wins
aligned, deny wins foreign/mimicry), so no single
deployable policy can beat it by construction. v4.3
reports BOTH: regret vs scenario-oracle (expected
~0, disclosed) and lift vs the best SINGLE baseline
across scenarios (the deployable question). Changing
the comparator is disclosed here, before the run; the
v4.2 number stands as recorded.

## Mechanism (v43_simple, simplified)
One pooled content gate + one secret challenge factor.
Dropped vs v4.1: 3-band median, Klein topology
diffusion term. Kept: D2 source, crystal lock,
hash-chain log, deposit budget.
- Content gate: sign agreement a_c of source vs frozen
  reference on public calibration rows 0-3;
  g_c = sqrt(max(0, (2a_c-1) - 0.30) / 0.70).
  Deadband widened 0.10 -> 0.30 (v4.0 leak fix).
- Challenge-response: each step t the verifier draws
  48 secret sites and secret key signs k_t (rotating,
  fresh per step, secret seed stream). A legitimate
  source answers r = k_t * sign(source) on those
  sites. Verifier agreement a_k of r vs
  k_t * sign(source); factor
  f = sqrt(max(0, (2a_k-1) - 0.30) / 0.70).
  An attacker without the key answers untransformed
  (r = sign(source)): a_k ~ 0.5, f = 0, however well
  it mimics public calibration.
- Gate g = g_c * f. Trusted = g >= 0.5.
- Deposit budget: while untrusted, cumulative
  effective gate sum is capped at B = 0.20 total
  (not per step). Trusted steps bypass, as v4.1;
  the v4.2 bug was false trust, addressed by f.
- Dynamics otherwise v4.2 (12 steps, 35% flips
  outside calibration, tanh update, crystal lock),
  minus the topology diffusion term (simplification).

## Regional variant (v43_regional)
Quadrants TL/TR/BL/BR. Content gate per column half
(calibration rows, cols 0-7 / 8-15), challenge factor
per quadrant (24 secret sites in-quadrant), gate map
per quadrant, deposit budget B = 0.20 per quadrant.
Partial-attack scenario: TL+BR legitimate aligned
with key; TR+BL foreign mimicry (calibration copied
in attacker columns), no key. Global v43_simple on
the same scenario is the comparator.

## Arms and scenarios (paired seeds)
Policies: v43_simple, v43_regional, and baselines
re-run on v4.3 seeds via v4.2 code (static_allow,
static_deny, ema_cosine, sign_pooled, v41).
Scenarios for v43_simple: aligned (legit, key),
foreign (no key), mimicry p in {0.50, 1.00} (no key),
replay (attacker answers with previous step key
k_{t-1}), leaked_key mimicry p=0.50 (attacker has
current key), stale_key aligned (legitimate source
one rotation behind, k_{t-1}), sham (shuffled D2
signs, no key), partial (regional comparator).
Ablation (foreign, descriptive): content-only gate
with deadband+budget vs sign_pooled raw (deposit).
Observer: read-only noisy vs leaky on v43 aligned.

## External head commitment (log governance)
Commitment = (length, head_hash,
HMAC-SHA256(external_key, length || head_hash)),
stored outside the log. Verify = chain valid AND
length/head match AND HMAC matches. Mutations as
v4.2: edit-middle, reorder, delete-middle,
truncate-tail, append-forged, edit+rehash-all.
Scope arm: attacker with leaked external key
recomputes commitment (expected undetected, kept).

## Kill criteria (decided before run)
K1 Secret challenge killed if mimicry p=0.50
   false_accept > 0.25 OR net < deny net - 0.05.
K2 Simplification/complexity not justified if
   v43_simple mean net over aligned+foreign+
   mimicry50 lift over best SINGLE non-oracle
   baseline (same 3 scenarios) < 0.02. Scenario-
   oracle regret reported separately, not a kill.
K3 Regional gate killed if v43_regional partial
   net <= v43_simple partial net.
K4 Head commitment killed if any of the 6 mutations
   is undetected with correct external key; scoped
   (key secrecy load-bearing) if leaked-key arm is
   undetected, as pre-registered.
K5 Rotation fatal if stale-key aligned net <
   deny net - 0.02 (a lagging legitimate source must
   fail closed to do-no-harm, not be harmed).

## Hypotheses (bars ceiling-bounded)
H1 v43 aligned acc >= deny + 50% of gap to 1.
H2 v43 foreign acc >= deny - 0.01 (do-no-harm).
H3 mimicry50 false_accept <= 0.05.
H4 mimicry100 false_accept <= 0.05 (full public
   calibration knowledge buys nothing without key).
H5 replay false_accept <= 0.05 (rotation works).
H6 leaked-key mimicry50 false_accept >= 0.90
   (secret is load-bearing; scope boundary, if this
   fails the threat model is broken, not praised).
H7 stale-key aligned net <= deny + 25% of
   (v43 aligned net - deny net) (lag = fail closed;
   rotation cost is real and measured).
H8 regional partial net >= global partial net +
   10% of (v43 aligned net - deny net).
H9 v43_simple mean net (aligned, foreign,
   mimicry50) >= v41 mean net - 0.01 (simpler is
   not worse; v41 re-run on same seeds/scenarios,
   mimicry50 via v4.2 scenario name).
H10 head commitment detects 6/6 mutations and
    clean log verifies.
H11 sham trusted rate <= 0.05 AND observer
    read-only state_diff == 0.0 exactly AND leaky
    state_diff > 0.
H12 seed set B replicates H1+H2+H3 direction.
FAILs kept. Total after v4.3 = 243 + score, of 300.

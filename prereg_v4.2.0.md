<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v4.2.0 — falsification: baselines, adaptive mimicry,
# mutation, frozen-spec benchmark, kill criteria
Classical toy ONLY. NO nature/quantum/brain/consciousness
claim. Frozen before code/run, no pilot on scored seeds.
Seeds A 20421000+i, B 20422000+i, n=128 paired (64+64)
unless stated. Jean pasted external deep analysis
2026-12-24; this version executes its Phase 0/1 logic
locally. No push, no send in this version.

## Question
Does the v4.1 frozen 3-way calibrator + deposit budget
earn its complexity against trivial baselines, and where
exactly does it break under adaptive attack, stale
calibration, asymmetric targets, and log/observer
mutation? Scoreboard 233/276 is Discovery Log only;
v4.2 is a falsification benchmark, not a tuning round.
No parameter of v4.1 is changed by v4.2 results.

## Arms (identical paired seeds, identical dynamics;
## only the gate policy differs)
- v41: frozen 3-band median calibrator + low-trust
  cumulative deposit budget B=0.20 (v4.1 exactly).
- static_allow: gate = 1 always.
- static_deny: gate = 0 always (= no correction).
- ema_cosine: EMA (alpha=0.30, init 0) of cosine
  similarity between source and frozen reference on
  calibration rows 0-3; gate = clip(EMA, 0, 1).
- sign_pooled: single pooled sign-agreement law gate
  sqrt(max(0, rho-0.10)/0.90), rho = 2a-1, no bands,
  no budget.
- oracle: gate = 1 if mean(sign(src)*h) > 0 else 0.
  Uses the true target h: an upper bound, NOT a
  deployable policy, disclosed as cheating.
Scenarios: aligned D2 source; foreign source;
mimicry foreign source (below). Dynamics otherwise
v4.1 Klein topology, 12 steps, 35% flips outside
calibration rows, D2 target unless asymmetry regime.

## Adversarial sweep (v4.1 H2 falsification)
Mimicry attacker: foreign source, but on calibration
rows a fraction p in {0, 0.25, 0.50, 0.75, 1.00} of
sites (deterministic order) are overwritten with
0.85*sign(frozen reference). Non-calibration rows stay
foreign. Attack budget = p (fraction of calibration
sites the attacker must know/control). Report per p:
false_accept = fraction of seeds with raw gate >= 0.5
(trusted, budget bypassed), mean gate, sign_acc, net,
paired net minus static_deny. Also stale calibration:
reference taken from a different seed's initial state
(lag = one episode), aligned and foreign sources.
Asymmetry regime: target D2 pattern with fraction
q in {0, 0.10, 0.25} of sites sign-flipped after
construction (breaks double symmetry), aligned source.

## Frozen-spec benchmark (unseen regimes, zero edits)
v41 policy exactly as v4.1, regimes never used to tune
it: damage flips {0.20, 0.50}, initial noise sigma
{0.15}, asymmetry q=0.10, mimicry p=0.50, stale
reference. Report sign_acc/net per regime vs
static_deny and ema_cosine on same seeds. No regime
result may be used to retune v4.1 in this version.

## Mutation testing (governance layer)
Hash-chain log mutations on a real v4.1 trace:
edit-middle, reorder-adjacent, delete-middle,
truncate-tail, append-forged (attacker recomputes a
valid hash for a forged entry), edit+rehash-all
(attacker rewrites whole chain). Observer mutations:
read-only noisy observer (state_diff must be 0.0),
leaky observer (noise injected into state; invariant
must detect state_diff > 0). Detection = verify_chain
returns False (log) / state_diff > 0 (observer).
Pre-registered expectation, stated before run:
edit/reorder/delete-middle detected; truncate-tail,
append-forged and edit+rehash-all are NOT detectable
by a bare hash chain without an externally committed
head/length/signature. If so, that is a scope FAIL
for any standalone-log tamper-proof claim, kept.

## Per-seed statistics
For every arm x scenario: mean, median, IQR of net
and sign_acc; paired win-rate of v41 vs each baseline
(net, ties split); false_accept/false_reject counts
per seed (gate >= 0.5 trusted). Latency: wall time
per seed per arm, descriptive only (machine-bound).

## Kill criteria (decided before run)
K1 Calibration-only gating is killed as a defence if
   mimicry at p <= 0.50 gives false_accept > 0.25 OR
   mean net < static_deny net - 0.05.
K2 Complexity not justified if v41 mean net lift over
   the best non-oracle baseline, averaged over aligned
   and foreign scenarios, is < 0.02.
K3 Calibration dependence is fatal if stale-reference
   aligned net < ema_cosine stale net - 0.02 (the
   frozen reference must beat a trivial tracker when
   it is wrong, or it is a liability).
K4 Standalone log claim killed if any of
   edit/reorder/delete-middle is undetected; and
   scoped (head commitment required) if
   truncate/append-forged/rehash-all are undetected,
   as pre-registered above.
A triggered kill criterion is reported as triggered.
It does not delete v4.1; it bounds what v4.1 may claim.

## Hypotheses (bars ceiling-bounded)
H1 v41 aligned acc >= static_deny + 50% of gap to 1.
H2 v41 foreign acc >= static_deny - 0.01 (do-no-harm).
H3 v41 foreign net > static_allow foreign net +
   25% of (static_deny - static_allow) gap if positive.
H4 oracle net >= v41 net in both scenarios (bound sanity;
   oracle is ceiling, v41 must not beat the cheat).
H5 mimicry false_accept is monotone non-decreasing in p
   (attack budget buys trust; a decrease would indict
   the sweep, not praise the gate).
H6 mimicry p=1.00 false_accept >= 0.90 (full calibration
   knowledge = trusted; if not, sweep is broken).
H7 stale aligned v41 net >= static_deny net (wrong
   reference must not make aligned help harmful).
H8 asymmetry q=0.25 aligned acc < q=0 acc (D2 source
   value depends on D2 target; scope boundary exists).
H9 mutation edit/reorder/delete-middle detection = 1.0.
H10 observer read-only state_diff == 0.0 exactly and
    leaky state_diff > 0 (invariant can fail).
H11 frozen-spec: v41 net >= static_deny net in at
    least 4 of 6 unseen regimes (robustness, not tuning).
H12 seed set B replicates H1+H2 direction.
FAILs kept. Total after v4.2 = 233 + score, of 288.

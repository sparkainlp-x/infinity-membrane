<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Formal spec — gate, observer, negative log

Classical toy software only. Symbols: 🫧 bubble (array group),
🚪 gated portal (coupling rule), 💙 keep-good-stuff (the rule
below, not a sentiment). Implementation: `formal_spec.py`;
schema: `negative_log.schema.json`; tests:
`test_formal_spec.py`. Legacy dynamics unchanged: the legacy
gate is `gate(s, eps=0)`, i.e. `max(s, 0)`.

## 1. Types and domains

| Name | Type | Domain | Meaning |
|---|---|---|---|
| `x_i` | float array | finite ℝ per site | bubble i state |
| `h_i` | float array | {−1,+1} per site | target pattern |
| `s_i` | float | finite ℝ, dimensionless | partner alignment at a site |
| `eps` | float | finite ℝ, ≥ 0 | borderline deadband half-width |
| `passed` | float | finite ℝ, ≥ 0 | portal factor after gate |
| verdict | enum | PASS / FAIL / INCONCLUSIVE | preregistered outcome |

## 2. What "aligned" means, exactly

Per site, in `infinity.py`:

```text
aligned_j = x_j * h_j
s_i = mean over active bubbles j != i of aligned_j
```

`aligned_j > 0` means bubble j's state has the same sign as
its own target at that site. Classification is deterministic:

| Condition | Alignment | `passed` |
|---|---|---:|
| `s > eps` | aligned | `s` |
| `s < -eps` | misaligned | `0.0` |
| `|s| <= eps` | **borderline** | `0.0` |

Borderline inputs are neither guessed good nor bad: the
deadband passes nothing and the state is named. With the
legacy `eps=0`, exactly `s=0` is borderline. A future prereg
may freeze `eps>0`; changing eps after seeing results is a
new hypothesis, not a repair of the old bar.

### Gate rule — precondition / postcondition / rejection

- **Precondition:** `s`, `eps` finite real numbers, `eps >= 0`.
- **Postcondition:** table above; `passed >= 0` always;
  aligned input is passed unchanged, never amplified by gate.
- **Rejection states:** non-number → `wrong_type`; NaN/±∞
  `s` → `non_finite`; NaN/±∞ `eps` → `non_finite_epsilon`;
  `eps < 0` → `negative_epsilon`. Every rejection passes
  `0.0` and names its reason — invalid input cannot leak help.

## 3. Observer — no feedback, Diff 0.0

Contract: observer receives a read-only copy (`view.flags.
writeable == False`); its return value is ignored; it draws
no RNG; dynamics never branch on observer state. Therefore
`max |x_observer − x_plain| == 0.0` exactly, same seed.

`ObserverChannel` closes the operational loopholes a reviewer
named: `emit()` is non-blocking, a full queue **drops
telemetry** (counted in `dropped`) instead of applying
backpressure, sink exceptions are isolated in `drain()`, and
no routing/retry/timing decision may read the channel.
Logging can lose records; it cannot change the simulation.

## 4. Negative-results log — append-only, structured

JSON Lines, one FAIL/INCONCLUSIVE per line, SHA-256 hash
chained (`prev_hash` → `entry_hash`, genesis = 64 zeros).
Required fields (`negative_log.schema.json`): schema version,
entry id, UTC timestamp, version, hypothesis id, prereg ref,
metric, bar, observed value, verdict, seed sets, commit,
failure mode, supersedes pointer, hashes.

- **Append-only:** `AppendOnlyNegativeLog` has no update or
  delete API; duplicate `entry_id` is rejected; appending to
  a log that fails verification is refused.
- **Correction rule:** a fix is a *new* entry with
  `supersedes = <old entry_id>`; the old FAIL stays readable.
- **Regression use:** metric + bar + observed + seeds +
  commit make each entry re-runnable and diffable, unlike a
  stack-trace dump. `verify()` detects edits, reordering,
  deletion, and duplicate ids via the hash chain.

## 5. Failure / rejection states (complete list)

Gate: `wrong_type`, `non_finite`, `non_finite_epsilon`,
`negative_epsilon`. Alignment: `aligned`, `misaligned`,
`borderline`. Observer: dropped telemetry (counted), sink
error (counted, isolated). Log: schema error, hash mismatch,
broken chain, duplicate id, append-to-unverified-log refusal.
Hypothesis: PASS, FAIL, INCONCLUSIVE — FAIL is a result,
never silently converted to PASS by a later version.

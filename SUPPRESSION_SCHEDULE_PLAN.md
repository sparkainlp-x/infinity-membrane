<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Plan — wormhole-inside observer, calibration, scheduled suppression (v1.7.0)

Jean's direction 2026-12-23: "Warn hole inside for observer and
calibration make plan for schedule suppression" — read as:
**wormhole inside** (an internal observer channel through the
portal sites) **for observer and calibration**, plus a **plan
for scheduled suppression**. Classical toy ONLY. "Wormhole" is
a label for the portal coupling mask; no claim about nature,
spacetime, brains, consciousness, or living systems.
Suppression is population management inside a simulation,
never a claim about people or groups. Local only; push is
Jean's word (previous push declined; v1.3.0–v1.6.0 local).

## Why (what v1.6.0 measured)

v1.6.0 suppression (bottom quartile at t=12/24/36, frac 0.25)
FAILED its headline: survivor mean fell (-0.0026), floor fell
(-0.0144), diversity breached the guardrail (-0.0463 vs -0.02).
Three named causes, each now a scheduled-design lever:

1. **Last event too late.** t=36 suppression rebirths immature
   children measured at t=40. Lever: last event t=24, leaving a
   16-step maturation window before the final measurement.
2. **Young bubbles carry novelty/diversity.** Bottom-quartile
   ranking preferentially removes children. Lever:
   **age protection** — a bubble younger than 12 steps
   (2x spawn_cooldown) is never suppression-eligible.
3. **Frac too large.** 15+ bubbles suppressed per run.
   Lever: frac 0.125 (about 3 per event at cap 24).

## The schedule (frozen in prereg_v1.7.0.md before any run)

| Event | Step t | Eligible | Rank | Suppress | Then |
|---|---|---|---|---|---|
| 1 | 12 | active, age >= 12 | lowest crystallized | floor(0.125 x n_active), never below half active, never if n_active < 4 | slots refill by self-recreation |
| 2 | 24 | active, age >= 12 | lowest crystallized | same | refill matures t=24..40 (16 steps) |
| — | 36 | **no event** (v1.6.0's late event removed) | — | — | final measurement t=40 |

Age = t - born_at; initial bubbles born_at = -12 (eligible at
the first event only if inefficient — they are the founding
population, not children); children born_at = spawn step.
No RNG is consumed by scheduling, ranking, or age protection.

## Wormhole-inside observer (read-only, no feedback)

The observer does not watch from outside the whole state; it
samples **through the wormhole**: only portal-mask sites of
active bubbles, as a read-only copy (non-portal sites zeroed),
each step, return ignored, exceptions isolated and counted.
It computes interior calibration statistics read-only:
portal-site crystallized fraction, portal aligned amplitude,
coverage (portal site fraction). Dynamics never branch on
observer output, timing, or errors — the formal-spec
no-feedback boundary (FORMAL_SPEC.md) applies unchanged.
Invariant: observer on / throwing / mutation-attempting runs
are bit-identical to observer off (diff exactly 0.0).

## Calibration (audit only, never adaptive)

Calibration checks the frozen plan; it never retunes it
mid-run. A schedule validator (calibrator.py) accepts only
the frozen schedule (times, frac, min_age, maturation window)
and rejects with named reasons: moved event time, removed
age protection, late last event (maturation < 12 steps),
observer_diff != 0, acceptance claims. Observer statistics
are reported beside results; they do not gate, trigger, or
cancel suppression in the scored run — an adaptive variant
would need its own preregistration, because observer-driven
decisions break the no-feedback invariant by construction.

## Guardrails carried unmoved

Mass >= gentle - 0.25; diversity pairwise >= legacy - 0.02;
novelty >= 0.12; inheritance delta >= -0.05. Survivor mean
is never read without them. FAILs stay in results, README,
and the append-only negative log. Zero external observations;
internal fresh seeds are not external replication.

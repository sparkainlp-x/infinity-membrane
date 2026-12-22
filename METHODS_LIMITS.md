<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

---
title: Methods and Limits — infinity-membrane
status: method_spec
epistemic_tier: classical_toy_simulation_and_assurance_config
version_target: main@6254ccc
---

# Methods and Limits

## System Under Study
- **Repository:** `github.com/sparkainlp-x/infinity-membrane`
- **Pinned Reference:** `main` (`6254ccc`) — update this header whenever the commit changes.
- **Role in Framework:** Software verification of gated transitions, symmetry/structure
  checks, and bilingual avatar-frame validation rules.

## Inputs, Units, and Definitions
- Document every state variable, coordinate convention, normalization rule, and
  unit (or dimensionless scaling) before interpreting plots or summaries.
- Separate **deterministic checks** (schema/config validators) from **stochastic or
  parameterized runs** (include RNG seed, step count, and integration scheme).

## Preregistered Thresholds & Pass/Fail Rules
- State exact pass criteria before running a sweep (e.g., `35/35` unit tests;
  `9/10` preregistered items with `1 FAIL` retained).
- Record exact failure modes, reproduction commands, and whether a fix changed
  the metric definition.

## Explicit Limitations (What This Cannot Prove)
- **No external validity:** Passing software tests does not validate real-world
  human, cultural, economic, or hardware performance.
- **No hidden averaging:** Do not report aggregate pass rates without listing
  excluded or failed checks.
- **No unpinned dependencies:** Empty repos, unminted DOIs, and draft specs remain
  out-of-scope placeholders until linked and verified.

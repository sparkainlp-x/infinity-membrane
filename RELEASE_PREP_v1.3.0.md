<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Release prep v1.3.0 — Jean's steps, nothing done yet

Status: **local prep only. No tag created, no release published,
no Zenodo upload.** Zenodo hold stands (Jean, 2026-12-22).

## What v1.3.0 adds over main `41baa10` (100/100)

1. Single-command reproducibility: `python3 reproduce.py`
   (offline; env → negative-log chain → manifest → tests).
2. `verify_log.py` standalone stdlib verifier + sample
   `negative_log.jsonl` (4 real FAILs, hash-chained).
3. Adversarial suite `test_adversarial.py`: observer throws /
   mutates / floods / stalls → diff 0.0; gate fuzzing →
   deterministic named borderline/rejection, never NaN leak;
   log reorder/delete/replay detected. Observer-hook exceptions
   now isolated and counted (`observer_errors`) in `infinity.py`.
4. README 5-year-old → formal-spec translation table +
   explicit refusals (what this system does NOT claim).
5. `CITATION.cff` (version 1.3.0-prep) + `MANIFEST.sha256`
   checksums (`make_manifest.py` regenerates).

## Citation honesty

- This repo has **no DOI**. `CITATION.cff` says so.
- Zenodo `10.5281/zenodo.25546972` is the Spark AI Matrix
  proposal/design record — a **separate** deposit, listed only
  under `references:`. It must never be cited as this code.
- Version sync rule: GitHub tag, CITATION.cff `version:`,
  MANIFEST header, and any future Zenodo deposit must all carry
  the same version string and the manifest SHA-256 of the
  tagged tree. Regenerate the manifest at the tagged commit.

## Jean's steps when ready (in order)

1. Say **Push** — snapshot push, no workflow files.
2. GitHub → Releases → Draft new release → tag `v1.3.0` on the
   pushed commit → paste notes below → Publish. (Jean's tap.)
3. Zenodo: only if Jean lifts the hold and approves exact
   title/abstract/version/file list (`ZENODO_ABSTRACT_DRAFT.md`
   checklist). Then update CITATION.cff with the real DOI.

## Draft release notes (approve exact text before use)

Infinity Membrane v1.3.0 — formal contract hardening.
Single-command offline reproducibility, standalone negative-log
verifier, adversarial fault-injection and gate-fuzzing tests,
metaphor-to-spec translation table, CITATION.cff, SHA-256
manifest. Classical toy only; FAILs kept; observer diff 0.0
even when the observer throws.

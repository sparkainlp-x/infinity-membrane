<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Withheld-seed external replication protocol (design, not run)

Status: design only. No replicator invited, nothing pushed, no
Zenodo action. Classical toy only: a successful run is external
*computational* replication and still zero external observations
of any physical system. Gate discipline stands: replication runs
only when Jean lifts the HOLD and approves the exact invite.

## One primary claim

Under the frozen v0.2/v0.3 canonical configuration
(membranes=2, fixed ellipse, portals=0.30, calib=3.0, cap=24),
gated portals increase final crystallized fraction versus no
portals by at least +0.030. Historical internal result:
+0.117/+0.116 (v0.3.0, n=96+96); the bar is the historical frozen
bar, not refit. Paired withheld seeds, n=256 pairs; endpoint
`Delta_i = cryst_gated - cryst_none` on the same seed. One
primary endpoint, so no multiplicity adjustment on the verdict.
At most two secondaries (gated-open; absolute gated cryst vs
0.85), Holm-corrected, labelled secondary. Observer diff is an
integrity invariant (exactly 0.0), not a hypothesis.

## Freeze before seeds exist

Immutable bundle: this protocol, exact source tree,
`MANIFEST.sha256`, `requirements-lock.txt`, frozen runner and
analysis scripts, arm-config JSON, historical seed-exclusion
list (all scored/pilot/test ranges incl. v1.3.0
13110000-13120095), negative-log head hash, deviation template.
Bundle hash `P = SHA-256(canonical bundle manifest)`, acknowledged
by all parties before seed generation. Any change = new P = new
protocol. Environment of record: CPython 3.11.10, numpy 2.4.6,
pytest 9.2.0, `PYTHONHASHSEED=0`, single-thread BLAS, no network
during the scored run. Replicator runs `reproduce.py` on dummy
material first and returns its hash before seeds are released.
Freeze by bundle hash, never by GitHub HEAD or version label;
reconcile stale test-count references before freezing.

## Roles, commitment, blinding

Author (Jean: approves bundle, sees no seeds/interim results),
independent seed custodian, external runner (executes once, does
not analyse), analyst (masked arms only), adjudicator (deviation
rulings; preferably not author/runner). Conflicts declared at
freeze. After P is acknowledged, custodian draws a 32-byte CSPRNG
secret S and publishes commitment
`C = SHA-256("IM-EXTREP-v1" || 0x00 || P_bytes || S)` with UTC
timestamp to all parties before deriving seeds. Seeds:
`HMAC-SHA256(S, "IM-EXTREP-v1/seed/{i}/{a}")`, first 8 bytes mod
2147483647, rejecting zero/duplicate/historical-range values by
incrementing attempt a. Derivation code is in the frozen bundle,
tested on a dummy secret. Custodian sends seeds only to the
runner; runner returns raw-output SHA-256 immediately, printing
only counts/hashes; custodian relabels arms A/B from S; analyst
runs frozen analysis and returns its hash; only then are S, the
seed list, and the A/B mapping revealed and verified by all.

## Frozen analysis

Written, hashed, and dry-run (synthetic + historical data) before
commitment. Report n pairs, mean Delta, paired SD/SE, two-sided
95% t CI (df=255), descriptive paired t p, min/median/max,
fraction Delta>0. Sensitivity, non-decisional: Wilcoxon
signed-rank, 10,000-resample percentile bootstrap CI with fixed
seed derived from P. No outlier removal, imputation, or seed
replacement; missing/non-finite pairs are integrity failures.

## Verdicts

Integrity gates first: P and manifest match, reproduce.py pass,
commitment verifies, seeds derive and pass exclusions, 512 runs
present/paired/finite, observer diff exactly 0.0, runner/analysis
hashes match, no undisclosed interim look.

- ACCEPT (material replication): lower 95% CI bound > +0.030.
- REJECT (material claim not replicated): upper 95% CI bound
  < +0.030. Rejects the material claim, not any smaller effect.
- INCONCLUSIVE: CI straddles +0.030, any integrity gate fails,
  abort/deviation/blinding failure, or deadline missed.

Attenuation below the historical +0.117 is reported plainly;
success is never redefined after unmasking. Rerun on the same
seeds only if a crash occurred before any endpoint value was
computed/displayed/written, with adjudicator approval; otherwise
a fix means a new protocol, commitment, and seeds, with the
original attempt preserved.

## Timeline and failure capsule

Day 0 freeze/acknowledge P; Day 1 commitment C; Days 2-7
environment + reproduce.py + dry runs, hashes returned; Day 8
seeds to runner only, single run within 24 h, raw hash within
1 h; Day 9 masked analysis hash; Day 10 reveal/verify/verdict;
by Day 14 full report to all parties regardless of outcome.
Missed Day 8/14 without approved extension = INCONCLUSIVE.

Every outcome preserves a capsule: protocol + acknowledgements,
bundle manifest + P, commitment + reveal verification, revealed
seed list, raw per-seed CSV, runner/analysis code + hashes,
masked/unmasked outputs, stdout/stderr/exit codes, environment
record, deviation log + ruling, verdict, capsule SHA-256. FAIL or
INCONCLUSIVE appends a hash-chained `negative_log.jsonl` entry
(bar: lower 95% CI > +0.030) verified by `verify_log.py`; PASS is
recorded in the report, not forced into the negative log.

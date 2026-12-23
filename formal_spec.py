# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Formal contract for gated portal, observer, negative log.

Classical toy software only. This module does not change the
legacy dynamics in infinity.py; it makes their boundary rules
explicit and testable. Legacy gated portal is gate(s, eps=0).
"""
from __future__ import annotations

import hashlib
import json
import math
import queue
from dataclasses import asdict, dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Iterable


class Alignment(str, Enum):
    ALIGNED = "aligned"          # s > eps
    MISALIGNED = "misaligned"    # s < -eps
    BORDERLINE = "borderline"    # |s| <= eps: indeterminate


class GateRejection(str, Enum):
    NON_FINITE = "non_finite"
    WRONG_TYPE = "wrong_type"
    NEGATIVE_EPSILON = "negative_epsilon"
    NON_FINITE_EPSILON = "non_finite_epsilon"


@dataclass(frozen=True)
class GateResult:
    alignment: Alignment | None
    passed: float                 # portal contribution factor
    rejection: GateRejection | None = None

    @property
    def accepted_input(self) -> bool:
        return self.rejection is None


def _is_number(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def classify_alignment(s: float, eps: float = 0.0) -> Alignment:
    """s is dimensionless partner alignment, domain finite R.

    In infinity.py, per site:
      aligned_j = x_j * h_j
      s_i = mean_{j != i, active} aligned_j
    s > eps is aligned, s < -eps misaligned, otherwise
    borderline. Borderline is not guessed as good or bad.
    """
    r = gate(s, eps)
    if r.rejection is not None:
        raise ValueError(r.rejection.value)
    assert r.alignment is not None
    return r.alignment


def gate(s: float, eps: float = 0.0) -> GateResult:
    """Deterministic gated-portal rule.

    Preconditions: s, eps finite real numbers; eps >= 0.
    Postconditions:
      aligned    -> passed == s
      misaligned -> passed == 0.0
      borderline -> passed == 0.0 (deadband, no judgement call)
      invalid    -> passed == 0.0 and rejection is named
    Legacy equivalence: eps=0 gives passed == max(s, 0).
    """
    if not _is_number(s) or not _is_number(eps):
        return GateResult(None, 0.0, GateRejection.WRONG_TYPE)
    if not math.isfinite(float(eps)):
        return GateResult(None, 0.0, GateRejection.NON_FINITE_EPSILON)
    if float(eps) < 0:
        return GateResult(None, 0.0, GateRejection.NEGATIVE_EPSILON)
    if not math.isfinite(float(s)):
        return GateResult(None, 0.0, GateRejection.NON_FINITE)
    s, eps = float(s), float(eps)
    if s > eps:
        return GateResult(Alignment.ALIGNED, s)
    if s < -eps:
        return GateResult(Alignment.MISALIGNED, 0.0)
    return GateResult(Alignment.BORDERLINE, 0.0)


class ObserverChannel:
    """No-feedback observer boundary.

    emit() is non-blocking and return-value-free for dynamics:
    a full queue drops telemetry (counted), sink exceptions are
    isolated in drain(), and no timing/retry/routing decision
    may read this object. Therefore logging, timing, and
    backpressure cannot feed back into the simulated system.
    """

    def __init__(self, maxsize: int = 1024):
        if not isinstance(maxsize, int) or isinstance(maxsize, bool) \
                or maxsize <= 0:
            raise ValueError("maxsize must be a positive int")
        self._q: queue.Queue[Any] = queue.Queue(maxsize=maxsize)
        self.dropped = 0
        self.sink_errors = 0

    def emit(self, record: Any) -> None:
        try:
            self._q.put_nowait(record)
        except queue.Full:
            self.dropped += 1       # drop telemetry, never stall sim

    def drain(self, sink: Callable[[Any], Any]) -> int:
        n = 0
        while True:
            try:
                record = self._q.get_nowait()
            except queue.Empty:
                return n
            try:
                sink(record)         # return value deliberately ignored
                n += 1
            except Exception:
                self.sink_errors += 1


NEGATIVE_LOG_FIELDS = {
    "schema_version", "entry_id", "timestamp_utc", "version",
    "hypothesis_id", "prereg_ref", "metric", "bar", "observed",
    "verdict", "seed_sets", "commit", "failure_mode",
    "supersedes", "prev_hash", "entry_hash",
}
GENESIS_HASH = "0" * 64


def _canonical(entry: dict[str, Any]) -> bytes:
    body = {k: v for k, v in entry.items() if k != "entry_hash"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode()


def entry_hash(entry: dict[str, Any]) -> str:
    return hashlib.sha256(_canonical(entry)).hexdigest()


def validate_negative_entry(entry: Any) -> list[str]:
    """Structured regression record, not a stack-trace dump."""
    errors: list[str] = []
    if not isinstance(entry, dict):
        return ["entry must be an object"]
    missing = NEGATIVE_LOG_FIELDS - entry.keys()
    extra = entry.keys() - NEGATIVE_LOG_FIELDS
    if missing:
        errors.append(f"missing fields: {sorted(missing)}")
    if extra:
        errors.append(f"unknown fields: {sorted(extra)}")
    if entry.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")
    if entry.get("verdict") not in ("FAIL", "INCONCLUSIVE"):
        errors.append("negative log verdict must be FAIL or INCONCLUSIVE")
    for k in ("entry_id", "timestamp_utc", "version", "hypothesis_id",
              "prereg_ref", "metric", "bar", "commit", "failure_mode"):
        if not isinstance(entry.get(k), str) or not entry[k].strip():
            errors.append(f"{k} must be a non-empty string")
    if not _is_number(entry.get("observed")) or \
            not math.isfinite(float(entry.get("observed", math.nan))):
        errors.append("observed must be a finite number")
    seeds = entry.get("seed_sets")
    if not isinstance(seeds, list) or not seeds or \
            not all(isinstance(x, str) and x for x in seeds):
        errors.append("seed_sets must be a non-empty list of strings")
    if entry.get("supersedes") is not None and \
            not isinstance(entry.get("supersedes"), str):
        errors.append("supersedes must be a string or null")
    for k in ("prev_hash", "entry_hash"):
        v = entry.get(k)
        if not isinstance(v, str) or len(v) != 64 or \
                any(c not in "0123456789abcdef" for c in v):
            errors.append(f"{k} must be lowercase sha256 hex")
    if not errors and entry_hash(entry) != entry["entry_hash"]:
        errors.append("entry_hash mismatch")
    return errors


class AppendOnlyNegativeLog:
    """Append-only JSONL hash chain.

    There is intentionally no update/delete API. A correction is
    a new entry whose supersedes field names the old entry_id;
    the old FAIL remains readable forever.
    """

    def __init__(self, path: str | Path):
        self.path = Path(path)

    def entries(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        return [json.loads(line) for line in
                self.path.read_text().splitlines() if line.strip()]

    def verify(self) -> list[str]:
        errors, prev, seen = [], GENESIS_HASH, set()
        for i, e in enumerate(self.entries()):
            errors += [f"line {i+1}: {x}"
                       for x in validate_negative_entry(e)]
            if e.get("prev_hash") != prev:
                errors.append(f"line {i+1}: prev_hash chain broken")
            if e.get("entry_id") in seen:
                errors.append(f"line {i+1}: duplicate entry_id")
            seen.add(e.get("entry_id"))
            prev = e.get("entry_hash", prev)
        return errors

    def append(self, entry_without_hashes: dict[str, Any]) -> dict:
        existing = self.entries()
        if self.verify():
            raise ValueError("existing log does not verify; refusing append")
        entry = dict(entry_without_hashes)
        entry["prev_hash"] = (existing[-1]["entry_hash"]
                              if existing else GENESIS_HASH)
        entry["entry_hash"] = entry_hash(entry)
        errors = validate_negative_entry(entry)
        if errors:
            raise ValueError("; ".join(errors))
        if entry["entry_id"] in {e["entry_id"] for e in existing}:
            raise ValueError("duplicate entry_id")
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, sort_keys=True,
                                ensure_ascii=False) + "\n")
        return entry

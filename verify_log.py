# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Standalone negative-log verifier (stdlib only, offline).

Usage: python3 verify_log.py [negative_log.jsonl] [--gate-demo]
Walks the append-only SHA-256 hash chain: flags tampered,
reordered, duplicated, or malformed entries. Exit 0 = verified.
"""
import sys
from pathlib import Path

import formal_spec as F


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    path = Path(args[0]) if args else Path("negative_log.jsonl")
    if not path.exists():
        print(f"FAIL: log not found: {path}")
        return 1
    log = F.AppendOnlyNegativeLog(path)
    try:
        entries = log.entries()
    except Exception as e:  # malformed JSON line
        print(f"FAIL: unparseable log: {e}")
        return 1
    errors = log.verify()
    for i, e in enumerate(entries, 1):
        print(f"{i}. {e.get('entry_id')} {e.get('verdict')} "
              f"{e.get('hypothesis_id')} observed={e.get('observed')} "
              f"bar={e.get('bar')!r} supersedes={e.get('supersedes')}")
    if errors:
        print("FAIL: hash chain / schema errors:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(entries)} entries, hash chain intact, "
          f"head={entries[-1]['entry_hash'][:16]}..." if entries
          else "OK: empty log")
    if "--gate-demo" in argv:
        print("Gate boundary (named, deterministic):")
        for s, eps in [(0.5, 0.0), (-0.5, 0.0), (0.0, 0.0),
                       (0.001, 0.01), (float("nan"), 0.0),
                       ("x", 0.0), (0.5, -0.1)]:
            r = F.gate(s, eps)
            name = (r.alignment.value if r.alignment
                    else f"rejected:{r.rejection.value}")
            print(f"  gate({s!r}, eps={eps}) -> {name}, passed={r.passed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

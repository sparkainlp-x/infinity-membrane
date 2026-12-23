# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Single-command reproducibility path (offline).

  git clone <repo> && cd infinity-membrane && python3 reproduce.py

Steps: interpreter/deps check -> negative-log hash chain ->
SHA-256 manifest -> full test suite (pytest if present, else
stdlib+numpy smoke checks). Exit 0 only if every step passes.
No network access is used or required.
"""
import hashlib
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def step(name, fn):
    t0 = time.time()
    ok, detail = fn()
    print(f"[{'OK' if ok else 'FAIL'}] {name} "
          f"({time.time()-t0:.1f}s) {detail}")
    return ok


def check_env():
    try:
        import numpy
        return True, f"python {sys.version.split()[0]}, numpy {numpy.__version__}"
    except ImportError:
        return False, "numpy missing: pip install -r requirements-lock.txt"


def check_log():
    r = subprocess.run([sys.executable, "verify_log.py",
                        "negative_log.jsonl"],
                       cwd=ROOT, capture_output=True, text=True)
    last = (r.stdout.strip().splitlines() or [""])[-1]
    return r.returncode == 0, last


def check_manifest():
    mf = ROOT / "MANIFEST.sha256"
    if not mf.exists():
        return False, "MANIFEST.sha256 missing (run make_manifest.py)"
    bad = []
    for line in mf.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        digest, rel = line.split(None, 1)
        p = ROOT / rel.strip().lstrip("*")
        if not p.exists() or hashlib.sha256(
                p.read_bytes()).hexdigest() != digest:
            bad.append(rel.strip())
    return not bad, (f"{len(bad)} mismatched: {bad[:5]}" if bad
                     else "all listed files match SHA-256")


def check_tests():
    try:
        import pytest  # noqa: F401
    except ImportError:
        # Zero-dependency fallback: invariant smoke checks only.
        sys.path.insert(0, str(ROOT))
        import formal_spec as F
        assert F.gate(0.5).passed == 0.5
        assert F.gate(0.0).alignment is F.Alignment.BORDERLINE
        assert F.gate(float("nan")).passed == 0.0
        return True, "pytest absent; smoke checks passed (install lockfile for full suite)"
    r = subprocess.run([sys.executable, "-m", "pytest", "-q"],
                       cwd=ROOT, capture_output=True, text=True)
    tail = (r.stdout.strip().splitlines() or [""])[-1]
    return r.returncode == 0, tail


def main():
    t0 = time.time()
    results = [step("environment", check_env),
               step("negative log", check_log),
               step("manifest", check_manifest),
               step("test suite", check_tests)]
    print(f"{'ALL OK' if all(results) else 'FAILED'} "
          f"in {time.time()-t0:.1f}s")
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())

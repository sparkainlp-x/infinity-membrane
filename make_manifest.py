# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Regenerate MANIFEST.sha256 for release v4.3.0 (offline).

Lists every tracked-content file except caches and the manifest
itself. Run after any edit, before tagging a release.
"""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".git"}
SKIP_FILES = {"MANIFEST.sha256", "SHA256SUMS"}


def main():
    lines = ["# Infinity Membrane SHA-256 manifest",
             "# version: 4.3.0 (release tag is Jean's step)",
             "# regenerate: python3 make_manifest.py"]
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p.name in SKIP_FILES:
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        rel = p.relative_to(ROOT).as_posix()
        lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}")
    (ROOT / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    print(f"wrote MANIFEST.sha256: {len(lines)-3} files")


if __name__ == "__main__":
    main()

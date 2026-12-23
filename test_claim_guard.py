# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Outside-box guard: commercial docs must not re-inflate claims."""
import pathlib
ROOT = pathlib.Path(__file__).parent
BANNED = ["measured confidence", "ultra-performant", "23644437",
          "1-2 mA", "100 uA", "Infinite holographic"]
def test_commercial_docs_clean():
    for name in ["SUPPORT.md", "ARCHITECTURE.md", "BRAIN_WATER_ELECTRODE.md"]:
        text = (ROOT / name).read_text()
        for phrase in BANNED:
            assert phrase not in text, f"{phrase!r} in {name}"
def test_support_self_contained_limits():
    text = (ROOT / "SUPPORT.md").read_text()
    for needle in ["classical toy", "No human-contact pathway",
                   "Zero external observations", "25546972",
                   "NOT calibrated", "cannot perform until"]:
        assert needle in text, needle

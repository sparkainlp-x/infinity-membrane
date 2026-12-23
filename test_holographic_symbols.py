# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Duplicate-detection tests for the holographic symbols index."""
import copy
import os

from holographic_symbols import (MODULES, REQUIRED_MODULES, SYMBOLS,
                                 render_html, render_markdown,
                                 symbols_for_module, validate)

ROOT = os.path.dirname(os.path.abspath(__file__))


def test_registry_clean_and_links_exist():
    assert validate(root=ROOT) == []


def test_required_modules_all_covered():
    for mod in REQUIRED_MODULES:
        assert symbols_for_module(mod), mod


def test_duplicate_glyph_detected():
    bad = copy.deepcopy(SYMBOLS)
    bad[1]["glyph"] = bad[0]["glyph"]
    assert any("duplicate glyph" in e for e in validate(bad))


def test_duplicate_id_and_alias_detected():
    bad = copy.deepcopy(SYMBOLS)
    bad[1]["id"] = bad[0]["id"]
    bad[2]["aliases"] = [SYMBOLS[0]["name"]]
    errs = validate(bad)
    assert any("duplicate symbol id" in e for e in errs)
    assert any("duplicate name/alias" in e for e in errs)


def test_same_module_linked_twice_detected():
    bad = copy.deepcopy(SYMBOLS)
    bad[0]["modules"].append(dict(bad[0]["modules"][0]))
    assert any("linked twice" in e for e in validate(bad))


def test_unknown_module_and_broken_link_detected():
    bad = copy.deepcopy(SYMBOLS)
    bad[0]["modules"] = [{"module": "nope", "role": "x"}]
    assert any("unknown module" in e for e in validate(bad))
    mods = copy.deepcopy(MODULES)
    mods["core"]["code"] = "missing_file.py"
    assert any("broken code link" in e
               for e in validate(modules=mods, root=ROOT))


def test_intentional_duplication_is_not_an_error():
    # One symbol in many modules is the design, not a duplicate.
    observer = [s for s in SYMBOLS if s["id"] == "observer"][0]
    assert len(observer["modules"]) >= 6
    assert validate() == []


def test_generated_index_files_match_registry():
    with open(os.path.join(ROOT, "HOLOGRAPHIC_SYMBOLS.md")) as f:
        assert f.read() == render_markdown()
    with open(os.path.join(ROOT, "holographic-symbols.html")) as f:
        page = f.read()
    assert page == render_html()
    for s in SYMBOLS:  # every glyph duplicated into the visual page
        assert s["glyph"] in page
        assert f'id="{s["id"]}"' in page

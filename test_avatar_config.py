# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Avatar config validator tests, incl. Jean's pasted draft
(2026-12-22) as the regression fixture: weights sum 0.90 is
canonical, but locked policy + snapshot weights, threshold
0.40, and generation cap 0 must all be flagged."""
import copy
import json
import os

import avatar_config as A

HERE = os.path.dirname(os.path.abspath(__file__))


def example():
    with open(os.path.join(HERE, "examples",
                           "avatar-museum-sparky.json"),
              encoding="utf-8") as fh:
        return json.load(fh)


def pasted():
    cfg = example()
    cfg["portal"]["human_escalation"]["min_threshold"] = 0.40
    cfg["core"]["generation_depth_cap"] = 0
    cfg["core"].pop("recreate_enabled", None)
    cfg["core"]["ellipse"]["weights_past_present_future"] = \
        [0.37, 0.46, 0.07]
    cfg["core"]["ellipse"].pop("ellipse_total", None)
    return cfg


def test_example_valid_but_not_performance_ready():
    r = A.validate_avatar_config(example())
    assert r["valid"] and r["errors"] == []
    # story packs pending -> draft only, must not perform
    assert r["performance_ready"] is False
    assert r["derived"]["ellipse_weights_sum"] == 0.9


def test_approved_packs_make_performance_ready():
    cfg = example()
    for pack in cfg["culture"]["story_packs"].values():
        pack.update(status="approved", version="1.0.0")
    r = A.validate_avatar_config(cfg)
    assert r["valid"] and r["performance_ready"] is True


def test_pasted_draft_flags_three_issues():
    r = A.validate_avatar_config(pasted())
    assert r["valid"]          # 0.90 sum is canonical, not error
    text = " ".join(r["warnings"])
    assert "below the forming/spawn floor" in text   # 0.40
    assert "disables self-recreation" in text        # cap 0
    assert "equal thirds" in text                    # lock vs
    #                                                snapshot


def test_weights_renormalized_to_one_is_error():
    cfg = example()
    cfg["core"]["ellipse"]["weights_past_present_future"] = \
        [0.411, 0.511, 0.078]          # pasted / 0.9 -> sum 1.0
    r = A.validate_avatar_config(cfg)
    assert not r["valid"]
    assert any("not ellipse_total" in e for e in r["errors"])


def test_generation_cap_zero_contradicts_recreate():
    cfg = example()
    cfg["core"]["generation_depth_cap"] = 0   # recreate stays True
    r = A.validate_avatar_config(cfg)
    assert not r["valid"]


def test_governance_hard_rules():
    for mutate in (
            lambda c: c["culture"].update(
                authority_approval_required=False),
            lambda c: c["governance"].update(
                public_performance_requires_human_approval=False),
            lambda c: c["portal"]["human_escalation"].update(
                on_below_threshold="guess"),
            lambda c: c["governance"]["audit_ledger"].update(
                required_fields=["performance_id"])):
        cfg = copy.deepcopy(example())
        mutate(cfg)
        assert not A.validate_avatar_config(cfg)["valid"]


def test_schema_file_is_valid_json():
    with open(os.path.join(HERE, "examples",
                           "avatar-config.schema.json"),
              encoding="utf-8") as fh:
        schema = json.load(fh)
    assert schema["title"].startswith("Universal Avatar Frame")

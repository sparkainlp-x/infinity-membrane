# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from audit_card import wilson, totals, ABLATION_V27
def test_totals_87_108(): assert totals() == (87,108)
def test_wilson_87_108():
    p,lo,hi = wilson(87,108)
    assert abs(p-0.8056)<1e-3 and abs(lo-0.7210)<1e-3 and abs(hi-0.8692)<1e-3
def test_foreign_gain_zero_aligned_near_ceiling():
    assert ABLATION_V27["sqrt_misaligned"]["gain"] == 0.0
    assert ABLATION_V27["sqrt_aligned"]["gain"] > 3.4
def test_net_is_kept_minus_lost():
    for v in ABLATION_V27.values():
        assert abs(v["net"]-(v["kept"]-v["lost"])) < 2e-3

def test_table_format_integrity_vs_json():
    # Every ABLATION_V27 value must match results_v2.7.0.json rounded 4dp,
    # net=kept-lost, and formatted with leading zero (PDF extraction safety).
    import json, pathlib
    d=json.loads((pathlib.Path(__file__).parent/"results_v2.7.0.json").read_text())
    for k,v in ABLATION_V27.items():
        j=d["means_by_mode"][k]
        for f,jf in [("kept","kept_path"),("lost","lost_path"),("net","net_path"),("gain","gain")]:
            assert abs(v[f]-round(j[jf],4))<5e-5,(k,f,v[f],j[jf])
            assert not f"{v[f]:.4f}".startswith(".")
        assert abs(v["net"]-(v["kept"]-v["lost"]))<2e-4

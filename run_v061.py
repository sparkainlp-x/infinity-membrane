# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, numpy as np
from collision import collide

def mean(seeds, **kw):
    rs = [collide(s, strong=True, **kw) for s in seeds]
    return {k: float(np.mean([r[k] for r in rs])) for k in rs[0]}

out = {}
for label, base in [("primary", 6510000), ("robustness", 6520000)]:
    seeds = [base + i for i in range(96)]
    arms = {
        "gated": mean(seeds, mode="gated"),
        "open": mean(seeds, mode="open"),
        "none": mean(seeds, mode="none"),
        "gated_b4": mean(seeds, mode="gated", b=4),
        "gated_b8": mean(seeds, mode="gated", b=8),
        "open_E05": mean(seeds, mode="open", energy=0.5),
        "open_E30": mean(seeds, mode="open", energy=3.0),
        "gated_E05": mean(seeds, mode="gated", energy=0.5),
        "gated_E30": mean(seeds, mode="gated", energy=3.0),
        "project": mean(seeds, mode="gated", project=True),
        "observer": mean(seeds, mode="gated", observer=True),
    }
    h = {}
    h["H1"] = arms["gated"]["cryst"] - arms["open"]["cryst"]
    h["H2"] = arms["gated"]["cryst"] - arms["none"]["cryst"]
    h["H3"] = arms["gated_b4"]["cryst"] - arms["gated"]["cryst"]
    h["H4"] = [arms["gated_E05"]["deposited"], arms["gated"]["deposited"], arms["gated_E30"]["deposited"]]
    h["H5"] = arms["open_E30"]["cryst"] - arms["open_E05"]["cryst"]
    h["H6"] = 1 - arms["project"]["sym_err"] / max(arms["gated"]["sym_err"], 1e-12)
    h["H7"] = arms["gated_b4"]["scattering"] - arms["gated"]["scattering"]
    h["H8"] = arms["gated"]["cryst"] - arms["gated"]["cryst_post"]
    h["H9"] = abs(arms["observer"]["cryst"] - arms["gated"]["cryst"])
    verdicts = {
        "H1": h["H1"] >= 0.020, "H2": h["H2"] >= -0.005,
        "H3": h["H3"] >= 0.005,
        "H4": h["H4"][0] < h["H4"][1] < h["H4"][2],
        "H5": h["H5"] <= -0.010, "H6": h["H6"] >= 0.30,
        "H7": h["H7"] >= 0.020, "H8": h["H8"] >= 0.020,
        "H9": h["H9"] == 0.0}
    out[label] = {"arms": arms, "hypotheses": h, "verdicts": verdicts}
    print(label, json.dumps({"h": h, "v": verdicts}, indent=1))
both = {k: out["primary"]["verdicts"][k] and out["robustness"]["verdicts"][k]
        for k in out["primary"]["verdicts"]}
out["both_pass"] = both
out["score"] = f"{sum(both.values())}/9"
print("SCORE", out["score"], both)
json.dump(out, open("results_v0.6.1.json", "w"), indent=1)

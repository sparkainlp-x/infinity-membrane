# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.9.0 crystal symmetry, frozen prereg, fresh seeds."""
import json
import numpy as np
from crystal_symmetry import arm, run, validate_claim

SETS = {"A": [9910000 + i for i in range(96)],
        "B": [9920000 + i for i in range(96)]}
ARMS = {
    "sym_noproj": dict(symmetric=True),
    "sym_C6proj": dict(symmetric=True, projection=True, proj_order=6),
    "sym_C3proj": dict(symmetric=True, projection=True, proj_order=3),
    "sym_C2proj": dict(symmetric=True, projection=True, proj_order=2),
    "asym_noproj": dict(),
    "asym_C6proj": dict(projection=True, proj_order=6),
    "hex": dict(layout="hex"), "square": dict(layout="square"),
    "ringC3": dict(order=3), "random12": dict(layout="random"),
    "aligned": dict(shell="aligned"),
    "misaligned": dict(shell="misaligned"),
    "left": dict(shell="left"), "right": dict(shell="right"),
    "gated_sym_C6": dict(symmetric=True, projection=True,
                         proj_order=6, gated=True),
    "open_sym_C6": dict(symmetric=True, projection=True, proj_order=6),
}


def main():
    out = {}
    for name, seeds in SETS.items():
        r = {k: arm(seeds, **kw) for k, kw in ARMS.items()}
        c = lambda k: r[k]["corr"]
        # H9 observer
        seen = []
        base = run(seeds[0], symmetric=True, projection=True)
        obs = run(seeds[0], symmetric=True, projection=True,
                  observer_hook=lambda v: seen.append(v.copy()))
        diff = abs(base["corr"] - obs["corr"])
        raised = False
        try:
            v = np.zeros(2); v.flags.writeable = False; v[0] = 1
        except ValueError:
            raised = True
        h = {
            "H1": c("sym_C6proj") > c("sym_noproj") + 0.02,
            "H2": c("asym_C6proj") < c("asym_noproj") - 0.02,
            "H3": c("sym_C6proj") >= c("sym_C3proj") >= c("sym_C2proj"),
            "H4": c("hex") >= c("square") - 0.01,
            "H5": c("ringC3") > c("random12") + 0.02,
            "H6": c("aligned") > c("misaligned") + 0.01,
            "H7": abs(c("left") - c("right")) < 0.01,
            "H8": c("gated_sym_C6") >= c("open_sym_C6") - 0.01,
            "H9": diff == 0.0 and raised and len(seen) == 1,
            "H10": (validate_claim({})[0]
                    and not validate_claim({"healing": True})[0]
                    and not validate_claim({"energy_claim": True})[0]
                    and not validate_claim(
                        {"crystal_signal_source": True})[0]
                    and not validate_claim(
                        {"stimulation_current_ma": 1})[0]),
        }
        out[name] = {"arms": r, "hypotheses": h,
                     "pass": sum(h.values()), "observer_diff": diff}
        print(name, out[name]["pass"], "/10",
              {k: round(v["corr"], 3) for k, v in r.items()})
        print(" ", h)
    json.dump(out, open("results_v0.9.0.json", "w"), indent=1)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Execute frozen prereg v0.2.0. Classical toy only.

Fresh paired seeds disjoint from v0.1.0 (1410000s/1420000s) and
pilot (990000s). Bars frozen in prereg_v0.2.0.md before any arm ran.
"""
import json
import numpy as np
import infinity as I

SPLITS = {"primary": list(range(2410000, 2410096)),
          "robustness": list(range(2420000, 2420096))}
V02 = dict(I.V02_CANONICAL)
ARMS = {
    "v02": V02,
    "v01": dict(I.V01_CANONICAL),
    "portals010": {**V02, "portals": 0.10},
    "portal_open030": {**V02, "portal_mode": "open"},
    "ellipse_rotating": {**V02, "ellipse": "rotating"},
    "membranes4": {**V02, "membranes": 4},
    "calib06": {**V02, "calib": 0.6},
    "cap12": {**V02, "bmax": 12},
}


def main():
    res = {}
    for split, seeds in SPLITS.items():
        res[split] = {}
        for name, kw in ARMS.items():
            r = I.arm(seeds, **kw)
            cap = kw.get("bmax", 12)
            r["cap_rate"] = float(np.mean(
                [1.0 if s == cap - 4 else 0.0
                 for s in r["spawns_per_seed"]]))
            # paired per-seed deltas vs v02 (same seed list)
            res[split][name] = r
            print(split, name, round(r["crystallized"], 4),
                  "sym", round(r["symmetry_error"], 4),
                  "bub", r["bubbles_final"], "gen",
                  round(r["max_generation"], 3),
                  "cap_rate", round(r["cap_rate"], 3), flush=True)
    # H8 observer exact-zero at v0.2 settings
    plain = I.run(2410000, return_state=True, **V02)
    seen = []
    obs = I.run(2410000, observer=True,
                observer_hook=lambda t, v: seen.append(
                    v.flags.writeable),
                return_state=True, **V02)
    obs_diff = float(np.max(np.abs(plain["x"] - obs["x"])))
    print("observer_diff", obs_diff, "hook_calls", len(seen),
          "any_writeable", any(seen))

    def d(split, a, b, k="crystallized"):
        return res[split][a][k] - res[split][b][k]

    def paired_sd(split, a, b):
        x = np.array(res[split][a]["cryst_per_seed"])
        y = np.array(res[split][b]["cryst_per_seed"])
        return float(np.std(x - y, ddof=1))

    H = {}
    for s in SPLITS:
        H[s] = {
            "H1_v02_vs_v01": d(s, "v02", "v01"),
            "H2_portal_density": d(s, "v02", "portals010"),
            "H3_gating_at_030": d(s, "v02", "portal_open030"),
            "H4_fixed_vs_rotating": d(s, "v02", "ellipse_rotating"),
            "H5_membranes2_vs_4": d(s, "v02", "membranes4"),
            "H6_sym_reduction_frac": 1 - res[s]["v02"]["symmetry_error"]
            / res[s]["calib06"]["symmetry_error"],
            "H6_cryst_delta": d(s, "v02", "calib06"),
            "H7_gen_cap24_vs_12": d(s, "v02", "cap12",
                                     "max_generation"),
            "H7_cryst_delta": d(s, "v02", "cap12"),
            "H7_bubbles_cap24": res[s]["v02"]["bubbles_final"],
            "H7_bubbles_cap12": res[s]["cap12"]["bubbles_final"],
            "paired_sd_H1": paired_sd(s, "v02", "v01"),
        }
    bars = {
        "H1_v02_vs_v01": lambda v: v >= 0.030,
        "H2_portal_density": lambda v: v >= 0.020,
        "H3_gating_at_030": lambda v: v >= 0.020,
        "H4_fixed_vs_rotating": lambda v: v >= -0.005,
        "H5_membranes2_vs_4": lambda v: v >= 0.005,
        "H6_sym_reduction_frac": lambda v: v >= 0.35,
        "H7_gen_cap24_vs_12": lambda v: v >= 0.50,
    }
    verdict = {}
    for k, bar in bars.items():
        ok = all(bar(H[s][k]) for s in SPLITS)
        if k == "H6_sym_reduction_frac":
            ok = ok and all(H[s]["H6_cryst_delta"] >= -0.005
                            for s in SPLITS)
        verdict[k] = bool(ok)
    verdict["H8_observer"] = bool(obs_diff == 0.0
                                  and len(seen) == I.STEPS
                                  and not any(seen))
    n_pass = sum(verdict.values())
    print(json.dumps({"H": H, "verdict": verdict,
                      "pass": f"{n_pass}/{len(verdict)}"}, indent=1))
    out = {"prereg": "v0.2.0", "splits": res, "H": H,
           "verdict": verdict, "pass": f"{n_pass}/{len(verdict)}",
           "observer_diff": obs_diff,
           "v02_canonical": V02,
           "note": "Classical toy only; FAILs kept. v0.1.0 FAILs "
                   "H4 rotation and H8 duplication remain in record."}
    with open("results_v0.2.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    lines = ["# Infinity Membrane v0.2.0 — results",
             "",
             "Classical toy only. FAILs kept, bars frozen in "
             "`prereg_v0.2.0.md` before any v0.2.0 arm ran. Fresh "
             "paired seeds primary 2410000–2410095, robustness "
             "2420000–2420095 (n=96+96), disjoint from v0.1.0 and "
             "pilot seeds. v0.1.0 FAILs (H4 rotation, H8 "
             "duplication) remain in the record.",
             f"\n**Score: {n_pass}/{len(verdict)}**\n",
             "| Hypothesis | Bar | Primary | Robustness | Verdict |",
             "|---|---|---|---|---|",
             f"| H1 v02 − v01 cryst | >= +0.030 | "
             f"{H['primary']['H1_v02_vs_v01']:+.4f} | "
             f"{H['robustness']['H1_v02_vs_v01']:+.4f} | "
             f"{'PASS' if verdict['H1_v02_vs_v01'] else 'FAIL'} |",
             f"| H2 portals 0.30 − 0.10 gated | >= +0.020 | "
             f"{H['primary']['H2_portal_density']:+.4f} | "
             f"{H['robustness']['H2_portal_density']:+.4f} | "
             f"{'PASS' if verdict['H2_portal_density'] else 'FAIL'} |",
             f"| H3 gated − open at 0.30 | >= +0.020 | "
             f"{H['primary']['H3_gating_at_030']:+.4f} | "
             f"{H['robustness']['H3_gating_at_030']:+.4f} | "
             f"{'PASS' if verdict['H3_gating_at_030'] else 'FAIL'} |",
             f"| H4 fixed − rotating | >= −0.005 | "
             f"{H['primary']['H4_fixed_vs_rotating']:+.4f} | "
             f"{H['robustness']['H4_fixed_vs_rotating']:+.4f} | "
             f"{'PASS' if verdict['H4_fixed_vs_rotating'] else 'FAIL'} |",
             f"| H5 membranes 2 − 4 | >= +0.005 | "
             f"{H['primary']['H5_membranes2_vs_4']:+.4f} | "
             f"{H['robustness']['H5_membranes2_vs_4']:+.4f} | "
             f"{'PASS' if verdict['H5_membranes2_vs_4'] else 'FAIL'} |",
             f"| H6 calib 3.0 sym reduction vs 0.6 | >= 35% and "
             f"cryst >= −0.005 | "
             f"{H['primary']['H6_sym_reduction_frac']:+.4f} "
             f"(cryst {H['primary']['H6_cryst_delta']:+.4f}) | "
             f"{H['robustness']['H6_sym_reduction_frac']:+.4f} "
             f"(cryst {H['robustness']['H6_cryst_delta']:+.4f}) | "
             f"{'PASS' if verdict['H6_sym_reduction_frac'] else 'FAIL'} |",
             f"| H7 cap24 − cap12 mean generation | >= +0.50 | "
             f"{H['primary']['H7_gen_cap24_vs_12']:+.4f} "
             f"(cryst {H['primary']['H7_cryst_delta']:+.4f}) | "
             f"{H['robustness']['H7_gen_cap24_vs_12']:+.4f} "
             f"(cryst {H['robustness']['H7_cryst_delta']:+.4f}) | "
             f"{'PASS' if verdict['H7_gen_cap24_vs_12'] else 'FAIL'} |",
             f"| H8 observer | diff == 0.0 exact | diff {obs_diff} "
             f"| — | {'PASS' if verdict['H8_observer'] else 'FAIL'} |",
             "", "## Arms (mean crystallized / symmetry error / "
             "bubbles / mean max generation)", "",
             "| Arm | Primary cryst | Robustness cryst | Primary sym "
             "| Robustness sym | Bubbles | Gen (prim/rob) |",
             "|---|---|---|---|---|---|---|"]
    for name in ARMS:
        p, r = res["primary"][name], res["robustness"][name]
        lines.append(
            f"| {name} | {p['crystallized']:.4f} | "
            f"{r['crystallized']:.4f} | {p['symmetry_error']:.4f} | "
            f"{r['symmetry_error']:.4f} | {p['bubbles_final']:.1f} | "
            f"{p['max_generation']:.3f}/{r['max_generation']:.3f} |")
    lines += ["",
              "Game-default decision (frozen in prereg): "
              + ("H1 passed — defaults moved to v0.2.0 candidate."
                 if verdict["H1_v02_vs_v01"] else
                 "H1 failed — defaults stay at v0.1.0.")]
    with open("results_v0.2.0.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

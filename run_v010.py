# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Execute frozen prereg v0.1.0. Classical toy only."""
import json
import numpy as np
import infinity as I

SPLITS = {"primary": list(range(1410000, 1410096)),
          "robustness": list(range(1420000, 1420096))}
ARMS = {
    "full": {}, "portal_none": {"portal_mode": "none"},
    "portal_open": {"portal_mode": "open"},
    "ellipse_present": {"ellipse": "present"},
    "ellipse_fixed": {"ellipse": "fixed"},
    "calib0": {"calib": 0.0},
    "alpha1_f05": {"f": 0.05}, "alpha0_f05": {"f": 0.05, "alpha": 0.0},
    "no_recreate": {"recreate": False},
    "membranes2": {"membranes": 2}, "membranes8": {"membranes": 8},
    "bubbles1": {"bubbles": 1},
}


def main():
    res = {}
    for split, seeds in SPLITS.items():
        res[split] = {}
        for name, kw in ARMS.items():
            r = I.arm(seeds, **kw)
            r["cap_rate"] = float(np.mean(
                [1.0 if s == 8 or (name == "bubbles1" and s == 11)
                 else 0.0 for s in r["spawns_per_seed"]]))
            res[split][name] = r
            print(split, name, round(r["crystallized"], 4),
                  "sym", round(r["symmetry_error"], 4),
                  "bub", r["bubbles_final"], "gen",
                  round(r["max_generation"], 3), flush=True)
    # H10 observer exact-zero
    plain = I.run(1410000, return_state=True)
    seen = []
    obs = I.run(1410000, observer=True,
                observer_hook=lambda t, v: seen.append(v.copy()),
                return_state=True)
    obs_diff = float(np.max(np.abs(plain["x"] - obs["x"])))
    print("observer_diff", obs_diff, "hook_calls", len(seen))

    def d(split, a, b, k="crystallized"):
        return res[split][a][k] - res[split][b][k]

    H = {}
    for s in SPLITS:
        H[s] = {
            "H1_portals_help": d(s, "full", "portal_none"),
            "H2_gating": d(s, "full", "portal_open"),
            "H3_ellipse_alloc": d(s, "full", "ellipse_present"),
            "H4_rotation": d(s, "full", "ellipse_fixed"),
            "H5_sym_reduction_frac": 1 - res[s]["full"]["symmetry_error"]
            / res[s]["calib0"]["symmetry_error"],
            "H5_cryst_delta": d(s, "full", "calib0"),
            "H6_alpha_scarce": d(s, "alpha1_f05", "alpha0_f05"),
            "H7_cap_rate": res[s]["full"]["cap_rate"],
            "H7_mean_gen": res[s]["full"]["max_generation"],
            "H7_control_spawns": res[s]["no_recreate"]["spawns"],
            "H8_duplication": d(s, "membranes8", "membranes2"),
            "H9_one_bubble_gen": res[s]["bubbles1"]["max_generation"],
        }
    bars = {
        "H1_portals_help": lambda v: v >= 0.020,
        "H2_gating": lambda v: v >= 0.020,
        "H3_ellipse_alloc": lambda v: v >= 0.030,
        "H4_rotation": lambda v: v >= 0.010,
        "H5_sym_reduction_frac": lambda v: v >= 0.30,
        "H6_alpha_scarce": lambda v: v >= 0.008,
        "H7_cap_rate": lambda v: v >= 0.95,
        "H8_duplication": lambda v: v >= 0.010,
        "H9_one_bubble_gen": lambda v: v >= 2.5,
    }
    verdict = {}
    for k, bar in bars.items():
        ok = all(bar(H[s][k]) for s in SPLITS)
        if k == "H5_sym_reduction_frac":
            ok = ok and all(H[s]["H5_cryst_delta"] >= -0.010
                            for s in SPLITS)
        if k == "H7_cap_rate":
            ok = ok and all(H[s]["H7_mean_gen"] >= 1.5
                            and H[s]["H7_control_spawns"] == 0
                            for s in SPLITS)
        verdict[k] = bool(ok)
    verdict["H10_observer"] = bool(obs_diff == 0.0)
    n_pass = sum(verdict.values())
    print(json.dumps({"H": H, "verdict": verdict,
                      "pass": f"{n_pass}/{len(verdict)}"}, indent=1))
    out = {"prereg": "v0.1.0", "splits": res, "H": H,
           "verdict": verdict, "pass": f"{n_pass}/{len(verdict)}",
           "observer_diff": obs_diff,
           "note": "Classical toy only; FAILs kept."}
    with open("results_v0.1.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    lines = ["# Infinity Membrane v0.1.0 — results",
             "",
             "Classical toy only. FAILs kept, bars frozen in "
             "`prereg_v0.1.0.md`.",
             f"\n**Score: {n_pass}/{len(verdict)}**\n",
             "| Hypothesis | Primary | Robustness | Verdict |",
             "|---|---|---|---|"]
    for k in bars:
        lines.append(f"| {k} | {H['primary'][k]:+.4f} | "
                     f"{H['robustness'][k]:+.4f} | "
                     f"{'PASS' if verdict[k] else 'FAIL'} |")
    lines.append(f"| H10_observer | diff {obs_diff} | — | "
                 f"{'PASS' if verdict['H10_observer'] else 'FAIL'} |")
    lines += ["", "## Arms (mean crystallized)", "",
              "| Arm | Primary | Robustness |", "|---|---|---|"]
    for name in ARMS:
        lines.append(f"| {name} | {res['primary'][name]['crystallized']:.4f} "
                     f"| {res['robustness'][name]['crystallized']:.4f} |")
    with open("results_v0.1.0.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

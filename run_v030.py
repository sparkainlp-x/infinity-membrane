# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Execute frozen prereg v0.3.0 (audit adjudication). Classical toy.

Fresh paired seeds disjoint from v0.1.0/v0.2.0/pilot. Bars frozen in
prereg_v0.3.0.md before any v0.3.0 arm ran. Audit-original thresholds
(G4 0.25 / G5 0.15 / G8 0.20) reported alongside, not scored.
"""
import json
import numpy as np
import infinity as I

SPLITS = {"primary": list(range(3410000, 3410096)),
          "robustness": list(range(3420000, 3420096))}
V03 = dict(I.V03_CANONICAL)
ARMS = {
    "canon": V03,
    "portal_none": {**V03, "portal_mode": "none"},
    "calib05": {**V03, "calib": 0.5},
    "cap48": {**V03, "bmax": 48},
    "ellipse_rotating": {**V03, "ellipse": "rotating"},
    "ellipse_scrambled": {**V03, "ellipse": "scrambled"},
    "cull": {**V03, "steps": 55, "cull_at": 40, "cull_frac": 0.5},
    "long55": {**V03, "steps": 55},
    "alpha0": {**V03, "alpha": 0.0},
}


def main():
    res = {}
    for split, seeds in SPLITS.items():
        res[split] = {}
        for name, kw in ARMS.items():
            r = I.arm(seeds, **kw)
            res[split][name] = r
            print(split, name, round(r["crystallized"], 4),
                  "D", round(r["D_final"], 4),
                  "inh", round(r["inheritance_delta"], 4),
                  "sym", round(r["symmetry_error"], 4),
                  "bub", r["bubbles_final"], "gen",
                  round(r["max_generation"], 3), flush=True)
    plain = I.run(3410000, return_state=True, **V03)
    seen = []
    obs = I.run(3410000, observer=True,
                observer_hook=lambda t, v: seen.append(
                    v.flags.writeable),
                return_state=True, **V03)
    obs_diff = float(np.max(np.abs(plain["x"] - obs["x"])))
    print("observer_diff", obs_diff, "hook_calls", len(seen),
          "any_writeable", any(seen))

    def d(split, a, b, k="crystallized"):
        return res[split][a][k] - res[split][b][k]

    H = {}
    for s in SPLITS:
        H[s] = {
            "H1_canon_cryst": res[s]["canon"]["crystallized"],
            "H2_D_final": res[s]["canon"]["D_final"],
            "H3_inheritance_delta":
                res[s]["canon"]["inheritance_delta"],
            "H4_portal_causality": d(s, "canon", "portal_none"),
            "H5_calib_cryst": d(s, "canon", "calib05"),
            "H5_sym_reduction_frac": 1 - res[s]["canon"][
                "symmetry_error"] / res[s]["calib05"]["symmetry_error"],
            "H6_cull_recovery": res[s]["cull"]["crystallized"],
            "H6_cull_vs_long55": d(s, "cull", "long55"),
            "H7_scaling_abs": abs(d(s, "canon", "cap48")),
            "H8_null_separation": d(s, "ellipse_rotating",
                                    "ellipse_scrambled"),
            "alpha_context": d(s, "canon", "alpha0"),
            "portal_none_cryst": res[s]["portal_none"]["crystallized"],
            "scrambled_cryst":
                res[s]["ellipse_scrambled"]["crystallized"],
            "rotating_cryst": res[s]["ellipse_rotating"]["crystallized"],
            "cap48_cryst": res[s]["cap48"]["crystallized"],
            "cull_bubbles": res[s]["cull"]["bubbles_final"],
        }
    bars = {
        "H1_canon_cryst": lambda v: v >= 0.85,
        "H2_D_final": lambda v: v >= 0.80,
        "H3_inheritance_delta": lambda v: v > 0,
        "H4_portal_causality": lambda v: v >= 0.030,
        "H5_calib_cryst": lambda v: v >= 0.010,
        "H6_cull_recovery": lambda v: v >= 0.80,
        "H7_scaling_abs": lambda v: v <= 0.06,
        "H8_null_separation": lambda v: v >= 0.003,
    }
    verdict = {}
    for k, bar in bars.items():
        ok = all(bar(H[s][k]) for s in SPLITS)
        if k == "H5_calib_cryst":
            ok = ok and all(H[s]["H5_sym_reduction_frac"] >= 0.35
                            for s in SPLITS)
        verdict[k] = bool(ok)
    verdict["H9_observer"] = bool(obs_diff == 0.0
                                  and len(seen) == I.STEPS
                                  and not any(seen))
    n_pass = sum(verdict.values())
    print(json.dumps({"H": H, "verdict": verdict,
                      "pass": f"{n_pass}/{len(verdict)}"}, indent=1))
    out = {"prereg": "v0.3.0", "splits": res, "H": H,
           "verdict": verdict, "pass": f"{n_pass}/{len(verdict)}",
           "observer_diff": obs_diff, "v03_canonical": V03,
           "audit_original_thresholds_reported_not_scored":
               {"G4_portal_0.25": {s: H[s]["H4_portal_causality"]
                                   for s in SPLITS},
                "G5_calib_0.15": {s: H[s]["H5_calib_cryst"]
                                  for s in SPLITS},
                "G8_null_0.20": {s: H[s]["H8_null_separation"]
                                 for s in SPLITS}},
           "note": "Classical toy only; FAILs kept. Audit HTML was a "
                   "different binary model with confounded nulls; "
                   "controls ported matched, thresholds adjudicated "
                   "in prereg_v0.3.0.md. v0.1.0 FAILs H4/H8 remain."}
    with open("results_v0.3.0.json", "w") as fh:
        json.dump(out, fh, indent=1)

    def row(label, bar, key, fmt="{:+.4f}", extra=""):
        return (f"| {label} | {bar} | {fmt.format(H['primary'][key])}"
                f"{extra} | {fmt.format(H['robustness'][key])} | "
                f"{'PASS' if verdict[key] else 'FAIL'} |")

    lines = ["# Infinity Membrane v0.3.0 — results (audit adjudication)",
             "",
             "Classical toy only. FAILs kept, bars frozen in "
             "`prereg_v0.3.0.md` before any v0.3.0 arm ran. Fresh "
             "paired seeds primary 3410000–3410095, robustness "
             "3420000–3420095 (n=96+96), disjoint from v0.1.0, "
             "v0.2.0 and pilot seeds. The uploaded audit HTML was a "
             "different binary model with confounded nulls (scrambled "
             "also raised noise and cut calibration; D had alpha "
             "baked in); its controls were ported matched into the "
             "Python model and its ungrounded thresholds (G4 0.25, "
             "G5 0.15, G8 0.20) are reported below, not scored. "
             "v0.1.0 FAILs (H4 rotation, H8 duplication) remain.",
             f"\n**Score: {n_pass}/{len(verdict)}**\n",
             "| Hypothesis | Bar | Primary | Robustness | Verdict |",
             "|---|---|---|---|---|",
             row("H1 canon cryst [G1]", ">= 0.85", "H1_canon_cryst",
                 "{:.4f}"),
             row("H2 D_final [G2, saturated]", ">= 0.80", "H2_D_final",
                 "{:.4f}"),
             row("H3 inheritance delta [G3]", "> 0",
                 "H3_inheritance_delta"),
             row("H4 canon − portal_none", ">= +0.030",
                 "H4_portal_causality"),
             row("H5 canon − calib05 (+sym red.)",
                 ">= +0.010 and sym >= 35%", "H5_calib_cryst"),
             row("H6 cull recovery 15 steps [G6]", ">= 0.80",
                 "H6_cull_recovery", "{:.4f}"),
             row("H7 |canon − cap48| [G7]", "<= 0.06",
                 "H7_scaling_abs", "{:.4f}"),
             row("H8 rotating − scrambled (matched null)",
                 ">= +0.003", "H8_null_separation"),
             f"| H9 observer | diff == 0.0 exact | diff {obs_diff} "
             f"| — | {'PASS' if verdict['H9_observer'] else 'FAIL'} |",
             "",
             f"H5 symmetry reduction: "
             f"{H['primary']['H5_sym_reduction_frac']:.1%} / "
             f"{H['robustness']['H5_sym_reduction_frac']:.1%}. "
             f"Cull vs no-cull 55-step: "
             f"{H['primary']['H6_cull_vs_long55']:+.4f} / "
             f"{H['robustness']['H6_cull_vs_long55']:+.4f}, bubbles "
             f"regrown to {H['primary']['cull_bubbles']:.1f}. "
             f"Alpha context (unscored, canon − alpha0): "
             f"{H['primary']['alpha_context']:+.4f} / "
             f"{H['robustness']['alpha_context']:+.4f}.",
             "",
             "Against the audit's original ungrounded thresholds "
             "(reported, not scored): "
             f"G4 portal {H['primary']['H4_portal_causality']:+.4f} "
             f"vs 0.25; G5 calib {H['primary']['H5_calib_cryst']:+.4f} "
             f"vs 0.15; G8 null {H['primary']['H8_null_separation']:+.4f} "
             "vs 0.20 (primary; robustness in JSON).",
             "", "## Arms (mean crystallized)", "",
             "| Arm | Primary | Robustness | Bubbles (prim) |",
             "|---|---|---|---|"]
    for name in ARMS:
        p, r = res["primary"][name], res["robustness"][name]
        lines.append(f"| {name} | {p['crystallized']:.4f} | "
                     f"{r['crystallized']:.4f} | "
                     f"{p['bubbles_final']:.1f} |")
    lines += ["", "Game defaults unchanged (canonical dynamics "
              "unchanged); game gains scrambled option + cull button."]
    with open("results_v0.3.0.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Execute frozen prereg v0.4.0 (Checks 8/9 adjudication).

Classical toy only; no entanglement/nature claim. Three arms
(uncoupled/open/gated), same fresh seeds n=96+96, bars frozen in
prereg_v0.4.0.md before any v0.4.0 arm ran. Paste-original bars
(PT 1e-3, S_wave > 2) reported unscored with reasons in prereg.
v0.3.0 FAILs remain in the record, not re-scored here.
"""
import json
import numpy as np
import checks_8_9 as C
import infinity as I

SPLITS = {"primary": list(range(4410000, 4410096)),
          "robustness": list(range(4420000, 4420096))}


def main():
    res = {}
    for split, seeds in SPLITS.items():
        res[split] = {}
        for arm_name in C.ARMS:
            runs = [C.analyze_run(s, arm_name) for s in seeds]
            pairs = [p for r in runs for p in r["phi_pairs"]]
            agg = {k: float(np.mean([r[k] for r in runs]))
                   for k in ("crystallized", "symmetry_error",
                             "pt_residual", "residual_mi",
                             "visibility", "bubbles_final")}
            agg["chsh_proper_S"] = C.chsh_proper(pairs)
            agg["wave_correlator_S_paste_unscored"] = \
                C.wave_correlator_paste(pairs)
            agg["per_seed"] = [{k: r[k] for k in (
                "crystallized", "pt_residual", "residual_mi",
                "visibility")} for r in runs]
            res[split][arm_name] = agg
            print(split, arm_name,
                  "cryst", round(agg["crystallized"], 4),
                  "PT", round(agg["pt_residual"], 4),
                  "MI", round(agg["residual_mi"], 4),
                  "V", round(agg["visibility"], 4),
                  "S", round(agg["chsh_proper_S"], 4),
                  "S_wave", round(
                      agg["wave_correlator_S_paste_unscored"], 4),
                  flush=True)
    # observer exact-zero in protocol (seed 4410000, gated)
    kw = {k: v for k, v in C.V04_PROTOCOL.items()
          if k != "portal_mode"}
    plain = I.run(4410000, portal_mode="gated",
                  return_state=True, **kw)
    seen = []
    obs = I.run(4410000, portal_mode="gated", observer=True,
                observer_hook=lambda t, v: seen.append(
                    v.flags.writeable),
                return_state=True, **kw)
    obs_diff = float(np.max(np.abs(plain["x"] - obs["x"])))
    print("observer_diff", obs_diff, "hook_calls", len(seen))

    H = {}
    for s in SPLITS:
        g, o, u = (res[s]["gated"], res[s]["open"],
                   res[s]["uncoupled"])
        d_mi = np.array([a["residual_mi"] - b["residual_mi"]
                         for a, b in zip(g["per_seed"],
                                         u["per_seed"])])
        H[s] = {
            "H1_gated_cryst": g["crystallized"],
            "H2_pt_gated": g["pt_residual"],
            "H2_pt_open": o["pt_residual"],
            "H2_pt_uncoupled": u["pt_residual"],
            "H3_mi_gated_minus_uncoupled": float(d_mi.mean()),
            "H3_mi_paired_se": float(
                d_mi.std(ddof=1) / np.sqrt(len(d_mi))),
            "H3_mi_gated": g["residual_mi"],
            "H3_mi_uncoupled": u["residual_mi"],
            "H3_mi_open": o["residual_mi"],
            "H3_mi_gated_minus_open":
                g["residual_mi"] - o["residual_mi"],
            "H4_V_gated": g["visibility"],
            "H4_V_open": o["visibility"],
            "H4_V_uncoupled": u["visibility"],
            "H5_chsh_S": {a: res[s][a]["chsh_proper_S"]
                          for a in C.ARMS},
            "H6_gated_minus_uncoupled_cryst":
                g["crystallized"] - u["crystallized"],
            "open_cryst": o["crystallized"],
            "uncoupled_cryst": u["crystallized"],
            "S_wave_unscored": {
                a: res[s][a]["wave_correlator_S_paste_unscored"]
                for a in C.ARMS},
        }
    verdict = {
        "H1_gated_cryst": all(H[s]["H1_gated_cryst"] >= 0.85
                              for s in SPLITS),
        "H2_pt": all(H[s]["H2_pt_gated"] <= 0.10
                     and H[s]["H2_pt_gated"] < H[s]["H2_pt_open"]
                     for s in SPLITS),
        "H3_mi": all(H[s]["H3_mi_gated_minus_uncoupled"] >= 0.010
                     and H[s]["H3_mi_gated_minus_uncoupled"]
                     > 3 * H[s]["H3_mi_paired_se"] for s in SPLITS),
        "H4_visibility": all(
            H[s]["H4_V_gated"] >= 0.707
            and H[s]["H4_V_gated"] > H[s]["H4_V_open"] + 0.10
            for s in SPLITS),
        "H5_chsh_ceiling": all(
            v <= 2.0 + 1e-9 for s in SPLITS
            for v in H[s]["H5_chsh_S"].values()),
        "H6_portal_causality": all(
            H[s]["H6_gated_minus_uncoupled_cryst"] >= 0.030
            for s in SPLITS),
    }
    verdict = {k: bool(v) for k, v in verdict.items()}
    n_pass = sum(verdict.values())
    print(json.dumps({"H": H, "verdict": verdict,
                      "pass": f"{n_pass}/{len(verdict)}"}, indent=1))
    out = {"prereg": "v0.4.0", "protocol": {
               k: v for k, v in C.V04_PROTOCOL.items()},
           "splits": {s: {a: {k: v for k, v in res[s][a].items()
                              if k != "per_seed"}
                          for a in C.ARMS} for s in SPLITS},
           "per_seed": {s: {a: res[s][a]["per_seed"]
                            for a in C.ARMS} for s in SPLITS},
           "H": H, "verdict": verdict,
           "pass": f"{n_pass}/{len(verdict)}",
           "observer_diff": obs_diff,
           "paste_original_bars_reported_not_scored": {
               "PT_1e-3": {s: H[s]["H2_pt_gated"] for s in SPLITS},
               "S_wave_gt_2": {s: H[s]["S_wave_unscored"]
                               for s in SPLITS}},
           "note": "Classical toy only; FAILs kept. Paste S>2 and "
                   "PT 1e-3 rejected in prereg_v0.4.0.md (cosine "
                   "correlator is not CHSH; noise floor ~0.042). "
                   "v0.3.0 FAILs H3/H8 remain, not re-scored."}
    with open("results_v0.4.0.json", "w") as fh:
        json.dump(out, fh, indent=1)

    p, r = H["primary"], H["robustness"]

    def row(label, bar, key, fmt="{:.4f}", vkey=None):
        return (f"| {label} | {bar} | {fmt.format(p[key])} | "
                f"{fmt.format(r[key])} | "
                f"{'PASS' if verdict[vkey or key] else 'FAIL'} |")

    lines = [
        "# Infinity Membrane v0.4.0 — results (Checks 8/9 adjudication)",
        "",
        "Classical toy only; no entanglement or nature claim. FAILs "
        "kept, bars frozen in `prereg_v0.4.0.md` before any v0.4.0 "
        "arm ran. Three arms (uncoupled/open/gated), same fresh "
        "paired seeds primary 4410000–4410095, robustness "
        "4420000–4420095 (n=96+96). Protocol: canonical dynamics, "
        "rotating ellipse, recreate off (fixed 4 bubbles), portals "
        "0.30. The paste's S > 2 pass criterion is backwards "
        "(cosine correlator, not CHSH; exceeds 2 for aligned "
        "classical phases) and its PT ≤ 1e-3 bar is below the "
        "σ=0.03 noise floor (≈0.042); both reported below, not "
        "scored. v0.3.0 FAILs (H3 inheritance, H8 scrambled null) "
        "remain in the record.",
        f"\n**Score: {n_pass}/{len(verdict)}**\n",
        "| Hypothesis | Bar | Primary | Robustness | Verdict |",
        "|---|---|---|---|---|",
        row("H1 gated cryst", ">= 0.85", "H1_gated_cryst"),
        f"| H2 PT residual gated (open {p['H2_pt_open']:.4f}/"
        f"{r['H2_pt_open']:.4f}) | <= 0.10 and < open | "
        f"{p['H2_pt_gated']:.4f} | {r['H2_pt_gated']:.4f} | "
        f"{'PASS' if verdict['H2_pt'] else 'FAIL'} |",
        f"| H3 MI gated − uncoupled (nats) | >= +0.010 and "
        f"> 3 paired SE | {p['H3_mi_gated_minus_uncoupled']:+.4f} "
        f"(SE {p['H3_mi_paired_se']:.4f}) | "
        f"{r['H3_mi_gated_minus_uncoupled']:+.4f} "
        f"(SE {r['H3_mi_paired_se']:.4f}) | "
        f"{'PASS' if verdict['H3_mi'] else 'FAIL'} |",
        f"| H4 visibility gated (open {p['H4_V_open']:.4f}/"
        f"{r['H4_V_open']:.4f}) | >= 0.707 and > open + 0.10 | "
        f"{p['H4_V_gated']:.4f} | {r['H4_V_gated']:.4f} | "
        f"{'PASS' if verdict['H4_visibility'] else 'FAIL'} |",
        f"| H5 proper CHSH S (all arms) | <= 2 | "
        + ", ".join(f"{a} {p['H5_chsh_S'][a]:.4f}" for a in C.ARMS)
        + " | "
        + ", ".join(f"{a} {r['H5_chsh_S'][a]:.4f}" for a in C.ARMS)
        + f" | {'PASS' if verdict['H5_chsh_ceiling'] else 'FAIL'} |",
        row("H6 gated − uncoupled cryst", ">= +0.030",
            "H6_gated_minus_uncoupled_cryst", "{:+.4f}",
            vkey="H6_portal_causality"),
        "",
        f"Arms cryst primary: gated {p['H1_gated_cryst']:.4f}, "
        f"uncoupled {p['uncoupled_cryst']:.4f}, open "
        f"{p['open_cryst']:.4f} (robustness gated "
        f"{r['H1_gated_cryst']:.4f}, uncoupled "
        f"{r['uncoupled_cryst']:.4f}, open {r['open_cryst']:.4f}). "
        f"PT uncoupled {p['H2_pt_uncoupled']:.4f}/"
        f"{r['H2_pt_uncoupled']:.4f}. MI gated "
        f"{p['H3_mi_gated']:.4f}/{r['H3_mi_gated']:.4f}, uncoupled "
        f"{p['H3_mi_uncoupled']:.4f}/{r['H3_mi_uncoupled']:.4f}, "
        f"open {p['H3_mi_open']:.4f}/{r['H3_mi_open']:.4f} nats; "
        f"gated − open MI {p['H3_mi_gated_minus_open']:+.4f}/"
        f"{r['H3_mi_gated_minus_open']:+.4f} (reported; open drag "
        f"is a common field, not the null). V uncoupled "
        f"{p['H4_V_uncoupled']:.4f}/{r['H4_V_uncoupled']:.4f} "
        f"(shared target aligns phase without coupling). "
        f"Observer diff {obs_diff} exact.",
        "",
        "Paste-original bars (reported, not scored): PT gated "
        f"{p['H2_pt_gated']:.4f}/{r['H2_pt_gated']:.4f} vs 1e-3 "
        "(below noise floor ≈0.042, unreachable at σ=0.03); "
        "S_wave primary "
        + ", ".join(f"{a} {p['S_wave_unscored'][a]:.4f}"
                    for a in C.ARMS)
        + " vs 2 (cosine correlator exceeds 2 classically when "
        "phases align; proper CHSH above does not).",
        "", "Game defaults unchanged (canonical dynamics "
        "unchanged); subtitle updated with v0.4.0 score."]
    with open("results_v0.4.0.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

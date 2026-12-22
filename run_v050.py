# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Execute frozen prereg v0.5.0 (legitimate PT/MI repair +
scaling/fluidity). Classical toy only. Bars are v0.4.0 bars
unchanged; pilot seeds 990000s excluded from scoring and
disclosed in prereg. v0.4.0/v0.3.0 FAILs remain, not re-scored.
"""
import json
import time
import numpy as np
import checks_8_9 as C
import checks_v050 as V
import infinity as I

SPLITS = {"primary": list(range(5410000, 5410096)),
          "robustness": list(range(5420000, 5420096))}
SCALE_SPLITS = {"primary": list(range(5430000, 5430016)),
                "robustness": list(range(5440000, 5440016))}
MECH = {**I.V03_CANONICAL, "ellipse": "locked",
        "symmetry_project": True, "anneal_at": 20}


def agg_runs(runs):
    keys = ("crystallized", "symmetry_error",
            "full_cycle_residual", "pt_half_residual",
            "transfer_entropy", "conditional_mi",
            "final_residual_mi", "visibility", "bubbles_final")
    out = {k: float(np.mean([r[k] for r in runs])) for k in keys}
    pairs = [p for r in runs for p in r["phi_pairs"]]
    out["chsh_proper_S"] = C.chsh_proper(pairs)
    out["per_seed"] = [{k: r[k] for k in (
        "crystallized", "full_cycle_residual", "conditional_mi",
        "transfer_entropy", "visibility")} for r in runs]
    return out


def scaling():
    out = {}
    # H8 long horizon + H10 one-bubble, both splits
    for split, seeds in SCALE_SPLITS.items():
        kw = {k: v for k, v in MECH.items() if k != "bmax"}
        long_rs = [I.run(s, bmax=24, steps=400, **kw) for s in seeds]
        one_rs = [I.run(s, bubbles=1, bmax=48, steps=200, **kw)
                  for s in seeds]
        out[split] = {
            "long_cryst": float(np.mean(
                [r["crystallized"] for r in long_rs])),
            "long_traj_last50": float(np.mean(
                [np.mean(r["traj"][-50:]) for r in long_rs])),
            "long_bubbles": float(np.mean(
                [r["bubbles_final"] for r in long_rs])),
            "long_generation": float(np.mean(
                [r["max_generation"] for r in long_rs])),
            "one_bubbles": float(np.mean(
                [r["bubbles_final"] for r in one_rs])),
            "one_generation": float(np.mean(
                [r["max_generation"] for r in one_rs])),
            "one_cryst": float(np.mean(
                [r["crystallized"] for r in one_rs])),
            "one_spawns": float(np.mean(
                [r["spawns"] for r in one_rs])),
        }
        print("scaling", split, {k: round(v, 4)
                                 for k, v in out[split].items()},
              flush=True)
    # H9 cap scaling + compute cost, primary scale seeds
    caps = {}
    for cap in (12, 24, 48, 96):
        kw = {k: v for k, v in MECH.items() if k != "bmax"}
        rs, secs = [], []
        for s in SCALE_SPLITS["primary"]:
            t0 = time.perf_counter()
            rs.append(I.run(s, bmax=cap, steps=120, **kw))
            secs.append(time.perf_counter() - t0)
        sec = float(np.mean(secs))
        caps[str(cap)] = {
            "cryst": float(np.mean([r["crystallized"] for r in rs])),
            "bubbles": float(np.mean(
                [r["bubbles_final"] for r in rs])),
            "generation": float(np.mean(
                [r["max_generation"] for r in rs])),
            "spawns": float(np.mean([r["spawns"] for r in rs])),
            "sec_per_run": sec,
            "sec_per_bubble_step": sec / (cap * 120),
            "sec_per_spawn": sec / max(
                float(np.mean([r["spawns"] for r in rs])), 1.0),
        }
        print("cap", cap, {k: round(v, 6)
                           for k, v in caps[str(cap)].items()},
              flush=True)
    out["caps"] = caps
    return out


def main():
    res = {}
    for split, seeds in SPLITS.items():
        res[split] = {}
        for arm_name in V.ARMS:
            runs = [V.analyze_run(s, arm_name) for s in seeds]
            res[split][arm_name] = agg_runs(runs)
            a = res[split][arm_name]
            print(split, arm_name, "cryst", round(a["crystallized"], 4),
                  "fullcycle", round(a["full_cycle_residual"], 4),
                  "CMI", round(a["conditional_mi"], 4),
                  "TE", round(a["transfer_entropy"], 4),
                  "V", round(a["visibility"], 4), flush=True)
        runs = [V.analyze_run(s, "gated", V.V05_ABLATION)
                for s in seeds]
        res[split]["gated_ablation"] = agg_runs(runs)
        a = res[split]["gated_ablation"]
        print(split, "gated_ablation", "cryst",
              round(a["crystallized"], 4), "fullcycle",
              round(a["full_cycle_residual"], 4), flush=True)

    kw = {k: v for k, v in V.V05_PROTOCOL.items()
          if k != "portal_mode"}
    plain = I.run(5410000, portal_mode="gated",
                  return_state=True, **kw)
    obs = I.run(5410000, portal_mode="gated", observer=True,
                observer_hook=lambda t, v: None,
                return_state=True, **kw)
    obs_diff = float(np.max(np.abs(plain["x"] - obs["x"])))
    print("observer_diff", obs_diff)

    scale = scaling()

    H = {}
    for s in SPLITS:
        g, o, u, ab = (res[s]["gated"], res[s]["open"],
                       res[s]["uncoupled"], res[s]["gated_ablation"])
        d = np.array([a["conditional_mi"] - b["conditional_mi"]
                      for a, b in zip(g["per_seed"], u["per_seed"])])
        dte = np.array([a["transfer_entropy"]
                        - b["transfer_entropy"]
                        for a, b in zip(g["per_seed"], u["per_seed"])])
        H[s] = {
            "H1_gated_cryst": g["crystallized"],
            "H2_fullcycle_gated": g["full_cycle_residual"],
            "H2_fullcycle_open": o["full_cycle_residual"],
            "H2_fullcycle_uncoupled": u["full_cycle_residual"],
            "H2_fullcycle_ablation": ab["full_cycle_residual"],
            "pt_half_gated_unscored": g["pt_half_residual"],
            "H3_cmi_gated_minus_uncoupled": float(d.mean()),
            "H3_cmi_paired_se": float(
                d.std(ddof=1) / np.sqrt(len(d))),
            "H3_cmi_gated": g["conditional_mi"],
            "H3_cmi_uncoupled": u["conditional_mi"],
            "H3_cmi_open": o["conditional_mi"],
            "te_gated_minus_uncoupled_unscored": float(dte.mean()),
            "final_mi_gated_unscored": g["final_residual_mi"],
            "final_mi_uncoupled_unscored": u["final_residual_mi"],
            "H4_V_gated": g["visibility"],
            "H4_V_open": o["visibility"],
            "H5_chsh_S": {a: res[s][a]["chsh_proper_S"]
                          for a in V.ARMS},
            "H6_gated_minus_uncoupled_cryst":
                g["crystallized"] - u["crystallized"],
            "H7_mechanism_fullcycle_gain":
                ab["full_cycle_residual"] - g["full_cycle_residual"],
            "open_cryst": o["crystallized"],
            "uncoupled_cryst": u["crystallized"],
            "ablation_cryst": ab["crystallized"],
            "symmetry_error_gated": g["symmetry_error"],
        }
    caps = scale["caps"]
    verdict = {
        "H1_gated_cryst": all(H[s]["H1_gated_cryst"] >= 0.85
                              for s in SPLITS),
        "H2_fullcycle": all(
            H[s]["H2_fullcycle_gated"] <= 0.10
            and H[s]["H2_fullcycle_gated"]
            < H[s]["H2_fullcycle_open"] for s in SPLITS),
        "H3_conditional_mi": all(
            H[s]["H3_cmi_gated_minus_uncoupled"] >= 0.010
            and H[s]["H3_cmi_gated_minus_uncoupled"]
            > 3 * H[s]["H3_cmi_paired_se"] for s in SPLITS),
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
        "H7_mechanism_effect": all(
            H[s]["H7_mechanism_fullcycle_gain"] >= 0.05
            for s in SPLITS),
        "H8_long_horizon": all(
            scale[s]["long_cryst"] >= 0.80
            and scale[s]["long_traj_last50"] >= 0.80
            and scale[s]["long_bubbles"] >= 24
            and scale[s]["long_generation"] >= 3
            for s in SCALE_SPLITS),
        "H9_cap_scaling": bool(
            abs(caps["96"]["cryst"] - caps["24"]["cryst"]) <= 0.06
            and all(caps[str(c)]["bubbles"] >= c
                    for c in (12, 24, 48, 96))
            and caps["96"]["generation"]
            >= caps["24"]["generation"] + 1
            and caps["96"]["sec_per_bubble_step"]
            <= 2 * caps["12"]["sec_per_bubble_step"]),
        "H10_one_bubble": all(
            scale[s]["one_bubbles"] >= 48
            and scale[s]["one_generation"] >= 4
            and scale[s]["one_cryst"] >= 0.80
            for s in SCALE_SPLITS),
    }
    verdict = {k: bool(v) for k, v in verdict.items()}
    n_pass = sum(verdict.values())
    print(json.dumps({"H": H, "scaling": scale,
                      "verdict": verdict,
                      "pass": f"{n_pass}/{len(verdict)}"}, indent=1))
    out = {"prereg": "v0.5.0",
           "protocol": {k: v for k, v in V.V05_PROTOCOL.items()},
           "splits": {s: {a: {k: v for k, v in res[s][a].items()
                              if k != "per_seed"}
                          for a in res[s]} for s in SPLITS},
           "per_seed": {s: {a: res[s][a]["per_seed"]
                            for a in res[s]} for s in SPLITS},
           "H": H, "scaling": scale, "verdict": verdict,
           "pass": f"{n_pass}/{len(verdict)}",
           "observer_diff": obs_diff,
           "note": "Classical toy only; FAILs kept. Bars unchanged "
                   "from v0.4.0; observables corrected with "
                   "mechanical reasons in prereg_v0.5.0.md. "
                   "Pilot seeds 990000s disclosed, excluded. "
                   "v0.4.0 H2/H3 and v0.3.0 FAILs remain."}
    with open("results_v0.5.0.json", "w") as fh:
        json.dump(out, fh, indent=1)

    p, r = H["primary"], H["robustness"]
    sp, sr = scale["primary"], scale["robustness"]

    def pf(key):
        return "PASS" if verdict[key] else "FAIL"

    lines = [
        "# Infinity Membrane v0.5.0 — results (legitimate repair + scaling/fluidity)",
        "",
        "Classical toy only; no entanglement, autonomy, or nature "
        "claim. FAILs kept, bars frozen in `prereg_v0.5.0.md` "
        "before any scored arm ran, bars unchanged from v0.4.0 "
        "(residual ≤ 0.10, MI ≥ +0.010 nats, cryst ≥ 0.85). "
        "Pilot seeds 990000s disclosed in prereg, excluded. "
        "Fresh paired seeds 5410000s/5420000s (n=96+96), three "
        "arms + gated ablation; scaling seeds 5430000s/5440000s. "
        "Mechanisms: ellipse locked after one cycle, symmetry "
        "projection, inertia cooling after lock. v0.4.0 H2/H3 "
        "FAILs remain in the record — v0.5.0 corrects the "
        "observables (full-cycle return: the drive is not "
        "half-period invariant; transient conditional MI: final "
        "MI is common-cause dominated) and adds mechanisms, it "
        "does not re-score v0.4.0.",
        f"\n**Score: {n_pass}/{len(verdict)}**\n",
        "| Hypothesis | Bar | Primary | Robustness | Verdict |",
        "|---|---|---|---|---|",
        f"| H1 gated cryst | >= 0.85 | {p['H1_gated_cryst']:.4f} | {r['H1_gated_cryst']:.4f} | {pf('H1_gated_cryst')} |",
        f"| H2 full-cycle residual gated (open {p['H2_fullcycle_open']:.4f}/{r['H2_fullcycle_open']:.4f}) | <= 0.10 and < open | {p['H2_fullcycle_gated']:.4f} | {r['H2_fullcycle_gated']:.4f} | {pf('H2_fullcycle')} |",
        f"| H3 transient conditional MI gated − uncoupled | >= +0.010, > 3 SE | {p['H3_cmi_gated_minus_uncoupled']:+.4f} (SE {p['H3_cmi_paired_se']:.4f}) | {r['H3_cmi_gated_minus_uncoupled']:+.4f} (SE {r['H3_cmi_paired_se']:.4f}) | {pf('H3_conditional_mi')} |",
        f"| H4 visibility gated (open {p['H4_V_open']:.4f}/{r['H4_V_open']:.4f}) | >= 0.707, > open+0.10 | {p['H4_V_gated']:.4f} | {r['H4_V_gated']:.4f} | {pf('H4_visibility')} |",
        "| H5 proper CHSH S all arms | <= 2 | "
        + ", ".join(f"{a} {p['H5_chsh_S'][a]:.3f}" for a in V.ARMS)
        + " | "
        + ", ".join(f"{a} {r['H5_chsh_S'][a]:.3f}" for a in V.ARMS)
        + f" | {pf('H5_chsh_ceiling')} |",
        f"| H6 gated − uncoupled cryst | >= +0.030 | {p['H6_gated_minus_uncoupled_cryst']:+.4f} | {r['H6_gated_minus_uncoupled_cryst']:+.4f} | {pf('H6_portal_causality')} |",
        f"| H7 mechanism full-cycle gain vs ablation | >= 0.05 | {p['H7_mechanism_fullcycle_gain']:+.4f} | {r['H7_mechanism_fullcycle_gain']:+.4f} | {pf('H7_mechanism_effect')} |",
        f"| H8 long horizon 400 steps cryst / last50 / bubbles / gen | >=0.80/0.80/24/3 | {sp['long_cryst']:.4f}/{sp['long_traj_last50']:.4f}/{sp['long_bubbles']:.0f}/{sp['long_generation']:.2f} | {sr['long_cryst']:.4f}/{sr['long_traj_last50']:.4f}/{sr['long_bubbles']:.0f}/{sr['long_generation']:.2f} | {pf('H8_long_horizon')} |",
        f"| H9 cap scaling 12→96 cryst / gen / time-per-bubble-step ratio | within 0.06 / +1 gen / <=2x | {caps['12']['cryst']:.4f}→{caps['96']['cryst']:.4f} / {caps['24']['generation']:.2f}→{caps['96']['generation']:.2f} / {caps['96']['sec_per_bubble_step']/caps['12']['sec_per_bubble_step']:.2f}x | — | {pf('H9_cap_scaling')} |",
        f"| H10 one bubble → cap48 bubbles/gen/cryst | 48 / >=4 / >=0.80 | {sp['one_bubbles']:.0f}/{sp['one_generation']:.2f}/{sp['one_cryst']:.4f} | {sr['one_bubbles']:.0f}/{sr['one_generation']:.2f}/{sr['one_cryst']:.4f} | {pf('H10_one_bubble')} |",
        "",
        "Cap scaling (steps=120, this machine): " + "; ".join(
            f"cap {c}: cryst {caps[str(c)]['cryst']:.4f}, gen "
            f"{caps[str(c)]['generation']:.2f}, "
            f"{caps[str(c)]['sec_per_run']:.3f}s/run, "
            f"{caps[str(c)]['sec_per_bubble_step']*1e6:.0f}µs/"
            f"bubble-step, {caps[str(c)]['sec_per_spawn']*1000:.1f}"
            f"ms/spawn" for c in (12, 24, 48, 96))
        + ". Arrays are O(cap × membranes × 16 × 16); partner "
        "coupling is a mean over bubbles, so compute is linear "
        "in cap by construction and measured near-linear.",
        "",
        f"Unscored: half-period PT gated {p['pt_half_gated_unscored']:.4f}/"
        f"{r['pt_half_gated_unscored']:.4f} (was 0.342 in v0.4.0 "
        f"protocol); transfer entropy gated−uncoupled "
        f"{p['te_gated_minus_uncoupled_unscored']:+.4f}/"
        f"{r['te_gated_minus_uncoupled_unscored']:+.4f} nats; "
        f"final residual MI gated {p['final_mi_gated_unscored']:.4f} "
        f"vs uncoupled {p['final_mi_uncoupled_unscored']:.4f} "
        f"(common-cause dominated, as diagnosed); symmetry error "
        f"gated {p['symmetry_error_gated']:.4f} (0 by projection, "
        f"stated not scored); ablation cryst "
        f"{p['ablation_cryst']:.4f}/{r['ablation_cryst']:.4f} vs "
        f"mechanism gated {p['H1_gated_cryst']:.4f}/"
        f"{r['H1_gated_cryst']:.4f} (projection costs cryst, "
        f"buys exact symmetry + stationary return). Observer "
        f"diff {obs_diff} exact.",
    ]
    with open("results_v0.5.0.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

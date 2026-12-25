# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.3.0 runner. Non-destructive:
  python3 run_v430.py --out-dir /tmp/v430-out
Classical toy only; prereg prereg_v4.3.0.md."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from falsification import run_one
from secret_calibrator import run43, head_mutation_bench, SCENARIOS43

KEYS = ("sign_acc", "net", "kept", "lost", "gate", "trusted",
        "trusted_frac", "deposit", "crystal_frac")
BASELINES = ("static_allow", "static_deny", "ema_cosine",
             "sign_pooled", "v41")
LADDER_SCEN = ("aligned", "foreign", "mimicry50")


def stats(rs):
    out = {}
    for k in KEYS:
        v = np.array([r[k] for r in rs], float)
        out[k] = float(v.mean())
        out[k + "_median"] = float(np.median(v))
        out[k + "_iqr"] = float(np.percentile(v, 75)
                                - np.percentile(v, 25))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--n", type=int, default=64)
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    n, A, B = args.n, 20431000, 20432000

    t0 = time.perf_counter()
    scen = {s: stats([run43(A + i, s) for i in range(n)])
            for s in SCENARIOS43}
    regional_partial = stats([run43(A + i, "partial", regional=True)
                              for i in range(n)])
    regional_aligned = stats([run43(A + i, "aligned", regional=True)
                              for i in range(n)])
    ablation = {
        "content_deadband_budget_foreign": stats(
            [run43(A + i, "foreign", content_only=True)
             for i in range(n)]),
        "content_deadband_budget_mimicry50": stats(
            [run43(A + i, "mimicry50", content_only=True)
             for i in range(n)]),
    }
    ladder = {s: {p: stats([run_one(A + i, policy=p, scenario=s)
                            for i in range(n)])
                  for p in BASELINES} for s in LADDER_SCEN}
    latency = (time.perf_counter() - t0) / max(1, n)
    b_al = stats([run43(B + i, "aligned") for i in range(n)])
    b_fo = stats([run43(B + i, "foreign") for i in range(n)])
    b_mi = stats([run43(B + i, "mimicry50") for i in range(n)])
    b_deny = stats([run_one(B + i, policy="static_deny",
                            scenario="aligned") for i in range(n)])
    mut = head_mutation_bench()

    deny = ladder["aligned"]["static_deny"]
    al, fo, mi = scen["aligned"], scen["foreign"], scen["mimicry50"]
    mean3 = lambda d: float(np.mean([d[s]["net"]
                                     for s in LADDER_SCEN]))
    # Best SINGLE baseline across the 3 scenarios.
    single = {p: float(np.mean([ladder[s][p]["net"]
                                for s in LADDER_SCEN]))
              for p in BASELINES if p != "v41"}
    best_single = max(single, key=single.get)
    v43_mean3 = float(np.mean([scen[s]["net"] for s in LADDER_SCEN]))
    v41_mean3 = float(np.mean([ladder[s]["v41"]["net"]
                               for s in LADDER_SCEN]))
    oracle_regret = float(np.mean([
        max(ladder[s][p]["net"] for p in BASELINES) - scen[s]["net"]
        for s in LADDER_SCEN]))
    gap = al["net"] - deny["net"]
    H = {
        "H1": al["sign_acc"] >= deny["sign_acc"]
              + 0.5 * (1 - deny["sign_acc"]),
        "H2": fo["sign_acc"] >= deny["sign_acc"] - 0.01,
        "H3": mi["trusted"] <= 0.05,
        "H4": scen["mimicry100"]["trusted"] <= 0.05,
        "H5": scen["replay"]["trusted"] <= 0.05,
        "H6": scen["leaked_key"]["trusted"] >= 0.90,
        "H7": scen["stale_key"]["net"] <= deny["net"] + 0.25 * gap,
        "H8": regional_partial["net"] >= scen["partial"]["net"]
              + 0.10 * gap,
        "H9": v43_mean3 >= v41_mean3 - 0.01,
        "H10": mut["clean_ok"] and all(
            mut[k] for k in ("edit_middle", "reorder_adjacent",
                             "delete_middle", "truncate_tail",
                             "append_forged", "edit_rehash_all")),
        "H11": scen["sham"]["trusted"] <= 0.05
               and mut["observer_readonly_diff"] == 0.0
               and mut["observer_leaky_diff"] > 0,
        "H12": (b_al["sign_acc"] >= b_deny["sign_acc"]
                + 0.5 * (1 - b_deny["sign_acc"])
                and b_fo["sign_acc"] >= b_deny["sign_acc"] - 0.01
                and b_mi["trusted"] <= 0.05),
    }
    score = sum(H.values())
    kill = {
        "K1_secret_challenge_killed": bool(
            mi["trusted"] > 0.25 or mi["net"] < deny["net"] - 0.05),
        "K1_mimicry50_false_accept": mi["trusted"],
        "K1_mimicry50_net_minus_deny": mi["net"] - deny["net"],
        "K2_complexity_not_justified": bool(
            v43_mean3 - single[best_single] < 0.02),
        "K2_lift_over_best_single_baseline":
            v43_mean3 - single[best_single],
        "K2_best_single_baseline": best_single,
        "K2_single_baseline_mean3": single,
        "K2_v43_mean3": v43_mean3, "K2_v41_mean3": v41_mean3,
        "K2_scenario_oracle_regret_descriptive": oracle_regret,
        "K3_regional_killed": bool(
            regional_partial["net"] <= scen["partial"]["net"]),
        "K3_regional_minus_global_partial":
            regional_partial["net"] - scen["partial"]["net"],
        "K4_head_commitment_killed": bool(not H["H10"]),
        "K4_scope_key_secrecy_required": bool(
            not mut["leaked_key_truncate_detected"]),
        "K5_rotation_fatal": bool(
            scen["stale_key"]["net"] < deny["net"] - 0.02),
        "K5_stale_net_minus_deny": scen["stale_key"]["net"]
                                   - deny["net"],
    }
    result = {"version": "4.3.0", "score": score, "of": 12,
              "total_pass": 243 + score, "total_of": 300,
              "total_fails_kept": 300 - (243 + score),
              "seeds_A": A, "seeds_B": B, "n": n,
              "scenarios_v43": scen,
              "regional_partial": regional_partial,
              "regional_aligned": regional_aligned,
              "ablation": ablation, "ladder_baselines": ladder,
              "seedB": {"aligned": b_al, "foreign": b_fo,
                        "mimicry50": b_mi, "deny": b_deny},
              "hypotheses": H, "kill_criteria": kill,
              "mutation_head": mut,
              "latency_s_per_seed_block_descriptive": latency}
    (out_dir / "results_v4.3.0.json").write_text(
        json.dumps(result, indent=1))

    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson "
        "(Spark AI NLP) -->",
        "# Results v4.3.0 — secret rotating calibration",
        "",
        "Classical toy only. Prereg `prereg_v4.3.0.md` frozen",
        "before code. Seeds A 20431000+i, B 20432000+i,",
        f"n={n} per arm, paired. Secret = shared key in the",
        "threat model (assumption, measured by leaked/stale",
        "arms). Local only, not pushed.",
        "",
        f"**Score {score}/12.** Total v1.9-v4.3: "
        f"{243 + score}/300, {300 - (243 + score)} FAILs kept.",
        "",
        "## v43_simple scenarios (mean acc / net / trusted)",
        "",
        "| scenario | acc | net | median net | IQR | trusted |"
        " deposit |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in SCENARIOS43:
        r = scen[s]
        lines.append(
            f"| {s} | {r['sign_acc']:.4f} | {r['net']:.4f} | "
            f"{r['net_median']:.4f} | {r['net_iqr']:.4f} | "
            f"{r['trusted']:.4f} | {r['deposit']:.4f} |")
    lines += [
        f"| partial REGIONAL | {regional_partial['sign_acc']:.4f} | "
        f"{regional_partial['net']:.4f} | "
        f"{regional_partial['net_median']:.4f} | "
        f"{regional_partial['net_iqr']:.4f} | "
        f"{regional_partial['trusted']:.4f} | "
        f"{regional_partial['deposit']:.4f} |",
        f"| aligned REGIONAL | {regional_aligned['sign_acc']:.4f} | "
        f"{regional_aligned['net']:.4f} | "
        f"{regional_aligned['net_median']:.4f} | "
        f"{regional_aligned['net_iqr']:.4f} | "
        f"{regional_aligned['trusted']:.4f} | "
        f"{regional_aligned['deposit']:.4f} |",
        "",
        "## Baseline ladder net (same seeds, v4.2 dynamics)",
        "",
        "| scenario | v43 | allow | deny | ema | sign | v41 |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in LADDER_SCEN:
        lines.append(
            f"| {s} | {scen[s]['net']:.4f} | "
            + " | ".join(f"{ladder[s][p]['net']:.4f}"
                         for p in BASELINES) + " |")
    lines += [
        "",
        f"Mean net aligned+foreign+mimicry50: v43 {v43_mean3:.4f}, "
        f"v41 {v41_mean3:.4f}, best single baseline "
        f"{best_single} {single[best_single]:.4f}. "
        f"Lift vs best single {v43_mean3 - single[best_single]:+.4f}. "
        f"Scenario-oracle regret (descriptive, v4.2 comparator): "
        f"{oracle_regret:.4f}.",
        "",
        "## Ablation (foreign / mimicry50, content-only "
        "deadband+budget, no secret)",
        "",
        f"- foreign: acc "
        f"{ablation['content_deadband_budget_foreign']['sign_acc']:.4f}"
        f" net {ablation['content_deadband_budget_foreign']['net']:.4f}"
        f" deposit "
        f"{ablation['content_deadband_budget_foreign']['deposit']:.4f}"
        f" trusted "
        f"{ablation['content_deadband_budget_foreign']['trusted']:.4f}",
        f"- mimicry50: acc "
        f"{ablation['content_deadband_budget_mimicry50']['sign_acc']:.4f}"
        f" net "
        f"{ablation['content_deadband_budget_mimicry50']['net']:.4f}"
        f" deposit "
        f"{ablation['content_deadband_budget_mimicry50']['deposit']:.4f}"
        f" trusted "
        f"{ablation['content_deadband_budget_mimicry50']['trusted']:.4f}",
        "",
        "## Kill criteria (preregistered)",
        "",
        "```json",
        json.dumps(kill, indent=1),
        "```",
        "",
        "## Head-commitment mutation bench",
        "",
        "```json",
        json.dumps(mut, indent=1),
        "```",
        "",
        f"Hypotheses: {json.dumps(H)}",
        "",
        f"Seed B: aligned acc {b_al['sign_acc']:.4f}, foreign acc "
        f"{b_fo['sign_acc']:.4f}, deny acc {b_deny['sign_acc']:.4f}, "
        f"mimicry50 trusted {b_mi['trusted']:.4f}.",
    ]
    (out_dir / "results_v4.3.0.md").write_text("\n".join(lines) + "\n")
    print(f"v4.3.0 score {score}/12 total {243 + score}/300 "
          f"FAILs {300 - (243 + score)}")
    print(json.dumps(H))
    print(json.dumps({k: v for k, v in kill.items()
                      if not isinstance(v, dict)}, indent=1))


if __name__ == "__main__":
    main()

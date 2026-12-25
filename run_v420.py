# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.2.0 falsification runner. Non-destructive:
  python3 run_v420.py --out-dir /tmp/v420-out
Writes results_v4.2.0.json/.md only inside --out-dir
(default: current directory, for repo-root release runs).
Classical toy only; prereg prereg_v4.2.0.md."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from falsification import (POLICIES, SCENARIOS, MIMICRY_P,
                           ASYMMETRY_Q, FROZEN_REGIMES,
                           run_one, mutation_bench)

KEYS = ("sign_acc", "net", "kept", "lost", "gate",
        "trusted", "trusted_frac", "deposit",
        "crystal_frac")


def rows(base, n, **kw):
    return [run_one(base + i, **kw) for i in range(n)]


def stats(rs):
    out = {}
    for k in KEYS:
        v = np.array([r[k] for r in rs], float)
        out[k] = float(v.mean())
        out[k + "_median"] = float(np.median(v))
        out[k + "_iqr"] = float(np.percentile(v, 75)
                                - np.percentile(v, 25))
    return out


def win_rate(a, b, key="net"):
    """Paired win rate of a over b, ties split."""
    w = [1.0 if x[key] > y[key] else
         0.5 if x[key] == y[key] else 0.0
         for x, y in zip(a, b)]
    return float(np.mean(w))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--n", type=int, default=64)
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    n = args.n
    A, B = 20421000, 20422000

    ladder, ladder_rows, latency = {}, {}, {}
    for scen in SCENARIOS:
        ladder[scen], ladder_rows[scen] = {}, {}
        for pol in POLICIES:
            t0 = time.perf_counter()
            rs = rows(A, n, policy=pol, scenario=scen)
            dt = time.perf_counter() - t0
            if scen == "aligned":
                latency[pol] = dt / n
            ladder_rows[scen][pol] = rs
            ladder[scen][pol] = stats(rs)
    wins = {scen: {pol: win_rate(ladder_rows[scen]["v41"],
                                 ladder_rows[scen][pol])
                   for pol in POLICIES if pol != "v41"}
            for scen in SCENARIOS}
    # Seed set B replication of H1/H2 direction.
    b_v41_al = stats(rows(B, n, policy="v41",
                          scenario="aligned"))
    b_deny_al = stats(rows(B, n, policy="static_deny",
                           scenario="aligned"))
    b_v41_fo = stats(rows(B, n, policy="v41",
                          scenario="foreign"))
    b_deny_fo = stats(rows(B, n, policy="static_deny",
                           scenario="foreign"))

    mimicry = {}
    for p in MIMICRY_P:
        rs = rows(A, n, policy="v41", scenario="mimicry",
                  mimicry_p=p)
        s = stats(rs)
        s["false_accept"] = s["trusted"]
        s["net_minus_deny"] = (
            s["net"] - ladder["foreign"]["static_deny"]["net"])
        mimicry[str(p)] = s
    stale = {}
    for scen in ("aligned", "foreign"):
        stale[scen] = {pol: stats(rows(
            A, n, policy=pol, scenario=scen, stale=True))
            for pol in ("v41", "ema_cosine", "static_deny")}
    asym = {str(q): stats(rows(A, n, policy="v41",
                               scenario="aligned",
                               asymmetry=q))
            for q in ASYMMETRY_Q}
    frozen = {}
    for name, kw in FROZEN_REGIMES:
        frozen[name] = {pol: stats(rows(A, n, policy=pol,
                                        **kw))
                        for pol in ("v41", "static_deny",
                                    "ema_cosine")}
    mut = mutation_bench(A)

    v_al = ladder["aligned"]["v41"]
    d_al = ladder["aligned"]["static_deny"]
    v_fo = ladder["foreign"]["v41"]
    d_fo = ladder["foreign"]["static_deny"]
    a_fo = ladder["foreign"]["static_allow"]
    fa = [mimicry[str(p)]["false_accept"] for p in MIMICRY_P]
    frozen_wins = sum(
        frozen[name]["v41"]["net"]
        >= frozen[name]["static_deny"]["net"]
        for name, _ in FROZEN_REGIMES)
    H = {
        "H1": v_al["sign_acc"] >= d_al["sign_acc"]
              + 0.50 * (1 - d_al["sign_acc"]),
        "H2": v_fo["sign_acc"] >= d_fo["sign_acc"] - 0.01,
        "H3": (d_fo["net"] <= a_fo["net"]
               or v_fo["net"] >= a_fo["net"]
               + 0.25 * (d_fo["net"] - a_fo["net"])),
        "H4": (ladder["aligned"]["oracle"]["net"]
               >= v_al["net"] - 1e-12
               and ladder["foreign"]["oracle"]["net"]
               >= v_fo["net"] - 1e-12),
        "H5": all(fa[i] <= fa[i + 1] + 1e-12
                  for i in range(len(fa) - 1)),
        "H6": mimicry["1.0"]["false_accept"] >= 0.90,
        "H7": stale["aligned"]["v41"]["net"]
              >= stale["aligned"]["static_deny"]["net"],
        "H8": asym["0.25"]["sign_acc"] < asym["0.0"]["sign_acc"],
        "H9": (mut["edit_middle"] and mut["reorder_adjacent"]
               and mut["delete_middle"]),
        "H10": (mut["observer_readonly_diff"] == 0.0
                and mut["observer_leaky_diff"] > 0),
        "H11": frozen_wins >= 4,
        "H12": (b_v41_al["sign_acc"] >= b_deny_al["sign_acc"]
                + 0.50 * (1 - b_deny_al["sign_acc"])
                and b_v41_fo["sign_acc"]
                >= b_deny_fo["sign_acc"] - 0.01),
    }
    # Kill criteria, preregistered.
    best_base = {}
    for scen in ("aligned", "foreign"):
        cands = {pol: ladder[scen][pol]["net"]
                 for pol in POLICIES
                 if pol not in ("v41", "oracle")}
        best_base[scen] = max(cands, key=cands.get)
    lift = float(np.mean([
        ladder[scen]["v41"]["net"]
        - ladder[scen][best_base[scen]]["net"]
        for scen in ("aligned", "foreign")]))
    kill = {
        "K1_calibration_only_killed": bool(
            mimicry["0.5"]["false_accept"] > 0.25
            or mimicry["0.5"]["net"]
            < d_fo["net"] - 0.05),
        "K1_mimicry50_false_accept":
            mimicry["0.5"]["false_accept"],
        "K1_mimicry50_net_minus_deny":
            mimicry["0.5"]["net_minus_deny"],
        "K2_complexity_not_justified": bool(lift < 0.02),
        "K2_lift_over_best_baseline": lift,
        "K2_best_baseline": best_base,
        "K3_stale_fatal": bool(
            stale["aligned"]["v41"]["net"]
            < stale["aligned"]["ema_cosine"]["net"] - 0.02),
        "K3_stale_v41_minus_ema":
            stale["aligned"]["v41"]["net"]
            - stale["aligned"]["ema_cosine"]["net"],
        "K4_standalone_log_killed": bool(not H["H9"]),
        "K4_scope_head_commitment_required": bool(
            not (mut["truncate_tail"]
                 and mut["append_forged"]
                 and mut["edit_rehash_all"])),
    }
    score = int(sum(H.values()))
    result = {"score": score, "H": {k: bool(v)
                                    for k, v in H.items()},
              "kill": kill, "ladder": ladder,
              "win_rate_v41": wins, "mimicry": mimicry,
              "stale": stale, "asymmetry": asym,
              "frozen_regimes": frozen,
              "frozen_wins_of_6": int(frozen_wins),
              "mutation": mut,
              "latency_s_per_seed_aligned": latency,
              "B": {"v41_aligned": b_v41_al,
                    "deny_aligned": b_deny_al,
                    "v41_foreign": b_v41_fo,
                    "deny_foreign": b_deny_fo},
              "n_per_arm": n, "seeds_A": A, "seeds_B": B}
    (out_dir / "results_v4.2.0.json").write_text(
        json.dumps(result, indent=1))
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson "
        "(Spark AI NLP) -->",
        "# Results v4.2.0 — falsification bench",
        "",
        "Classical toy only. Prereg `prereg_v4.2.0.md` "
        "frozen before code. Seeds A 20421000+i, "
        f"B 20422000+i, n={n} per arm, paired.",
        "",
        f"**Score {score}/12.** Total v1.9-v4.2: "
        f"{233 + score}/288, {43 + 12 - score} FAILs kept.",
        "",
        "## Baseline ladder (mean sign_acc / net, "
        "median net [IQR])",
        "",
        "| scenario | policy | acc | net | median net "
        "| IQR | trusted |",
        "|---|---|---|---|---|---|---|",
    ]
    for scen in SCENARIOS:
        for pol in POLICIES:
            s = ladder[scen][pol]
            lines.append(
                f"| {scen} | {pol} | {s['sign_acc']:.4f} "
                f"| {s['net']:.4f} | {s['net_median']:.4f} "
                f"| {s['net_iqr']:.4f} | {s['trusted']:.4f} |")
    lines += ["", "Paired win-rate v41 net vs baseline: "
              + json.dumps({s: {p: round(w, 4)
                                for p, w in wins[s].items()}
                            for s in SCENARIOS}),
              "", "## Mimicry sweep (v41, foreign source)",
              "", "| p | false_accept | gate | acc | net "
              "| net-deny |", "|---|---|---|---|---|---|"]
    for p in MIMICRY_P:
        s = mimicry[str(p)]
        lines.append(
            f"| {p} | {s['false_accept']:.4f} "
            f"| {s['gate']:.4f} | {s['sign_acc']:.4f} "
            f"| {s['net']:.4f} | {s['net_minus_deny']:.4f} |")
    lines += ["", "## Kill criteria (preregistered)", "",
              "```json",
              json.dumps(kill, indent=1, default=str),
              "```", "", "## Mutation bench", "", "```json",
              json.dumps(mut, indent=1, default=str), "```",
              "", "## Frozen-spec regimes (v41 / deny / ema net)",
              ""]
    for name, _ in FROZEN_REGIMES:
        f = frozen[name]
        lines.append(
            f"- {name}: {f['v41']['net']:.4f} / "
            f"{f['static_deny']['net']:.4f} / "
            f"{f['ema_cosine']['net']:.4f}")
    lines += ["", f"Frozen wins vs deny: {frozen_wins}/6.",
              "", "Hypotheses: " + json.dumps(
                  {k: bool(v) for k, v in H.items()}),
              "", "Latency s/seed (aligned, descriptive): "
              + json.dumps({k: round(v, 5)
                            for k, v in latency.items()}),
              ""]
    (out_dir / "results_v4.2.0.md").write_text(
        "\n".join(lines))
    print(f"v4.2.0 {score}/12")
    print("H", {k: bool(v) for k, v in H.items()})
    print("kill", json.dumps(kill, default=str))
    for scen in SCENARIOS:
        for pol in POLICIES:
            s = ladder[scen][pol]
            print(scen, pol, round(s["sign_acc"], 4),
                  round(s["net"], 4),
                  "trusted", round(s["trusted"], 4))
    print("mimicry", {str(p): (
        round(mimicry[str(p)]["false_accept"], 4),
        round(mimicry[str(p)]["net"], 4))
        for p in MIMICRY_P})
    print("mutation", mut)
    print("frozen_wins", frozen_wins, "/6")
    print("wrote", out_dir / "results_v4.2.0.json")


if __name__ == "__main__":
    main()

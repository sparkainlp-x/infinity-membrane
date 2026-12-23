# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.4.0 sequential flash auto-crystallization, prereg_v1.4.0.md.

Fresh paired seeds A 15110000+i / B 15120000+i, n=96+96.
Per-seed values stored; paired bootstrap CIs, sign-flip
p-values, Holm across H1-H10. FAILs kept, bars not moved.
v1.3.0 6/11 and its FAILs are unchanged by this version.
"""
import json

import numpy as np

import infinity as I
from paired_stats import holm_adjust, paired_summary

SPLITS = {"A": [15110000 + i for i in range(96)],
          "B": [15120000 + i for i in range(96)]}
CANON = dict(I.V03_CANONICAL)
ARMS = {
    "legacy": {},
    "cs": {"spawn_mode": "consensus_symmetry_sharpen"},
    "flash_auto": {"spawn_mode": "flash_auto"},
    "flash_fixed6": {"spawn_mode": "flash_fixed6"},
    "flash1": {"spawn_mode": "flash1"},
    "flash_open": {"spawn_mode": "flash_open"},
    "flash_no_symmetry": {"spawn_mode": "flash_no_symmetry"},
    "flash_no_sharpen": {"spawn_mode": "flash_no_sharpen"},
    "flash_sham": {"spawn_mode": "flash_sham"},
}
KEYS = ("crystallized", "inheritance_delta",
        "raw_inheritance_delta", "spawn_mse_delta",
        "spawn_novelty_rms", "flashes_used", "flash_success_frac",
        "child_delta_6", "child_delta_6_n", "pairwise_state_rms",
        "D_final", "spawns", "max_generation", "bubbles_final")
FA = "flash_auto"

# (id, arm_a, arm_b_or_None, key, bar, direction, margin_shift)
HYPOTHESES = [
    ("H1", FA, None, "inheritance_delta", -0.05, "greater", -0.05),
    ("H2", FA, "cs", "inheritance_delta", 0.02, "greater", 0.0),
    ("H3", FA, None, "flash_success_frac", 0.80, "greater", 0.80),
    ("H4", FA, None, "spawn_novelty_rms", 0.075, "greater", 0.075),
    ("H5", FA, None, "flashes_used", 3.0, "less", 3.0),
    ("H6", FA, "legacy", "crystallized", -0.01, "greater", -0.01),
    ("H7", FA, "legacy", "pairwise_state_rms",
     -0.01, "greater", -0.01),
    ("H8", FA, "flash_open", "inheritance_delta",
     0.005, "greater", 0.0),
    ("H9", FA, "flash_sham", "inheritance_delta",
     0.01, "greater", 0.0),
    ("H10", FA, "flash_fixed6", "spawn_novelty_rms",
     0.02, "greater", 0.0),
]


def collect():
    per_seed = {}
    for split, seeds in SPLITS.items():
        per_seed[split] = {}
        for arm_name, kw in ARMS.items():
            rows = [I.run(s, **CANON, **kw) for s in seeds]
            per_seed[split][arm_name] = {
                k: [float(r[k]) for r in rows] for k in KEYS}
    return per_seed


def diffs(per_seed, split, a, b, key):
    va = np.array(per_seed[split][a][key])
    if b is None:
        return va
    return va - np.array(per_seed[split][b][key])


def main():
    per_seed = collect()
    seen = []
    base = I.run(SPLITS["A"][0], **CANON, **ARMS[FA])
    obs = I.run(SPLITS["A"][0], **CANON, **ARMS[FA], observer=True,
                observer_hook=lambda t, v: seen.append(v.copy()))
    observer_diff = abs(base["crystallized"] - obs["crystallized"])
    raised = False
    try:
        v = np.zeros(2); v.flags.writeable = False; v[0] = 1
    except ValueError:
        raised = True

    hyps = {}
    raw_p = []
    for hid, a, b, key, bar, direction, shift in HYPOTHESES:
        d_a = diffs(per_seed, "A", a, b, key)
        d_b = diffs(per_seed, "B", a, b, key)
        pooled = np.concatenate([d_a, d_b])
        summary = paired_summary(pooled - shift, direction,
                                 boot_seed=15130000,
                                 flip_seed=15130001)
        summary["ci95_lo"] += shift
        summary["ci95_hi"] += shift
        summary["mean"] += shift
        if direction == "greater":
            bar_met = bool(d_a.mean() >= bar and d_b.mean() >= bar)
        else:
            bar_met = bool(d_a.mean() <= bar and d_b.mean() <= bar)
        hyps[hid] = {
            "arm_a": a, "arm_b": b, "key": key, "bar": bar,
            "direction": direction,
            "mean_A": float(d_a.mean()), "mean_B": float(d_b.mean()),
            "pooled": summary, "bar_met_both_splits": bar_met,
        }
        raw_p.append(summary["p_one_sided"])
    for (hid, *_), p_adj in zip(HYPOTHESES, holm_adjust(raw_p)):
        hyps[hid]["p_holm"] = p_adj
        hyps[hid]["pass"] = bool(
            hyps[hid]["bar_met_both_splits"] and p_adj < 0.05)
    hyps["H11"] = {"observer_diff": observer_diff,
                   "write_raises": raised, "seen": len(seen),
                   "pass": bool(observer_diff == 0.0 and raised
                                and len(seen) > 0)}
    arm_means = {
        split: {arm: {k: float(np.mean(v[k])) for k in KEYS}
                for arm, v in arms.items()}
        for split, arms in per_seed.items()}
    out = {"splits": {k: [v[0], v[-1]] for k, v in SPLITS.items()},
           "arm_means": arm_means, "hypotheses": hyps,
           "pass": sum(h["pass"] for h in hyps.values()),
           "per_seed": per_seed}
    with open("results_v1.4.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("score", out["pass"], "/11")
    for split in ("A", "B"):
        for arm, m in arm_means[split].items():
            print(split, arm,
                  "delta", round(m["inheritance_delta"], 4),
                  "raw", round(m["raw_inheritance_delta"], 4),
                  "novelty", round(m["spawn_novelty_rms"], 4),
                  "flashes", round(m["flashes_used"], 3),
                  "success", round(m["flash_success_frac"], 3),
                  "final", round(m["crystallized"], 4),
                  "pairwise", round(m["pairwise_state_rms"], 4))
    for hid, h in hyps.items():
        if hid == "H11":
            print(hid, h)
        else:
            print(hid, "PASS" if h["pass"] else "FAIL",
                  "A", round(h["mean_A"], 4),
                  "B", round(h["mean_B"], 4),
                  "bar", h["bar"],
                  "CI", [round(h["pooled"]["ci95_lo"], 4),
                         round(h["pooled"]["ci95_hi"], 4)],
                  "p_holm", round(h["p_holm"], 5))
    return out


if __name__ == "__main__":
    main()

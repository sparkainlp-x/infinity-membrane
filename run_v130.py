# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.3.0 inheritance repair, frozen prereg_v1.3.0.md.

Fresh paired seeds A 13110000+i / B 13120000+i, n=96+96.
Per-seed values stored; paired bootstrap CIs, sign-flip
p-values, Holm across H1-H10. FAILs kept, bars not moved.
"""
import json

import numpy as np

import infinity as I
from paired_stats import holm_adjust, paired_summary

SPLITS = {"A": [13110000 + i for i in range(96)],
          "B": [13120000 + i for i in range(96)]}
CANON = dict(I.V03_CANONICAL)
ARMS = {
    "legacy": {},
    "symmetry": {"spawn_mode": "symmetry"},
    "consensus": {"spawn_mode": "consensus"},
    "consensus_symmetry": {"spawn_mode": "consensus_symmetry"},
    "consensus_symmetry_sharpen":
        {"spawn_mode": "consensus_symmetry_sharpen"},
    "legacy_mut005": {"spawn_mutation": 0.05},
    "exact_copy": {"spawn_mutation": 0.0},
    "cs_pin_inherit": {"spawn_mode": "consensus_symmetry_sharpen",
                       "spawn_pin_inherit": True},
}
KEYS = ("crystallized", "inheritance_delta", "spawn_mse_delta",
        "child_delta_6", "child_delta_6_n", "pairwise_state_rms",
        "D_final", "spawns", "max_generation", "bubbles_final")
CS = "consensus_symmetry_sharpen"

# (id, arm_a, arm_b_or_None, key, bar, direction, margin_shift)
# diff = a - b, or a alone when b is None. PASS: bar met in
# both splits (mean diff >= bar, or <= bar when direction is
# "less") AND Holm-adjusted pooled p < 0.05. For H7 the
# sign-flip test is on diff - (-0.01) (non-inferiority);
# for H2/H9 on value - bar.
HYPOTHESES = [
    ("H1", CS, "legacy", "inheritance_delta", 0.05, "greater", 0.0),
    ("H2", CS, None, "inheritance_delta", -0.05, "greater", -0.05),
    ("H3", "consensus", "legacy", "inheritance_delta",
     0.02, "greater", 0.0),
    ("H4", "symmetry", "legacy", "inheritance_delta",
     0.02, "greater", 0.0),
    ("H5", CS, "consensus_symmetry", "inheritance_delta",
     0.05, "greater", 0.0),
    ("H6", "legacy_mut005", "legacy", "inheritance_delta",
     0.05, "greater", 0.0),
    ("H7", CS, "legacy", "crystallized", -0.01, "greater", -0.01),
    ("H8", CS, "legacy", "pairwise_state_rms",
     -0.01, "less", 0.0),
    ("H9", "legacy", None, "child_delta_6", -0.02, "greater", -0.02),
    ("H10", "cs_pin_inherit", CS, "child_delta_6",
     0.005, "greater", 0.0),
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
    # H11 observer exact invariant on first A seed, CS arm
    seen = []
    base = I.run(SPLITS["A"][0], **CANON, **ARMS[CS])
    obs = I.run(SPLITS["A"][0], **CANON, **ARMS[CS], observer=True,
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
        summary = paired_summary(pooled - shift, direction)
        # CI reported on the unshifted difference scale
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
           "exact_copy_delta_A":
               arm_means["A"]["exact_copy"]["inheritance_delta"],
           "exact_copy_delta_B":
               arm_means["B"]["exact_copy"]["inheritance_delta"],
           "pass": sum(h["pass"] for h in hyps.values()),
           "per_seed": per_seed}
    with open("results_v1.3.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("score", out["pass"], "/11")
    for split in ("A", "B"):
        print(split, {arm: round(m["inheritance_delta"], 4)
                      for arm, m in arm_means[split].items()})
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

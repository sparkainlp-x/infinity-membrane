# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.6.0 inefficient-bubble suppression + relink to best
partners, prereg_v1.6.0.md.

Fresh paired seeds A 17110000+i / B 17120000+i, n=96+96.
Per-seed values stored; paired bootstrap CIs, sign-flip
p-values, Holm across H1-H10; H11 observer, H12 calibrator
exact. FAILs kept, bars not moved. Survivor mean (H1) is
never read without mass/diversity/novelty guardrails.
"""
import json

import numpy as np

import infinity as I
from calibrator import validate_calibration
from paired_stats import holm_adjust, paired_summary

SPLITS = {"A": [17110000 + i for i in range(96)],
          "B": [17120000 + i for i in range(96)]}
CANON = dict(I.V03_CANONICAL)
GENTLE = {"spawn_mode": "flash_no_sharpen"}
SUPPRESS = {"suppress_interval": 12, "suppress_frac": 0.25,
            "suppress_start": 12}
RELINK = {"relink_mode": "best", "relink_power": 8.0,
          "relink_gated": True}
ARMS = {
    "legacy": {},
    "gentle": dict(GENTLE),
    "primary": {**GENTLE, **SUPPRESS, **RELINK},
    "suppress_only": {**GENTLE, **SUPPRESS},
    "relink_only": {**GENTLE, **RELINK},
    "sham": {**GENTLE, **SUPPRESS,
             **{**RELINK, "relink_mode": "sham"}},
    "primary_open": {**GENTLE, **SUPPRESS,
                     **{**RELINK, "relink_gated": False}},
}
KEYS = ("crystallized", "cryst_mass", "cryst_min_bubble",
        "cryst_dispersion", "pairwise_state_rms",
        "inheritance_delta", "spawn_novelty_rms",
        "flash_success_frac", "efficiency", "active_steps",
        "bubbles_final", "spawns", "suppressed_total",
        "suppress_events", "symmetry_error")
P = "primary"

# (id, arm_a, arm_b_or_None, key, bar, direction, margin_shift)
HYPOTHESES = [
    ("H1", P, "gentle", "crystallized", 0.002, "greater", 0.0),
    ("H2", P, "gentle", "cryst_mass", -0.25, "greater", -0.25),
    ("H3", P, "gentle", "cryst_min_bubble", 0.01, "greater", 0.0),
    ("H4", P, "legacy", "pairwise_state_rms", -0.02, "greater", -0.02),
    ("H5", P, None, "spawn_novelty_rms", 0.12, "greater", 0.12),
    ("H6", P, None, "inheritance_delta", -0.05, "greater", -0.05),
    ("H7", P, "sham", "crystallized", 0.001, "greater", 0.0),
    ("H8", P, "primary_open", "crystallized", 0.001, "greater", 0.0),
    ("H9", P, "gentle", "efficiency", 0.001, "greater", 0.0),
    ("H10", P, "gentle", "bubbles_final", -1.0, "greater", -1.0),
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
    return va if b is None else va - np.array(per_seed[split][b][key])


def calibrator_checks(hyps):
    frozen = {"bars": {hid: {"bar": bar, "direction": d}
                       for hid, _, _, _, bar, d, _ in HYPOTHESES}}
    observed = {hid: hyps[hid]["mean_A"] for hid in frozen["bars"]}
    good = {"bars": {k: dict(v) for k, v in frozen["bars"].items()},
            "observed": observed, "observer_diff": 0.0}
    moved = {"bars": {k: dict(v) for k, v in frozen["bars"].items()},
             "observed": observed, "observer_diff": 0.0}
    moved["bars"]["H1"]["bar"] = 0.0
    accept = {**good, "country_acceptance": True}
    obs = {**good, "observer_diff": 1e-6}
    out = {}
    for name, sub in (("frozen", good), ("moved_bar", moved),
                      ("acceptance_claim", accept),
                      ("observer_diff", obs)):
        ok, reasons = validate_calibration(frozen, sub)
        out[name] = {"ok": ok, "reasons": reasons}
    out["pass"] = bool(out["frozen"]["ok"]
                       and not out["moved_bar"]["ok"]
                       and not out["acceptance_claim"]["ok"]
                       and not out["observer_diff"]["ok"])
    return out


def main():
    per_seed = collect()
    seen = []
    base = I.run(SPLITS["A"][0], **CANON, **ARMS[P])
    obs = I.run(SPLITS["A"][0], **CANON, **ARMS[P], observer=True,
                observer_hook=lambda t, v: seen.append(v.copy()))
    observer_diff = abs(base["crystallized"] - obs["crystallized"])
    raised = False
    try:
        v = np.zeros(2); v.flags.writeable = False; v[0] = 1
    except ValueError:
        raised = True

    hyps, raw_p = {}, []
    for hid, a, b, key, bar, direction, shift in HYPOTHESES:
        d_a = diffs(per_seed, "A", a, b, key)
        d_b = diffs(per_seed, "B", a, b, key)
        pooled = np.concatenate([d_a, d_b])
        summary = paired_summary(pooled - shift, direction,
                                 boot_seed=17130000,
                                 flip_seed=17130001)
        summary["ci95_lo"] += shift
        summary["ci95_hi"] += shift
        summary["mean"] += shift
        if direction == "greater":
            bar_met = bool(d_a.mean() >= bar and d_b.mean() >= bar)
        else:
            bar_met = bool(d_a.mean() <= bar and d_b.mean() <= bar)
        hyps[hid] = {"arm_a": a, "arm_b": b, "key": key, "bar": bar,
                     "direction": direction,
                     "mean_A": float(d_a.mean()),
                     "mean_B": float(d_b.mean()), "pooled": summary,
                     "bar_met_both_splits": bar_met}
        raw_p.append(summary["p_one_sided"])
    for (hid, *_), p_adj in zip(HYPOTHESES, holm_adjust(raw_p)):
        hyps[hid]["p_holm"] = p_adj
        hyps[hid]["pass"] = bool(hyps[hid]["bar_met_both_splits"]
                                 and p_adj < 0.05)
    # H10 firing-count rule (prereg): suppressed_total >= 3 in
    # both splits or H10 FAILs regardless of the contrast.
    sup_a = float(np.mean(per_seed["A"][P]["suppressed_total"]))
    sup_b = float(np.mean(per_seed["B"][P]["suppressed_total"]))
    hyps["H10"]["suppressed_total_A"] = sup_a
    hyps["H10"]["suppressed_total_B"] = sup_b
    if sup_a < 3.0 or sup_b < 3.0:
        hyps["H10"]["pass"] = False
    hyps["H11"] = {"observer_diff": observer_diff,
                   "write_raises": raised, "seen": len(seen),
                   "pass": bool(observer_diff == 0.0 and raised
                                and len(seen) > 0)}
    hyps["H12"] = calibrator_checks(hyps)
    arm_means = {split: {arm: {k: float(np.mean(v[k]))
                               for k in KEYS}
                         for arm, v in arms.items()}
                 for split, arms in per_seed.items()}
    out = {"splits": {k: [v[0], v[-1]] for k, v in SPLITS.items()},
           "arm_means": arm_means, "hypotheses": hyps,
           "pass": sum(h["pass"] for h in hyps.values()),
           "per_seed": per_seed}
    with open("results_v1.6.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("score", out["pass"], "/12")
    for split in ("A", "B"):
        for arm, m in arm_means[split].items():
            print(split, arm, "final", round(m["crystallized"], 4),
                  "mass", round(m["cryst_mass"], 3),
                  "min", round(m["cryst_min_bubble"], 4),
                  "disp", round(m["cryst_dispersion"], 4),
                  "pairwise", round(m["pairwise_state_rms"], 4),
                  "delta", round(m["inheritance_delta"], 4),
                  "novelty", round(m["spawn_novelty_rms"], 4),
                  "eff", round(m["efficiency"], 5),
                  "active_steps", round(m["active_steps"], 1),
                  "bubbles", round(m["bubbles_final"], 2),
                  "suppressed", round(m["suppressed_total"], 2))
    for hid, h in hyps.items():
        if hid in ("H11", "H12"):
            print(hid, "PASS" if h["pass"] else "FAIL", h)
        else:
            print(hid, "PASS" if h["pass"] else "FAIL",
                  "A", round(h["mean_A"], 4), "B", round(h["mean_B"], 4),
                  "bar", h["bar"],
                  "CI", [round(h["pooled"]["ci95_lo"], 4),
                         round(h["pooled"]["ci95_hi"], 4)],
                  "p_holm", round(h["p_holm"], 5))
    return out


if __name__ == "__main__":
    main()

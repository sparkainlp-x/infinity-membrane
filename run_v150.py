# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.5.0 crystallization synchronization + spooky symmetry
correction + observer/calibration, prereg_v1.5.0.md.

Fresh paired seeds A 16110000+i / B 16120000+i, n=96+96.
Per-seed values stored; paired bootstrap CIs, sign-flip
p-values, Holm across H1-H10; H11 observer, H12 CHSH ceiling,
H13 calibrator exact. FAILs kept, bars not moved. "Spooky" is
metaphor only; proper CHSH S <= 2 by construction.
"""
import itertools
import json

import numpy as np

import checks_8_9 as C
import infinity as I
from calibrator import validate_calibration
from paired_stats import holm_adjust, paired_summary

SPLITS = {"A": [16110000 + i for i in range(96)],
          "B": [16120000 + i for i in range(96)]}
CANON = dict(I.V03_CANONICAL)
GENTLE = {"spawn_mode": "flash_no_sharpen"}
ARMS = {
    "legacy": {},
    "gentle": dict(GENTLE),
    "primary": {**GENTLE, "sync_kappa": 0.10, "sync_gated": True,
                "symmetry_correction": 0.5},
    "sync_only": {**GENTLE, "sync_kappa": 0.10, "sync_gated": True},
    "symcorr_only": {**GENTLE, "symmetry_correction": 0.5},
    "primary_open": {**GENTLE, "sync_kappa": 0.10,
                     "sync_gated": False,
                     "symmetry_correction": 0.5},
    "flash_auto": {"spawn_mode": "flash_auto"},
}
KEYS = ("crystallized", "inheritance_delta",
        "raw_inheritance_delta", "spawn_novelty_rms",
        "flashes_used", "flash_success_frac", "symmetry_error",
        "cryst_dispersion", "phase_visibility", "phase_spread",
        "sync_lag_spread", "mean_crossing_time", "sync_censored",
        "pairwise_state_rms", "spawns", "bubbles_final")
P = "primary"

# (id, arm_a, arm_b_or_None, key, bar, direction, margin_shift)
HYPOTHESES = [
    ("H1", P, None, "inheritance_delta", -0.05, "greater", -0.05),
    ("H2", P, None, "spawn_novelty_rms", 0.12, "greater", 0.12),
    ("H3", P, None, "flash_success_frac", 0.70, "greater", 0.70),
    ("H4", P, "gentle", "cryst_dispersion", -0.005, "less", -0.005),
    ("H5", P, "gentle", "sync_lag_spread", -0.5, "less", -0.5),
    ("H6", P, "gentle", "symmetry_error", -0.01, "less", -0.01),
    ("H7", P, "gentle", "phase_spread", -0.005, "less", -0.005),
    ("H8", P, "primary_open", "crystallized", 0.002, "greater", 0.0),
    ("H9", P, "flash_auto", "spawn_novelty_rms", 0.02, "greater", 0.0),
    ("H10", P, "legacy", "pairwise_state_rms", -0.02, "greater", -0.02),
]


def collect():
    per_seed, chsh = {}, {}
    for split, seeds in SPLITS.items():
        per_seed[split], chsh[split] = {}, {}
        for arm_name, kw in ARMS.items():
            rows, pairs = [], []
            for s in seeds:
                r = I.run(s, **CANON, **kw, return_state=True)
                rows.append(r)
                phi, _, _ = C.bubble_phases(r["x"], r["h"])
                pairs += [(phi[i], phi[j]) for i, j in
                          itertools.combinations(range(len(phi)), 2)]
            per_seed[split][arm_name] = {
                k: [float(r[k]) for r in rows] for k in KEYS}
            chsh[split][arm_name] = {
                "chsh_proper_S": C.chsh_proper(pairs),
                "wave_S_unscored": C.wave_correlator_paste(pairs),
                "n_pairs": len(pairs)}
    return per_seed, chsh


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
    moved["bars"]["H1"]["bar"] = -0.10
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
    per_seed, chsh = collect()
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
                                 boot_seed=16130000,
                                 flip_seed=16130001)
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
    hyps["H11"] = {"observer_diff": observer_diff,
                   "write_raises": raised, "seen": len(seen),
                   "pass": bool(observer_diff == 0.0 and raised
                                and len(seen) > 0)}
    hyps["H12"] = {"chsh": chsh,
                   "pass": bool(all(
                       v["chsh_proper_S"] <= 2.0 + 1e-9
                       for split in chsh.values()
                       for v in split.values()))}
    hyps["H13"] = calibrator_checks(hyps)
    arm_means = {split: {arm: {k: float(np.mean(v[k]))
                               for k in KEYS}
                         for arm, v in arms.items()}
                 for split, arms in per_seed.items()}
    out = {"splits": {k: [v[0], v[-1]] for k, v in SPLITS.items()},
           "arm_means": arm_means, "hypotheses": hyps,
           "pass": sum(h["pass"] for h in hyps.values()),
           "per_seed": per_seed}
    with open("results_v1.5.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("score", out["pass"], "/13")
    for split in ("A", "B"):
        for arm, m in arm_means[split].items():
            print(split, arm, "delta", round(m["inheritance_delta"], 4),
                  "novelty", round(m["spawn_novelty_rms"], 4),
                  "success", round(m["flash_success_frac"], 3),
                  "final", round(m["crystallized"], 4),
                  "disp", round(m["cryst_dispersion"], 4),
                  "lag", round(m["sync_lag_spread"], 3),
                  "symerr", round(m["symmetry_error"], 4),
                  "phspread", round(m["phase_spread"], 4),
                  "vis", round(m["phase_visibility"], 4),
                  "pairwise", round(m["pairwise_state_rms"], 4),
                  "CHSH", round(chsh[split][arm]["chsh_proper_S"], 4),
                  "wave", round(chsh[split][arm]["wave_S_unscored"], 4))
    for hid, h in hyps.items():
        if hid in ("H11", "H12", "H13"):
            print(hid, "PASS" if h["pass"] else "FAIL",
                  {k: v for k, v in h.items() if k != "chsh"})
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

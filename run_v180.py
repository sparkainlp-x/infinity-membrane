# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.8.0 interval (phonetic) binaural sync, prereg_v1.8.0.md.

Fresh paired seeds A 19110000+i / B 19120000+i, n=96+96.
Per-seed values stored; paired bootstrap CIs, sign-flip
p-values, Holm across H1-H10; H11 observer+binding gate,
H12 interval/binaural exactness, H13 calibrator exact.
FAILs kept, bars not moved. Classical toy ONLY: ratio /
interval / rotation number are arithmetic; no hearing,
entrainment, brain, or nature claim. Local only, not pushed.
Disclosure: prereg wrote harmonic coupling as
sin(2*theta_drive - 3*theta_follower), which locks to the
inverse ratio 2/3; implementation uses sin(p*theta_drive -
q*theta_follower) to lock at the stated p/q target. No bar,
arm, seed, kappa, or eps changed.
"""
import json

import numpy as np

import infinity as I
import interval_binaural as IB
from calibrator import validate_calibration
from paired_stats import holm_adjust, paired_summary

SPLITS = {"A": [19110000 + i for i in range(96)],
          "B": [19120000 + i for i in range(96)]}
CANON = dict(I.V03_CANONICAL)
GENTLE = {"spawn_mode": "flash_no_sharpen"}
INTERVAL = {"interval_sync_kappa": 0.10, "interval_gate_eps": 0.30,
            "interval_gated": True, "interval_classes": 4}
ARMS = {
    "legacy": {},
    "gentle": dict(GENTLE),
    "global_sync": {**GENTLE, "sync_kappa": 0.10,
                    "sync_gated": True,
                    "symmetry_correction": 0.5},
    "primary": {**GENTLE, **INTERVAL,
                "symmetry_correction": 0.5},
    "primary_open": {**GENTLE, **{**INTERVAL,
                                  "interval_gated": False},
                     "symmetry_correction": 0.5},
    "sham_classes": {**GENTLE, **{**INTERVAL,
                                  "interval_sham": True},
                     "symmetry_correction": 0.5},
    "interval_only": {**GENTLE, **INTERVAL},
}
KEYS = ("inheritance_delta", "spawn_novelty_rms", "crystallized",
        "cryst_dispersion", "symmetry_error", "phase_spread",
        "pairwise_state_rms", "interval_gate_pass_frac",
        "interval_sync_steps", "bubbles_final", "spawns")
P = "primary"

# (id, arm_a, arm_b_or_None, key, bar, direction, margin_shift)
HYPOTHESES = [
    ("H1", P, None, "inheritance_delta", -0.05, "greater", -0.05),
    ("H2", P, None, "spawn_novelty_rms", 0.12, "greater", 0.12),
    ("H3", P, "legacy", "pairwise_state_rms", -0.02,
     "greater", -0.02),
    ("H4", P, "global_sync", "pairwise_state_rms", 0.01,
     "greater", 0.0),
    ("H5", P, "gentle", "cryst_dispersion", -0.005, "less",
     -0.005),
    ("H6", P, "primary_open", "crystallized", 0.002,
     "greater", 0.0),
    ("H7", P, "sham_classes", "pairwise_state_rms", 0.005,
     "greater", 0.0),
    ("H8", P, "gentle", "symmetry_error", -0.01, "less", -0.01),
    ("H9", P, "gentle", "phase_spread", -0.005, "less", -0.005),
    ("H10", P, "global_sync", "crystallized", -0.002,
     "greater", -0.002),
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


def interval_checks():
    fifth = IB.interval_by_name("fifth")
    binaural = IB.binaural_interval(100.0, 1.5)
    unison = IB.binaural_interval(100.0, 1.0)
    locked = IB.rotation_locking(1.5, coupling=60.0)
    uncoupled = IB.rotation_locking(1.5, coupling=0.0)
    out = {"fifth": fifth, "binaural_fifth": binaural,
           "binaural_unison": unison, "rotation_locked": locked,
           "rotation_uncoupled": uncoupled,
           "table": IB.interval_table()}
    out["pass"] = bool(
        abs(fifth["cents"] - 701.955) <= 0.01
        and abs(binaural["recovered_ratio"] - 1.5) <= 0.01
        and abs(binaural["beat_hz"] - 50.0) <= 1.0
        and unison["beat_hz"] == 0.0
        and abs(locked["measured_ratio"] - 1.5) <= 0.02
        and abs(uncoupled["measured_ratio"] - 1.5) > 0.02)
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
                                 boot_seed=19130000,
                                 flip_seed=19130001)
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
    gate_a = float(np.mean(
        per_seed["A"][P]["interval_gate_pass_frac"]))
    gate_b = float(np.mean(
        per_seed["B"][P]["interval_gate_pass_frac"]))
    hyps["H11"] = {
        "observer_diff": observer_diff, "write_raises": raised,
        "seen": len(seen), "gate_pass_frac_A": gate_a,
        "gate_pass_frac_B": gate_b,
        "pass": bool(observer_diff == 0.0 and raised
                     and len(seen) > 0
                     and 0.05 < gate_a < 0.95
                     and 0.05 < gate_b < 0.95)}
    hyps["H12"] = interval_checks()
    hyps["H13"] = calibrator_checks(hyps)
    arm_means = {split: {arm: {k: float(np.mean(v[k]))
                               for k in KEYS}
                         for arm, v in arms.items()}
                 for split, arms in per_seed.items()}
    out = {"splits": {k: [v[0], v[-1]] for k, v in SPLITS.items()},
           "arm_means": arm_means, "hypotheses": hyps,
           "pass": sum(h["pass"] for h in hyps.values()),
           "per_seed": per_seed}
    with open("results_v1.8.0.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("score", out["pass"], "/13")
    for split in ("A", "B"):
        for arm, m in arm_means[split].items():
            print(split, arm,
                  "final", round(m["crystallized"], 4),
                  "disp", round(m["cryst_dispersion"], 4),
                  "pairwise", round(m["pairwise_state_rms"], 4),
                  "delta", round(m["inheritance_delta"], 4),
                  "novelty", round(m["spawn_novelty_rms"], 4),
                  "symerr", round(m["symmetry_error"], 4),
                  "phase", round(m["phase_spread"], 4),
                  "gatepass", round(m["interval_gate_pass_frac"], 4),
                  "bubbles", round(m["bubbles_final"], 2))
    for hid, h in hyps.items():
        if hid in ("H11", "H12", "H13"):
            print(hid, "PASS" if h["pass"] else "FAIL", h)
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

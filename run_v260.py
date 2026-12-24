# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.6.0 gate law per prereg_v2.6.0.md."""
import json
import numpy as np
from gate_law import gate_law, MODES
from serpentine_springs import serpentine_path

SEEDS = [19910000 + i for i in range(64)] + [19920000 + i for i in range(64)]
KEYS = ("kept_path", "lost_path", "net_path", "cryst_path",
        "kept_outside", "damage_path", "lost_damaged_path",
        "alignment", "gain")


def mean_mode(mode, seeds=SEEDS):
    rows = [gate_law(s, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}


def main():
    agg = {m: mean_mode(m) for m in MODES}
    a = gate_law(SEEDS[0], mode="law_aligned")
    b = gate_law(SEEDS[0], mode="law_aligned", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    path, springs, mask = serpentine_path()
    la, va, lm = agg["law_aligned"], agg["v25_aligned"], agg["law_misaligned"]
    vm, om = agg["v25_misaligned"], agg["overstrong_misaligned"]
    lb, ob, sh, no = (agg["law_blend50"], agg["overstrong_blend50"],
                      agg["sham_law"], agg["no_correction"])
    checks = [
        ("H1 law_aligned kept >= v25_aligned - 0.02",
         la["kept_path"] >= va["kept_path"] - 0.02,
         la["kept_path"] - va["kept_path"]),
        ("H2 law_aligned kept >= no_correction + 0.05",
         la["kept_path"] >= no["kept_path"] + 0.05,
         la["kept_path"] - no["kept_path"]),
        ("H3 law_misaligned lost <= overstrong_misaligned - 0.05",
         lm["lost_path"] <= om["lost_path"] - 0.05,
         om["lost_path"] - lm["lost_path"]),
        ("H4 law_misaligned lost <= v25_misaligned - 0.02",
         lm["lost_path"] <= vm["lost_path"] - 0.02,
         vm["lost_path"] - lm["lost_path"]),
        ("H5 law_misaligned kept >= no_correction - 0.02",
         lm["kept_path"] >= no["kept_path"] - 0.02,
         lm["kept_path"] - no["kept_path"]),
        ("H6 law_misaligned net >= overstrong_misaligned + 0.02",
         lm["net_path"] >= om["net_path"] + 0.02,
         lm["net_path"] - om["net_path"]),
        ("H7 law_misaligned net >= v25_misaligned + 0.01",
         lm["net_path"] >= vm["net_path"] + 0.01,
         lm["net_path"] - vm["net_path"]),
        ("H8 law gain aligned - misaligned >= 2.0",
         la["gain"] - lm["gain"] >= 2.0, la["gain"] - lm["gain"]),
        ("H9 law_blend50 net >= overstrong_blend50 - 0.02",
         lb["net_path"] >= ob["net_path"] - 0.02,
         lb["net_path"] - ob["net_path"]),
        ("H10 sham_law kept <= law_aligned - 0.02",
         sh["kept_path"] <= la["kept_path"] - 0.02,
         la["kept_path"] - sh["kept_path"]),
        ("H11 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H12 geometry + outside untouched exact",
         len(springs) == 23 and int(mask.sum()) == 160
         and int((~mask).sum()) == 96
         and la["kept_outside"] == no["kept_outside"],
         la["kept_outside"] - no["kept_outside"]),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.6.0", "prereg": "prereg_v2.6.0.md",
        "analysis": "GATE_LAW_ANALYSIS_v2.6.md",
        "seeds": "19910000+i, 19920000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; gate law certified "
        "inside this toy at most; calibration zone undamaged by "
        "construction makes alignment estimable; corrector and "
        "estimator use no h, damage uses h as adversary; prior "
        "FAILs untouched; zero external observations.",
        "means_by_mode": agg, "observer_diff": observer_diff,
        "checks": [{"id": n, "pass": bool(ok), "value": v}
                   for n, ok, v in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.6.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}  value={val}")
    print(f"score {score}/{len(checks)} observer_diff={observer_diff}")
    for m in MODES:
        r = agg[m]
        print(f"{m:26s} kept={r['kept_path']:.4f} lost={r['lost_path']:.4f} "
              f"net={r['net_path']:.4f} damage={r['damage_path']:.4f} "
              f"align={r['alignment']:.4f} gain={r['gain']:.4f}")


if __name__ == "__main__":
    main()

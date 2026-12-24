# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.5.0 serpentine springs per prereg_v2.5.0.md."""
import json
import numpy as np
from serpentine_springs import (serpentine_springs, MODES,
                                serpentine_path)

SEEDS = [19810000 + i for i in range(64)] + [19820000 + i for i in range(64)]
KEYS = ("kept_path", "lost_path", "cryst_path", "kept_outside",
        "damage_path", "lost_damaged_path", "kept_damaged_path",
        "alignment", "gain_adaptive")


def mean_mode(mode, seeds=SEEDS):
    rows = [serpentine_springs(s, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}


def main():
    agg = {m: mean_mode(m) for m in MODES}
    a = serpentine_springs(SEEDS[0], mode="adaptive")
    b = serpentine_springs(SEEDS[0], mode="adaptive", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    path, springs, mask = serpentine_path()
    sizes = [len(s) for s in springs]
    ad, gf, op, ov = (agg["adaptive"], agg["gated_fixed"],
                      agg["open"], agg["overstrong"])
    sh, am, om, no = (agg["sham"], agg["adaptive_misaligned"],
                      agg["overstrong_misaligned"],
                      agg["no_correction"])
    checks = [
        ("H1 adaptive kept >= no_correction + 0.05",
         ad["kept_path"] >= no["kept_path"] + 0.05,
         ad["kept_path"] - no["kept_path"]),
        ("H2 adaptive lost <= no_correction - 0.02",
         ad["lost_path"] <= no["lost_path"] - 0.02,
         no["lost_path"] - ad["lost_path"]),
        ("H3 adaptive damage <= no_correction - 0.05",
         ad["damage_path"] <= no["damage_path"] - 0.05,
         no["damage_path"] - ad["damage_path"]),
        ("H4 sham kept <= adaptive - 0.02",
         sh["kept_path"] <= ad["kept_path"] - 0.02,
         ad["kept_path"] - sh["kept_path"]),
        ("H5 adaptive kept >= gated_fixed + 0.05",
         ad["kept_path"] >= gf["kept_path"] + 0.05,
         ad["kept_path"] - gf["kept_path"]),
        ("H6 adaptive kept >= open + 0.05",
         ad["kept_path"] >= op["kept_path"] + 0.05,
         ad["kept_path"] - op["kept_path"]),
        ("H7 adaptive kept >= overstrong - 0.05",
         ad["kept_path"] >= ov["kept_path"] - 0.05,
         ad["kept_path"] - ov["kept_path"]),
        ("H8 adaptive_misaligned kept >= overstrong_misaligned + 0.02",
         am["kept_path"] >= om["kept_path"] + 0.02,
         am["kept_path"] - om["kept_path"]),
        ("H9 alignment aligned - misaligned >= 0.20",
         ad["alignment"] - am["alignment"] >= 0.20,
         ad["alignment"] - am["alignment"]),
        ("H10 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H11 geometry 23 springs, path 160, outside 96, sizes +-1",
         len(springs) == 23 and int(mask.sum()) == 160
         and int((~mask).sum()) == 96
         and max(sizes) - min(sizes) <= 1,
         {"springs": len(springs), "path": int(mask.sum()),
          "outside": int((~mask).sum()), "sizes": sizes}),
        ("H12 adaptive outside kept == no_correction outside",
         ad["kept_outside"] == no["kept_outside"],
         ad["kept_outside"] - no["kept_outside"]),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.5.0", "prereg": "prereg_v2.5.0.md",
        "seeds": "19810000+i, 19820000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; 'spring propulsion' "
        "is a metaphor for sequential segment deposit, no "
        "mechanics/quantum/nature claim; calibration zone "
        "undamaged by construction makes alignment estimable; "
        "corrector and estimator use no h, damage uses h as "
        "adversary; prior FAILs untouched.",
        "means_by_mode": agg, "observer_diff": observer_diff,
        "checks": [{"id": n, "pass": bool(ok), "value": v}
                   for n, ok, v in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.5.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}  value={val}")
    print(f"score {score}/{len(checks)} observer_diff={observer_diff}")
    for m in MODES:
        r = agg[m]
        print(f"{m:26s} kept={r['kept_path']:.4f} lost={r['lost_path']:.4f} "
              f"damage={r['damage_path']:.4f} cryst={r['cryst_path']:.4f} "
              f"align={r['alignment']:.4f} gain_ad={r['gain_adaptive']:.4f}")


if __name__ == "__main__":
    main()

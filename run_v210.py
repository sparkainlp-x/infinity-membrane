# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.1.0 symmetry/imprint 3-way per prereg_v2.1.0.md."""
import json
import numpy as np
from symmetry_imprint import correct_curve, MODES
from energy_loop import loop_masks

SEEDS = [19410000 + i for i in range(64)] + [19420000 + i for i in range(64)]
KEYS = ("damage", "cryst", "kept", "lost", "sym_error",
        "kept_distorted", "lost_distorted", "sym_error_distorted",
        "cryst_distorted", "acc_3way", "acc_1event", "acc_raw",
        "acc_sham")


def mean_mode(mode, alpha=3.5, seeds=SEEDS):
    rows = [correct_curve(s, mode=mode, alpha=alpha) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}, rows


def main():
    agg = {m: mean_mode(m)[0] for m in MODES}
    kept_lo = mean_mode("sym_imprint", alpha=1.5)[0]["kept"]
    a = correct_curve(SEEDS[0], mode="sym_imprint")
    b = correct_curve(SEEDS[0], mode="sym_imprint", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    loop, zone = loop_masks()
    si, nc = agg["sym_imprint"], agg["no_correction"]

    checks = [
        ("H1 sym_imprint kept >= no_correction + 0.02",
         si["kept"] >= nc["kept"] + 0.02, si["kept"] - nc["kept"]),
        ("H2 sym_imprint lost <= no_correction - 0.02",
         si["lost"] <= nc["lost"] - 0.02, nc["lost"] - si["lost"]),
        ("H3 sym_imprint damage <= no_correction - 0.02",
         si["damage"] <= nc["damage"] - 0.02, nc["damage"] - si["damage"]),
        ("H4 sym_imprint sym_error <= no_correction - 0.05",
         si["sym_error"] <= nc["sym_error"] - 0.05,
         nc["sym_error"] - si["sym_error"]),
        ("H5 sham kept <= sym_imprint - 0.02",
         agg["sham"]["kept"] <= si["kept"] - 0.02,
         si["kept"] - agg["sham"]["kept"]),
        ("H6 sym_only kept <= sym_imprint - 0.02",
         agg["sym_only"]["kept"] <= si["kept"] - 0.02,
         si["kept"] - agg["sym_only"]["kept"]),
        ("H7 3-event acc >= 1-event acc + 0.03",
         si["acc_3way"] >= si["acc_1event"] + 0.03,
         si["acc_3way"] - si["acc_1event"]),
        ("H8 sym_imprint kept >= imprint_raw kept",
         si["kept"] >= agg["imprint_raw"]["kept"],
         si["kept"] - agg["imprint_raw"]["kept"]),
        ("H9 dose kept(alpha=3.5) >= kept(alpha=1.5) + 0.01",
         si["kept"] >= kept_lo + 0.01, si["kept"] - kept_lo),
        ("H10 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H11 distortion sanity sym_error>=0.10 damage>=0.05",
         nc["sym_error"] >= 0.10 and nc["damage"] >= 0.05,
         {"sym_error": nc["sym_error"], "damage": nc["damage"]}),
        ("H12 geometry 0<zone<loop<256, acc in (0.5,1)",
         0 < int(zone.sum()) < int(loop.sum()) < 256
         and 0.5 < si["acc_3way"] < 1.0,
         {"loop": int(loop.sum()), "zone": int(zone.sum()),
          "acc_3way": si["acc_3way"]}),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.1.0", "prereg": "prereg_v2.1.0.md",
        "seeds": "19410000+i, 19420000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; imprint = 3 noisy "
        "distributed copies of target, majority+symmetrized; curve "
        "bend = row rolls; kept/lost dimensionless proxies; no "
        "nature claim. Disagreement gating + noisy-true imprint "
        "disclosed in prereg.",
        "means_by_mode_alpha3.5": agg,
        "sym_imprint_kept_alpha1.5": kept_lo,
        "observer_diff": observer_diff,
        "checks": [{"id": n, "pass": bool(ok), "value": v}
                   for n, ok, v in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.1.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  -> {val}")
    print(f"\nScore {score}/{len(checks)}  (FAILs kept)")
    for m in MODES:
        a_ = agg[m]
        print(f"{m:14s} damage={a_['damage']:.4f} kept={a_['kept']:.4f} "
              f"lost={a_['lost']:.4f} sym_err={a_['sym_error']:.4f} "
              f"cryst={a_['cryst']:.4f}")
    print(f"distorted kept={nc['kept_distorted']:.4f} "
          f"lost={nc['lost_distorted']:.4f} "
          f"sym_err={nc['sym_error_distorted']:.4f} "
          f"acc_3way={si['acc_3way']:.4f} acc_1event={si['acc_1event']:.4f} "
          f"acc_raw={si['acc_raw']:.4f} acc_sham={si['acc_sham']:.4f} "
          f"observer_diff={observer_diff}")


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v1.9.0 energy-loop collision per prereg_v1.9.0.md (frozen bars)."""
import json
import numpy as np
from energy_loop import collide_loop, loop_masks

SEEDS = [19210000 + i for i in range(64)] + [19220000 + i for i in range(64)]
MODES = ("gated", "open", "none", "sham")
KEYS = ("damage_zone", "cryst_post", "cryst_final", "offered",
        "deposited", "filtered", "kept", "lost",
        "efficiency_kept_per_offered")


def mean_mode(mode, energy=1.5, seeds=SEEDS):
    rows = [collide_loop(s, energy=energy, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}, rows


def main():
    agg, rows_by_mode = {}, {}
    for m in MODES:
        agg[m], rows_by_mode[m] = mean_mode(m)
    dep_e = [mean_mode("gated", energy=e)[0]["deposited"]
             for e in (0.5, 1.5, 3.0)]
    dmg_open_e = [mean_mode("open", energy=e)[0]["damage_zone"]
                  for e in (0.5, 3.0)]
    a = collide_loop(SEEDS[0], mode="open")
    b = collide_loop(SEEDS[0], mode="open", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    max_resid = max(r["accounting_residual"] for r in rows_by_mode["gated"])
    loop, zone = loop_masks()
    loop_frac = float(loop.mean())

    checks = [
        ("H1 gated damage <= 0.01", agg["gated"]["damage_zone"] <= 0.01,
         agg["gated"]["damage_zone"]),
        ("H2 open damage >= gated + 0.05",
         agg["open"]["damage_zone"] >= agg["gated"]["damage_zone"] + 0.05,
         agg["open"]["damage_zone"] - agg["gated"]["damage_zone"]),
        ("H3 gated kept >= open kept + 0.02",
         agg["gated"]["kept"] >= agg["open"]["kept"] + 0.02,
         agg["gated"]["kept"] - agg["open"]["kept"]),
        ("H4 gated lost <= open lost - 0.02",
         agg["gated"]["lost"] <= agg["open"]["lost"] - 0.02,
         agg["open"]["lost"] - agg["gated"]["lost"]),
        ("H5 none damage <= 0.01", agg["none"]["damage_zone"] <= 0.01,
         agg["none"]["damage_zone"]),
        ("H6 sham kept <= gated kept - 0.01",
         agg["sham"]["kept"] <= agg["gated"]["kept"] - 0.01,
         agg["gated"]["kept"] - agg["sham"]["kept"]),
        ("H7 gated deposited increasing in E",
         dep_e[0] < dep_e[1] < dep_e[2], dep_e),
        ("H8 open damage E=3 >= E=0.5 + 0.02",
         dmg_open_e[1] >= dmg_open_e[0] + 0.02,
         dmg_open_e[1] - dmg_open_e[0]),
        ("H9 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H10 accounting residual < 1e-9", max_resid < 1e-9, max_resid),
        ("H11 open recovery >= +0.02",
         agg["open"]["cryst_final"] >= agg["open"]["cryst_post"] + 0.02,
         agg["open"]["cryst_final"] - agg["open"]["cryst_post"]),
        ("H12 geometry sanity",
         0 < int(zone.sum()) < int(loop.sum()) < 256
         and 0.10 < loop_frac < 0.60,
         {"loop_sites": int(loop.sum()), "zone_sites": int(zone.sum()),
          "loop_fraction": loop_frac}),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "1.9.0", "prereg": "prereg_v1.9.0.md",
        "seeds": "19210000+i, 19220000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; energy = dimensionless "
        "mean-squared-amplitude proxy; no nature claim.",
        "means_by_mode_E1.5": agg,
        "gated_deposited_by_E": dep_e,
        "open_damage_by_E_0.5_3.0": dmg_open_e,
        "observer_diff": observer_diff,
        "max_accounting_residual_gated": max_resid,
        "checks": [{"id": name, "pass": bool(ok), "value": val}
                   for name, ok, val in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v1.9.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  -> {val}")
    print(f"\nScore {score}/{len(checks)}  (FAILs kept)")
    for m in MODES:
        a_ = agg[m]
        print(f"{m:6s} damage={a_['damage_zone']:.4f} offered={a_['offered']:.4f} "
              f"deposited={a_['deposited']:.4f} filtered={a_['filtered']:.4f} "
              f"kept={a_['kept']:.4f} lost={a_['lost']:.4f} "
              f"cryst_final={a_['cryst_final']:.4f}")
    print(f"observer_diff={observer_diff} max_residual={max_resid:.3e} "
          f"loop={int(loop.sum())} zone={int(zone.sum())}")


if __name__ == "__main__":
    main()

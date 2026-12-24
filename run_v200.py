# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.0.0 pulled-crystal collision per prereg_v2.0.0.md."""
import json
import numpy as np
from pulled_crystal import pull_crystal
from energy_loop import loop_masks

SEEDS = [19310000 + i for i in range(64)] + [19320000 + i for i in range(64)]
MODES = ("gated", "open", "none", "sham")
KEYS = ("damage_zone", "cryst_impact", "cryst_final", "offered",
        "deposited", "filtered", "kept_impact", "lost_impact",
        "kept_final", "lost_final")


def mean_mode(mode, energy=1.0, seeds=SEEDS):
    rows = [pull_crystal(s, energy=energy, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}, rows


def main():
    agg, rows_by_mode = {}, {}
    for m in MODES:
        agg[m], rows_by_mode[m] = mean_mode(m)
    dep_e = [mean_mode("gated", energy=e)[0]["deposited"]
             for e in (0.5, 1.0, 2.0)]
    dmg_open_e = [mean_mode("open", energy=e)[0]["damage_zone"]
                  for e in (0.5, 2.0)]
    a = pull_crystal(SEEDS[0], mode="open")
    b = pull_crystal(SEEDS[0], mode="open", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    max_resid = max(r["accounting_residual"] for r in rows_by_mode["gated"])
    loop, zone = loop_masks()
    trav = rows_by_mode["gated"][0]

    checks = [
        ("H1 gated damage <= 0.01", agg["gated"]["damage_zone"] <= 0.01,
         agg["gated"]["damage_zone"]),
        ("H2 open damage >= gated + 0.05",
         agg["open"]["damage_zone"] >= agg["gated"]["damage_zone"] + 0.05,
         agg["open"]["damage_zone"] - agg["gated"]["damage_zone"]),
        ("H3 gated kept_impact >= open + 0.02",
         agg["gated"]["kept_impact"] >= agg["open"]["kept_impact"] + 0.02,
         agg["gated"]["kept_impact"] - agg["open"]["kept_impact"]),
        ("H4 gated lost_impact <= open - 0.02",
         agg["gated"]["lost_impact"] <= agg["open"]["lost_impact"] - 0.02,
         agg["open"]["lost_impact"] - agg["gated"]["lost_impact"]),
        ("H5 none damage <= 0.01", agg["none"]["damage_zone"] <= 0.01,
         agg["none"]["damage_zone"]),
        ("H6 sham damage >= gated + 0.02",
         agg["sham"]["damage_zone"] >= agg["gated"]["damage_zone"] + 0.02,
         agg["sham"]["damage_zone"] - agg["gated"]["damage_zone"]),
        ("H7 gated deposited increasing in E",
         dep_e[0] < dep_e[1] < dep_e[2], dep_e),
        ("H8 open damage E=2 >= E=0.5 + 0.02",
         dmg_open_e[1] >= dmg_open_e[0] + 0.02,
         dmg_open_e[1] - dmg_open_e[0]),
        ("H9 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H10 accounting residual < 1e-9", max_resid < 1e-9, max_resid),
        ("H11 open recovery >= +0.02",
         agg["open"]["cryst_final"] >= agg["open"]["cryst_impact"] + 0.02,
         agg["open"]["cryst_final"] - agg["open"]["cryst_impact"]),
        ("H12 traversal/geometry sanity",
         trav["centre_x_min"] < 7.5 < trav["centre_x_max"]
         and trav["centre_min_dist"] < 1.0
         and trav["packet_sites_min"] > 0
         and 0 < int(zone.sum()) < int(loop.sum()) < 256,
         {"centre_x_min": trav["centre_x_min"],
          "centre_x_max": trav["centre_x_max"],
          "centre_min_dist": trav["centre_min_dist"],
          "packet_sites_min": trav["packet_sites_min"],
          "loop_sites": int(loop.sum()), "zone_sites": int(zone.sum())}),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.0.0", "prereg": "prereg_v2.0.0.md",
        "seeds": "19310000+i, 19320000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; crystal = 6-sector "
        "symmetric simulated packet, geometry only; kept/lost = "
        "dimensionless proxies; no nature claim. Gated H1 near-"
        "tautological by construction (disclosed in prereg).",
        "means_by_mode_E1.0": agg,
        "gated_deposited_by_E": dep_e,
        "open_damage_by_E_0.5_2.0": dmg_open_e,
        "observer_diff": observer_diff,
        "max_accounting_residual_gated": max_resid,
        "checks": [{"id": name, "pass": bool(ok), "value": val}
                   for name, ok, val in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.0.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  -> {val}")
    print(f"\nScore {score}/{len(checks)}  (FAILs kept)")
    for m in MODES:
        a_ = agg[m]
        print(f"{m:6s} damage={a_['damage_zone']:.4f} offered={a_['offered']:.4f} "
              f"deposited={a_['deposited']:.4f} filtered={a_['filtered']:.4f} "
              f"kept_impact={a_['kept_impact']:.4f} lost_impact={a_['lost_impact']:.4f} "
              f"kept_final={a_['kept_final']:.4f} lost_final={a_['lost_final']:.4f} "
              f"cryst_final={a_['cryst_final']:.4f}")
    print(f"observer_diff={observer_diff} max_residual={max_resid:.3e} "
          f"loop={int(loop.sum())} zone={int(zone.sum())}")


if __name__ == "__main__":
    main()

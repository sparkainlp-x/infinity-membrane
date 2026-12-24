# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.2.0 flash+wormhole synergy per prereg_v2.2.0.md."""
import json
import numpy as np
from flash_wormhole import flash_wormhole, MODES
from energy_loop import loop_masks

SEEDS = [19510000 + i for i in range(64)] + [19520000 + i for i in range(64)]
KEYS = ("kept_loop", "lost_loop", "kept_zone", "lost_zone",
        "cryst_loop", "cryst_zone", "damage_zone",
        "kept_damaged_loop", "kept_damaged_zone", "damage_none_zone")


def mean_mode(mode, seeds=SEEDS):
    rows = [flash_wormhole(s, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}


def main():
    agg = {m: mean_mode(m) for m in MODES}
    a = flash_wormhole(SEEDS[0], mode="synergy_gated")
    b = flash_wormhole(SEEDS[0], mode="synergy_gated", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    loop, zone = loop_masks()
    sg, so = agg["synergy_gated"], agg["synergy_open"]
    fo, wo, no, sh = (agg["flash_only"], agg["wormhole_only"],
                      agg["none"], agg["sham_synergy"])
    interaction = (sg["kept_loop"] - fo["kept_loop"]
                   - wo["kept_loop"] + no["kept_loop"])

    checks = [
        ("H1 synergy kept_loop >= flash_only + 0.02",
         sg["kept_loop"] >= fo["kept_loop"] + 0.02,
         sg["kept_loop"] - fo["kept_loop"]),
        ("H2 synergy kept_loop >= wormhole_only + 0.02",
         sg["kept_loop"] >= wo["kept_loop"] + 0.02,
         sg["kept_loop"] - wo["kept_loop"]),
        ("H3 interaction >= +0.01 (super-additive)",
         interaction >= 0.01, interaction),
        ("H4 synergy damage_zone <= open - 0.05",
         sg["damage_zone"] <= so["damage_zone"] - 0.05,
         so["damage_zone"] - sg["damage_zone"]),
        ("H5 synergy kept_loop >= open + 0.02",
         sg["kept_loop"] >= so["kept_loop"] + 0.02,
         sg["kept_loop"] - so["kept_loop"]),
        ("H6 sham kept_loop <= synergy - 0.02",
         sh["kept_loop"] <= sg["kept_loop"] - 0.02,
         sg["kept_loop"] - sh["kept_loop"]),
        ("H7 synergy lost_loop <= none - 0.02",
         sg["lost_loop"] <= no["lost_loop"] - 0.02,
         no["lost_loop"] - sg["lost_loop"]),
        ("H8 synergy damage_zone <= none - 0.05",
         sg["damage_zone"] <= no["damage_zone"] - 0.05,
         no["damage_zone"] - sg["damage_zone"]),
        ("H9 flash_only kept_loop >= none + 0.01",
         fo["kept_loop"] >= no["kept_loop"] + 0.01,
         fo["kept_loop"] - no["kept_loop"]),
        ("H10 wormhole_only kept_zone >= none + 0.02",
         wo["kept_zone"] >= no["kept_zone"] + 0.02,
         wo["kept_zone"] - no["kept_zone"]),
        ("H11 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H12 geometry + none damage_zone >= 0.05",
         0 < int(zone.sum()) < int(loop.sum()) < 256
         and no["damage_zone"] >= 0.05,
         {"loop": int(loop.sum()), "zone": int(zone.sum()),
          "none_damage_zone": no["damage_zone"]}),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.2.0", "prereg": "prereg_v2.2.0.md",
        "seeds": "19510000+i, 19520000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; wormhole = crossing-"
        "zone portal mask, flash = sequential symmetry-pull repair "
        "cycle (no target used); gate uses h as in v1.9/v2.0, "
        "disclosed; kept/lost dimensionless proxies; no nature claim.",
        "means_by_mode": agg, "interaction_kept_loop": interaction,
        "observer_diff": observer_diff,
        "checks": [{"id": n, "pass": bool(ok), "value": v}
                   for n, ok, v in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.2.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  -> {val}")
    print(f"\nScore {score}/{len(checks)}  (FAILs kept)")
    for m in MODES:
        a_ = agg[m]
        print(f"{m:15s} kept_loop={a_['kept_loop']:.4f} "
              f"lost_loop={a_['lost_loop']:.4f} "
              f"kept_zone={a_['kept_zone']:.4f} "
              f"damage_zone={a_['damage_zone']:.4f}")
    print(f"interaction={interaction:+.4f} observer_diff={observer_diff}")


if __name__ == "__main__":
    main()

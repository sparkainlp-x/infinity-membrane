# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.3.0 serpentine hollow self-corrector per prereg_v2.3.0.md."""
import json
import numpy as np
from serpentine_corrector import serpentine_corrector, MODES, serpentine_masks

SEEDS = [19610000 + i for i in range(64)] + [19620000 + i for i in range(64)]
KEYS = ("kept_shell", "lost_shell", "cryst_shell", "kept_core",
        "damage_shell", "lost_damaged_shell", "kept_damaged_shell")


def mean_mode(mode, seeds=SEEDS):
    rows = [serpentine_corrector(s, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}


def main():
    agg = {m: mean_mode(m) for m in MODES}
    a = serpentine_corrector(SEEDS[0], mode="self_corrector")
    b = serpentine_corrector(SEEDS[0], mode="self_corrector", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    shell, core = serpentine_masks()
    sc, sh, sg = agg["self_corrector"], agg["sham"], agg["strength_gated"]
    un, fc, no = agg["uniform_need"], agg["filled_core"], agg["no_correction"]
    checks = [
        ("H1 self kept_shell >= no_correction + 0.05",
         sc["kept_shell"] >= no["kept_shell"] + 0.05,
         sc["kept_shell"] - no["kept_shell"]),
        ("H2 self lost_shell <= no_correction - 0.02",
         sc["lost_shell"] <= no["lost_shell"] - 0.02,
         no["lost_shell"] - sc["lost_shell"]),
        ("H3 self damage_shell <= no_correction - 0.05",
         sc["damage_shell"] <= no["damage_shell"] - 0.05,
         no["damage_shell"] - sc["damage_shell"]),
        ("H4 sham kept_shell <= self - 0.02",
         sh["kept_shell"] <= sc["kept_shell"] - 0.02,
         sc["kept_shell"] - sh["kept_shell"]),
        ("H5 strength_gated kept_shell <= self - 0.02",
         sg["kept_shell"] <= sc["kept_shell"] - 0.02,
         sc["kept_shell"] - sg["kept_shell"]),
        ("H6 uniform_need kept_shell <= self - 0.01",
         un["kept_shell"] <= sc["kept_shell"] - 0.01,
         sc["kept_shell"] - un["kept_shell"]),
        ("H7 self kept_shell >= filled_core - 0.01",
         sc["kept_shell"] >= fc["kept_shell"] - 0.01,
         sc["kept_shell"] - fc["kept_shell"]),
        ("H8 damaged shell lost >= 0.05 (sign flip)",
         no["lost_damaged_shell"] >= 0.05, no["lost_damaged_shell"]),
        ("H9 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H10 geometry 0 < core < shell, shell+core < 256",
         0 < int(core.sum()) < int(shell.sum())
         and int(shell.sum()) + int(core.sum()) < 256,
         {"shell": int(shell.sum()), "core": int(core.sum())}),
        ("H11 self cryst_shell >= no_correction + 0.05",
         sc["cryst_shell"] >= no["cryst_shell"] + 0.05,
         sc["cryst_shell"] - no["cryst_shell"]),
        ("H12 sham damage_shell >= self + 0.05",
         sh["damage_shell"] >= sc["damage_shell"] + 0.05,
         sh["damage_shell"] - sc["damage_shell"]),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.3.0", "prereg": "prereg_v2.3.0.md",
        "seeds": "19610000+i, 19620000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; 'quantum' is a "
        "metaphor label, no quantum mechanics simulated; "
        "serpentine = sine-curve mask, hollow = shell-only "
        "deposit, corrector uses own neighbours not h; damage "
        "uses h as adversary; kept/lost dimensionless; "
        "no nature claim.",
        "means_by_mode": agg, "observer_diff": observer_diff,
        "checks": [{"id": n, "pass": bool(ok), "value": v}
                   for n, ok, v in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.3.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  -> {val}")
    print(f"\nScore {score}/{len(checks)}  (FAILs kept)")
    for m in MODES:
        a_ = agg[m]
        print(f"{m:16s} kept_shell={a_['kept_shell']:.4f} "
              f"lost_shell={a_['lost_shell']:.4f} "
              f"cryst_shell={a_['cryst_shell']:.4f} "
              f"kept_core={a_['kept_core']:.4f} "
              f"damage_shell={a_['damage_shell']:.4f}")
    print(f"damaged lost={no['lost_damaged_shell']:.4f} "
          f"observer_diff={observer_diff} "
          f"shell={int(shell.sum())} core={int(core.sum())}")


if __name__ == "__main__":
    main()

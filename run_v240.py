# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.4.0 hex cascade per prereg_v2.4.0.md."""
import json
import numpy as np
from hex_cascade import hex_cascade, MODES, hexagon_masks

SEEDS = [19710000 + i for i in range(64)] + [19720000 + i for i in range(64)]
KEYS = ("kept_ring", "lost_ring", "cryst_ring", "kept_interior",
        "damage_ring", "lost_damaged_ring", "kept_damaged_ring")


def mean_mode(mode, seeds=SEEDS):
    rows = [hex_cascade(s, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}


def main():
    agg = {m: mean_mode(m) for m in MODES}
    a = hex_cascade(SEEDS[0], mode="cascade")
    b = hex_cascade(SEEDS[0], mode="cascade", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    ring, interior = hexagon_masks()
    ca, sh, si = agg["cascade"], agg["sham"], agg["single"]
    sq, ov, op, no = (agg["square"], agg["overstrong"],
                      agg["open"], agg["no_correction"])
    checks = [
        ("H1 cascade kept >= no_correction + 0.05",
         ca["kept_ring"] >= no["kept_ring"] + 0.05,
         ca["kept_ring"] - no["kept_ring"]),
        ("H2 cascade lost <= no_correction - 0.02",
         ca["lost_ring"] <= no["lost_ring"] - 0.02,
         no["lost_ring"] - ca["lost_ring"]),
        ("H3 cascade damage <= no_correction - 0.05",
         ca["damage_ring"] <= no["damage_ring"] - 0.05,
         no["damage_ring"] - ca["damage_ring"]),
        ("H4 sham kept <= cascade - 0.02",
         sh["kept_ring"] <= ca["kept_ring"] - 0.02,
         ca["kept_ring"] - sh["kept_ring"]),
        ("H5 single kept <= cascade - 0.01",
         si["kept_ring"] <= ca["kept_ring"] - 0.01,
         ca["kept_ring"] - si["kept_ring"]),
        ("H6 overstrong kept <= cascade - 0.01",
         ov["kept_ring"] <= ca["kept_ring"] - 0.01,
         ca["kept_ring"] - ov["kept_ring"]),
        ("H7 open kept <= cascade - 0.01",
         op["kept_ring"] <= ca["kept_ring"] - 0.01,
         ca["kept_ring"] - op["kept_ring"]),
        ("H8 square kept <= cascade + 0.01",
         sq["kept_ring"] <= ca["kept_ring"] + 0.01,
         ca["kept_ring"] - sq["kept_ring"]),
        ("H9 damaged ring lost >= 0.05",
         no["lost_damaged_ring"] >= 0.05, no["lost_damaged_ring"]),
        ("H10 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H11 geometry ring>=24, ring+interior<256",
         int(ring.sum()) >= 24 and int(interior.sum()) > 0
         and int(ring.sum()) + int(interior.sum()) < 256,
         {"ring": int(ring.sum()), "interior": int(interior.sum())}),
        ("H12 cascade interior kept == no_correction interior",
         ca["kept_interior"] == no["kept_interior"],
         ca["kept_interior"] - no["kept_interior"]),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {
        "version": "2.4.0", "prereg": "prereg_v2.4.0.md",
        "seeds": "19710000+i, 19720000+i, i=0..63 (n=128 paired)",
        "honest_limits": "Classical toy only; 'superposition' is a "
        "metaphor for a linear sum of classical fields, no quantum "
        "mechanics; same-target membrane copies make superposition "
        "averaging informative by construction; corrector uses no h, "
        "damage uses h as adversary; prior 13 FAILs untouched; "
        "no nature claim.",
        "means_by_mode": agg, "observer_diff": observer_diff,
        "checks": [{"id": n, "pass": bool(ok), "value": v}
                   for n, ok, v in checks],
        "score": f"{score}/{len(checks)}",
    }
    with open("results_v2.4.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}  -> {val}")
    print(f"score {score}/{len(checks)}  observer_diff {observer_diff}")
    for m in MODES:
        r = agg[m]
        print(f"{m:14s} kept {r['kept_ring']:.4f} lost {r['lost_ring']:.4f} "
              f"damage {r['damage_ring']:.4f} cryst {r['cryst_ring']:.4f}")


if __name__ == "__main__":
    main()

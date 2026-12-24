# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run v2.7.0 per prereg_v2.7.0.md."""
import json
import numpy as np
from gate_sqrt import gate_sqrt, MODES
from serpentine_springs import serpentine_path

SEEDS = [20010000 + i for i in range(64)] + [20020000 + i for i in range(64)]
KEYS = ("kept_path", "lost_path", "net_path", "cryst_path",
        "kept_outside", "damage_path", "alignment", "gain")

def mean_mode(mode, seeds=SEEDS):
    rows = [gate_sqrt(s, mode=mode) for s in seeds]
    return {k: float(np.mean([r[k] for r in rows])) for k in KEYS}

def main():
    agg = {m: mean_mode(m) for m in MODES}
    a = gate_sqrt(SEEDS[0], mode="sqrt_aligned")
    b = gate_sqrt(SEEDS[0], mode="sqrt_aligned", observer=True)
    observer_diff = float(np.max(np.abs(a["x_final"] - b["x_final"])))
    path, springs, mask = serpentine_path()
    sa, sm, sb = agg["sqrt_aligned"], agg["sqrt_misaligned"], agg["sqrt_blend50"]
    pm, pb = agg["pure_sqrt_misaligned"], agg["pure_sqrt_blend50"]
    lb, ob, om = agg["linear_blend50"], agg["overstrong_blend50"], agg["overstrong_misaligned"]
    sh, no = agg["sham_sqrt"], agg["no_correction"]
    checks = [
        ("H1 sqrt_aligned kept >= no + 0.05", sa["kept_path"] >= no["kept_path"] + 0.05, sa["kept_path"] - no["kept_path"]),
        ("H2 sqrt_blend net >= linear_blend + 0.01", sb["net_path"] >= lb["net_path"] + 0.01, sb["net_path"] - lb["net_path"]),
        ("H3 sqrt_blend net >= overstrong_blend - 0.04", sb["net_path"] >= ob["net_path"] - 0.04, sb["net_path"] - ob["net_path"]),
        ("H4 sqrt_blend lost <= overstrong_blend - 0.01", sb["lost_path"] <= ob["lost_path"] - 0.01, ob["lost_path"] - sb["lost_path"]),
        ("H5 sqrt_mis lost <= no lost + 0.01", sm["lost_path"] <= no["lost_path"] + 0.01, sm["lost_path"] - no["lost_path"]),
        ("H6 sqrt_mis lost <= pure_sqrt_mis - 0.005", sm["lost_path"] <= pm["lost_path"] - 0.005, pm["lost_path"] - sm["lost_path"]),
        ("H7 sqrt_mis net >= overstrong_mis + 0.02", sm["net_path"] >= om["net_path"] + 0.02, sm["net_path"] - om["net_path"]),
        ("H8 sqrt_mis kept >= no - 0.02", sm["kept_path"] >= no["kept_path"] - 0.02, sm["kept_path"] - no["kept_path"]),
        ("H9 pure_sqrt_blend net >= linear_blend + 0.01", pb["net_path"] >= lb["net_path"] + 0.01, pb["net_path"] - lb["net_path"]),
        ("H10 sham kept <= sqrt_aligned - 0.02", sh["kept_path"] <= sa["kept_path"] - 0.02, sa["kept_path"] - sh["kept_path"]),
        ("H11 observer diff == 0.0", observer_diff == 0.0, observer_diff),
        ("H12 geometry + outside exact", len(springs) == 23 and int(mask.sum()) == 160 and int((~mask).sum()) == 96 and sa["kept_outside"] == no["kept_outside"], sa["kept_outside"] - no["kept_outside"]),
    ]
    score = sum(1 for _, ok, _ in checks if ok)
    out = {"version": "2.7.0", "prereg": "prereg_v2.7.0.md",
           "seeds": "20010000+i, 20020000+i, i=0..63 (n=128 paired)",
           "honest_limits": "Classical toy only; prior FAILs untouched; zero external observations.",
           "means_by_mode": agg, "observer_diff": observer_diff,
           "checks": [{"id": n, "pass": bool(ok), "value": v} for n, ok, v in checks],
           "score": f"{score}/{len(checks)}"}
    with open("results_v2.7.0.json", "w") as f:
        json.dump(out, f, indent=2)
    for name, ok, val in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}  value={val:.4f}")
    print(f"score {score}/{len(checks)} observer_diff={observer_diff}")
    for m in MODES:
        r = agg[m]
        print(f"{m:26s} kept={r['kept_path']:.4f} lost={r['lost_path']:.4f} net={r['net_path']:.4f} damage={r['damage_path']:.4f} align={r['alignment']:.4f} gain={r['gain']:.4f}")

if __name__ == "__main__":
    main()

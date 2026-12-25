# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from double_symmetry import v39_one, V39_MODES

def agg(base, n=64):
    out = {}
    for m in V39_MODES:
        rows = [v39_one(base + i, m) for i in range(n)]
        out[m] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        out[m]["state_diff_max"] = float(np.max([r["state_diff"] for r in rows]))
    return out

A, B = agg(20391000), agg(20392000)
d, nc = A["double"], A["no_correction"]
H = {
 "H1": d["sign_acc"] >= nc["sign_acc"] + 0.50 * (1 - nc["sign_acc"]),
 "H2": all(d["sign_acc"] >= A[m]["sign_acc"]
           - 0.10 * (1 - A[m]["sign_acc"])
           for m in ("single_lr", "single_ud")),
 "H3": (d["sym_lr"] <= 0.25 * nc["sym_lr"]
        and d["sym_ud"] <= 0.25 * nc["sym_ud"]),
 "H4": A["single_lr"]["sym_ud"] >= d["sym_ud"]
       + 0.25 * (nc["sym_ud"] - d["sym_ud"]),
 "H5": abs(A["sequential"]["sign_acc"] - d["sign_acc"])
       <= 0.10 * (1 - d["sign_acc"]) + 0.01,
 "H6": A["sham"]["sign_acc"] <= nc["sign_acc"]
       + 0.25 * (d["sign_acc"] - nc["sign_acc"]),
 "H7": (A["foreign_gated"]["sign_acc"] >= nc["sign_acc"] - 0.01
        and A["foreign_gated"]["gate"] <= 0.10),
 "H8": A["foreign_open"]["net"] <= 0.90 * nc["net"],
 "H9": A["double_obs"]["state_diff_max"] == 0.0,
 "H10": A["double_obs"]["est_err"] <= 0.05,
 "H11": all(A[m]["trace_ok"] == 1.0 and A[m]["tamper_detected"] == 1.0
            for m in V39_MODES),
 "H12": (B["double"]["sign_acc"] >= B["no_correction"]["sign_acc"]
         + 0.50 * (1 - B["no_correction"]["sign_acc"])
         and B["sham"]["sign_acc"] <= B["no_correction"]["sign_acc"]
         + 0.25 * (B["double"]["sign_acc"]
                   - B["no_correction"]["sign_acc"])
         and B["double_obs"]["state_diff_max"] == 0.0),
}
score = sum(H.values())
print(f"v3.9.0 {score}/12")
for m in V39_MODES:
    r = A[m]
    print(m, {k: round(r[k], 4) for k in
          ("sign_acc", "net", "sym_lr", "sym_ud", "gate",
           "crystal_frac", "est_err", "state_diff_max")})
print("B double/nocorr/sham", round(B["double"]["sign_acc"], 4),
      round(B["no_correction"]["sign_acc"], 4),
      round(B["sham"]["sign_acc"], 4))
print(H)
json.dump({"score": int(score), "H": {k: bool(v) for k, v in H.items()},
           "A": A, "B": B},
          open("results_v3.9.0.json", "w"), indent=1)

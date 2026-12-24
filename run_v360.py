# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from wormhole_serpentine import v36_one, V36_MODES

def agg(base, n=64):
    out = {}
    for m in V36_MODES:
        rows = [v36_one(base + i, m, observer=True) for i in range(n)]
        out[m] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
    return out

A, B = agg(20361000), agg(20362000)
f, no, sh = A["full"], A["no_correction"], A["sham"]
fg, fo, ft = A["foreign_gated"], A["foreign_open"], A["fixed_thirds"]
H = {
 "H1": f["sign_acc"] >= no["sign_acc"] + 0.50 * (1 - no["sign_acc"]),
 "H2": f["net"] >= no["net"] + 0.30 * (1 - no["net"]),
 "H3": f["sign_acc"] >= sh["sign_acc"] + 0.50 * (1 - sh["sign_acc"]),
 "H4": fg["sign_acc"] >= no["sign_acc"] - 0.02,
 "H5": fo["sign_acc"] <= no["sign_acc"] - 0.10 * no["sign_acc"],
 "H6": f["sym_error"] <= 0.20 * no["sym_error"],
 "H7": f["trace_ok"] == 1.0 and f["tamper_detected"] == 1.0,
 "H8": f["net"] >= max(A["no_wormhole"]["net"],
                       A["no_serpentine"]["net"]) - 0.02,
 "H9": fg["gate"] <= 0.05 and f["gate"] >= 0.95,
 "H10": f["sign_acc"] >= ft["sign_acc"] + 0.25 * (1 - ft["sign_acc"]),
 "H11": f["sign_acc"] >= A["symmetry_only"]["sign_acc"] - 0.05,
 "H12": (B["full"]["sign_acc"] >= B["no_correction"]["sign_acc"]
         + 0.50 * (1 - B["no_correction"]["sign_acc"])
         and B["full"]["trace_ok"] == 1.0),
}
score = sum(H.values())
print(f"v3.6.0 {score}/12")
for m in V36_MODES:
    r = A[m]
    print(m, {k: round(r[k], 4) for k in
          ("sign_acc", "kept", "lost", "net", "sym_error", "gate",
           "gate_serp", "observer_diff")})
print("B full/no", round(B["full"]["sign_acc"], 4),
      round(B["no_correction"]["sign_acc"], 4))
print(H)
json.dump({"score": int(score), "H": {k: bool(v) for k, v in H.items()},
           "A": A, "B": B},
          open("results_v3.6.0.json", "w"), indent=1)

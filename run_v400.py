# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from calibrator3way import v40_one, V40_MODES

def agg(base, n=64):
    out = {}
    for m in V40_MODES:
        rows = [v40_one(base + i, m) for i in range(n)]
        out[m] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        out[m]["state_diff_max"] = float(np.max([r["state_diff"] for r in rows]))
    return out

A, B = agg(20401000), agg(20402000)
f, nc = A["full"], A["no_correction"]
ff, fl = A["foreign_frozen3"], A["foreign_live"]
H = {
 "H1": f["sign_acc"] >= nc["sign_acc"] + 0.50 * (1 - nc["sign_acc"]),
 "H2": ff["sign_acc"] >= nc["sign_acc"] - 0.01 and ff["gate"] <= 0.10,
 "H3": (fl["gate"] >= ff["gate"] + 0.10 * (1 - ff["gate"])
        and fl["sign_acc"] < ff["sign_acc"]),
 "H4": (A["full_corrupt"]["gate"] >= A["pooled_corrupt"]["gate"]
        + 0.25 * (1 - A["pooled_corrupt"]["gate"])
        and A["full_corrupt"]["sign_acc"]
        >= f["sign_acc"] - 0.10 * (1 - f["sign_acc"])),
 "H5": (f["sym_lr"] <= 0.25 * nc["sym_lr"]
        and f["sym_ud"] <= 0.25 * nc["sym_ud"]
        and A["single_lr"]["sym_ud"] >= f["sym_ud"]
        + 0.25 * (nc["sym_ud"] - f["sym_ud"])),
 "H6": A["sham"]["sign_acc"] <= nc["sign_acc"]
       + 0.25 * (f["sign_acc"] - nc["sign_acc"]),
 "H7": A["foreign_open"]["net"] <= 0.90 * nc["net"],
 "H8": A["full_obs"]["state_diff_max"] == 0.0,
 "H9": A["full_obs"]["est_err"] <= 0.05,
 "H10": all(A[m]["trace_ok"] == 1.0 and A[m]["tamper_detected"] == 1.0
            for m in V40_MODES),
 "H11": f["sign_acc"] >= A["no_serpentine"]["sign_acc"]
        - 0.10 * (1 - A["no_serpentine"]["sign_acc"]),
 "H12": (B["full"]["sign_acc"] >= B["no_correction"]["sign_acc"]
         + 0.50 * (1 - B["no_correction"]["sign_acc"])
         and B["foreign_frozen3"]["sign_acc"]
         >= B["no_correction"]["sign_acc"] - 0.01
         and B["foreign_frozen3"]["gate"] <= 0.10
         and B["sham"]["sign_acc"] <= B["no_correction"]["sign_acc"]
         + 0.25 * (B["full"]["sign_acc"]
                   - B["no_correction"]["sign_acc"])),
}
score = sum(H.values())
print(f"v4.0.0 {score}/12")
for m in V40_MODES:
    r = A[m]
    print(m, {k: round(r[k], 4) for k in
          ("sign_acc", "net", "sym_lr", "sym_ud", "gate",
           "crystal_frac", "est_err", "state_diff_max")})
print("B full/nocorr/foreign/sham", round(B["full"]["sign_acc"], 4),
      round(B["no_correction"]["sign_acc"], 4),
      round(B["foreign_frozen3"]["sign_acc"], 4),
      round(B["foreign_frozen3"]["gate"], 4),
      round(B["sham"]["sign_acc"], 4))
print(H)
json.dump({"score": int(score), "H": {k: bool(v) for k, v in H.items()},
           "A": A, "B": B},
          open("results_v4.0.0.json", "w"), indent=1)

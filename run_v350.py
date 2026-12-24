# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from symmetry_corrector import v35_one, V35_MODES, THIRDS

def agg(base, n=64):
    out = {}
    for m in V35_MODES:
        rows = [v35_one(base + i, m, observer=True) for i in range(n)]
        out[m] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
    return out

A, B = agg(20351000), agg(20352000)
f, no, sh = A["full"], A["no_correction"], A["sham"]
po, fg, fo = A["present_only"], A["foreign_gated"], A["foreign_open"]
H = {
 "H1": f["sign_acc"] >= no["sign_acc"] + 0.50 * (1 - no["sign_acc"]),
 "H2": f["net"] >= no["net"] + 0.30 * (1 - no["net"]),
 "H3": f["sign_acc"] >= sh["sign_acc"] + 0.50 * (1 - sh["sign_acc"]),
 "H4": fg["sign_acc"] >= po["sign_acc"] - 0.02,
 "H5": fo["sign_acc"] <= po["sign_acc"] - 0.10 * po["sign_acc"],
 "H6": f["sym_error"] <= 0.20 * no["sym_error"],
 "H7": f["trace_ok"] == 1.0 and f["tamper_detected"] == 1.0,
 "H8": bool(np.allclose(THIRDS, [0.3, 0.3, 0.3])) and abs(THIRDS.sum() - 0.9) < 1e-12,
 "H9": fg["gate"] <= 0.05 and f["gate"] >= 0.95,
 "H10": f["net"] >= A["rotating"]["net"] - 0.02,
 "H11": f["sign_acc"] >= A["symmetry_only"]["sign_acc"] - 0.05,
 "H12": (B["full"]["sign_acc"] >= B["no_correction"]["sign_acc"]
         + 0.50 * (1 - B["no_correction"]["sign_acc"])
         and B["full"]["trace_ok"] == 1.0),
}
score = sum(H.values())
print(f"v3.5.0 {score}/12")
for m in V35_MODES:
    r = A[m]
    print(m, {k: round(r[k], 4) for k in
          ("sign_acc", "kept", "lost", "net", "sym_error", "gate")})
print(H)
json.dump({"score": int(score), "H": {k: bool(v) for k, v in H.items()}, "A": A, "B": B},
          open("results_v3.5.0.json", "w"), indent=1)

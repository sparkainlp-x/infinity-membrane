# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from klein_frequency import v41_one, V41_MODES, spectrum

def agg(base, n=64):
    out = {}
    for m in V41_MODES:
        rows = [v41_one(base + i, m) for i in range(n)]
        out[m] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        out[m]["state_diff_max"] = float(np.max([r["state_diff"] for r in rows]))
        out[m]["deposit_max"] = float(np.max([r["deposit"] for r in rows]))
    return out

A, B = agg(20411000), agg(20412000)
SP = {t: spectrum(t) for t in ("klein", "torus", "plain")}
spec_dist = float(np.mean(np.abs(SP["klein"]["lambda"]
                                 - SP["torus"]["lambda"])))
k, nc = A["klein_full"], A["no_correction"]
fb, fnb = A["foreign_budget"], A["foreign_no_budget"]
best_other = max(A["torus_full"]["sign_acc"],
                 A["plain_full"]["sign_acc"])
H = {
 "H1": k["sign_acc"] >= nc["sign_acc"] + 0.50 * (1 - nc["sign_acc"]),
 "H2": (fb["sign_acc"] >= nc["sign_acc"] - 0.01
        and fb["deposit_max"] <= 0.20 + 1e-9),
 "H3": (fb["deposit"] <= 0.25 * fnb["deposit"]
        and (nc["sign_acc"] <= fnb["sign_acc"]
             or fb["sign_acc"] >= fnb["sign_acc"]
             + 0.25 * (nc["sign_acc"] - fnb["sign_acc"]))),
 "H4": (abs(SP["klein"]["gap"] - SP["torus"]["gap"]) <= 1e-6
        and SP["klein"]["gap"] >= SP["plain"]["gap"]
        + 0.50 * (SP["torus"]["gap"] - SP["plain"]["gap"])),
 "H5": (SP["klein"]["low_count"] > SP["torus"]["low_count"]
        and SP["klein"]["max"] < SP["torus"]["max"]
        and SP["klein"]["gap_degeneracy"]
        < SP["torus"]["gap_degeneracy"]
        and abs(SP["klein"]["mean"] - SP["torus"]["mean"]) < 1e-9),
 "H6": k["sign_acc"] >= best_other - 0.10 * (1 - best_other),
 "H7": (A["klein_corrupt"]["gate"] >= A["pooled_corrupt"]["gate"]
        + 0.25 * (1 - A["pooled_corrupt"]["gate"])),
 "H8": A["sham"]["sign_acc"] <= nc["sign_acc"] \
       + 0.25 * (k["sign_acc"] - nc["sign_acc"]),
 "H9": A["foreign_open"]["net"] <= 0.90 * nc["net"],
 "H10": (A["klein_obs"]["state_diff_max"] == 0.0
         and A["klein_obs"]["est_err"] <= 0.05),
 "H11": all(A[m]["trace_ok"] == 1.0 and A[m]["tamper_detected"] == 1.0
            for m in V41_MODES),
 "H12": (B["klein_full"]["sign_acc"]
         >= B["no_correction"]["sign_acc"]
         + 0.50 * (1 - B["no_correction"]["sign_acc"])
         and B["foreign_budget"]["sign_acc"]
         >= B["no_correction"]["sign_acc"] - 0.01
         and B["foreign_budget"]["deposit_max"] <= 0.20 + 1e-9
         and B["sham"]["sign_acc"] <= B["no_correction"]["sign_acc"]
         + 0.25 * (B["klein_full"]["sign_acc"]
                   - B["no_correction"]["sign_acc"])),
}
score = sum(H.values())
print(f"v4.1.0 {score}/12")
for t in ("klein", "torus", "plain"):
    s = SP[t]
    print(t, {kk: (round(v, 6) if isinstance(v, float) else v)
              for kk, v in s.items() if kk != "lambda"})
print("spectrum_dist_klein_torus", round(spec_dist, 6))
for m in V41_MODES:
    r = A[m]
    print(m, {kk: round(r[kk], 4) for kk in
          ("sign_acc", "net", "sym_lr", "sym_ud", "gate",
           "deposit", "crystal_frac", "est_err", "state_diff_max")})
print("B klein/nocorr/foreignB/sham",
      round(B["klein_full"]["sign_acc"], 4),
      round(B["no_correction"]["sign_acc"], 4),
      round(B["foreign_budget"]["sign_acc"], 4),
      round(B["foreign_budget"]["deposit_max"], 4),
      round(B["sham"]["sign_acc"], 4))
print(H)
json.dump({"score": int(score), "H": {kk: bool(v) for kk, v in H.items()},
           "spectrum": {t: {kk: v for kk, v in SP[t].items()
                            if kk != "lambda"} for t in SP},
           "spectrum_dist_klein_torus": spec_dist,
           "klein_lambda": [round(float(v), 6)
                            for v in SP["klein"]["lambda"]],
           "A": A, "B": B},
          open("results_v4.1.0.json", "w"), indent=1)

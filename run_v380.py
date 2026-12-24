# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from observer_noise import v38_one, V38_MODES

def agg(base, n=64):
    out = {}
    for m in V38_MODES:
        rows = [v38_one(base + i, m) for i in range(n)]
        out[m] = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        out[m]["state_diff_max"] = float(np.max([r["state_diff"] for r in rows]))
        out[m]["net_diff_max"] = float(np.max([r["net_diff"] for r in rows]))
    return out

A, B = agg(20381000), agg(20382000)
obs = [m for m in V38_MODES if m not in ("no_observer", "leaky")]
no = A["no_observer"]
H = {
 "H1": all(A[m]["state_diff_max"] == 0.0 for m in obs),
 "H2": all(A[m]["net_diff_max"] == 0.0 for m in obs),
 "H3": A["obs_s0"]["est_err"] == 0.0,
 "H4": A["obs_s10"]["est_acc"] <= A["obs_s01"]["est_acc"]
       - 0.25 * (A["obs_s01"]["est_acc"] - 0.5),
 "H5": A["denoised_s10"]["est_acc"] >= A["obs_s10"]["est_acc"]
       + 0.50 * (A["obs_s01"]["est_acc"] - A["obs_s10"]["est_acc"]),
 "H6": A["sham_obs"]["est_acc"] <= 0.60 and
       A["sham_obs"]["est_acc"] <= A["obs_s03"]["est_acc"]
       - 0.50 * (A["obs_s03"]["est_acc"] - 0.5),
 "H7": A["leaky"]["state_diff"] >= 0.05,
 "H8": A["leaky"]["net"] <= 0.90 * no["net"],
 "H9": A["obs_s03"]["est_err"] <= 0.05,
 "H10": (A["obs_s0"]["est_acc"] >= A["obs_s03"]["est_acc"]
         >= A["obs_s06"]["est_acc"] >= A["obs_s10"]["est_acc"]),
 "H11": (A["obs_s10"]["est_sym"] >= no["sym_error"] + 0.20 and
         A["denoised_s10"]["est_sym"] <= A["obs_s10"]["est_sym"]
         - 0.50 * (A["obs_s10"]["est_sym"] - no["sym_error"])),
 "H12": (all(B[m]["state_diff_max"] == 0.0 for m in obs) and
         B["obs_s10"]["est_acc"] <= B["obs_s01"]["est_acc"]
         - 0.25 * (B["obs_s01"]["est_acc"] - 0.5)),
}
score = sum(H.values())
print(f"v3.8.0 {score}/12")
for m in V38_MODES:
    r = A[m]
    print(m, {k: round(r[k], 4) for k in
          ("sign_acc", "net", "est_acc", "est_err", "est_sym",
           "state_diff", "state_diff_max")})
print("B est s01/s10", round(B["obs_s01"]["est_acc"], 4),
      round(B["obs_s10"]["est_acc"], 4))
print(H)
json.dump({"score": int(score), "H": {k: bool(v) for k, v in H.items()},
           "A": A, "B": B},
          open("results_v3.8.0.json", "w"), indent=1)

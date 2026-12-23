# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from binaural import (beat_estimate, membrane_plv, ring_voltage_corr,
                      validate_binaural)

SETS = {"A": list(range(11110000, 11110096)),
        "B": list(range(11120000, 11120096))}
out = {}
for name, seeds in SETS.items():
    r = {}
    r["beat"] = {str(d): float(np.mean([beat_estimate(d, seed=s, noise=0.05)["beat_hz"] for s in seeds[:24]])) for d in (4, 10, 20, 40)}
    r["mono_power"] = float(np.mean([beat_estimate(0, seed=s, noise=0.05)["peak_power_frac"] for s in seeds[:24]]))
    r["beat10_power"] = float(np.mean([beat_estimate(10, seed=s, noise=0.05)["peak_power_frac"] for s in seeds[:24]]))
    r["carrier100"] = float(np.mean([beat_estimate(10, fc_hz=100, seed=s, noise=0.05)["beat_hz"] for s in seeds[:24]]))
    r["carrier400"] = float(np.mean([beat_estimate(10, fc_hz=400, seed=s, noise=0.05)["beat_hz"] for s in seeds[:24]]))
    r["plv_coupled10"] = float(np.mean([membrane_plv(s, delta_hz=10, coupling=2.0) for s in seeds]))
    r["plv_uncoupled10"] = float(np.mean([membrane_plv(s, delta_hz=10, coupling=0.0) for s in seeds]))
    r["plv_delta4"] = float(np.mean([membrane_plv(s, delta_hz=4, coupling=2.0) for s in seeds]))
    r["plv_delta40"] = float(np.mean([membrane_plv(s, delta_hz=40, coupling=2.0) for s in seeds]))
    r["ring_sym_10uv"] = float(np.mean([ring_voltage_corr(s, source_uv=10) for s in seeds]))
    r["ring_sym_50uv"] = float(np.mean([ring_voltage_corr(s, source_uv=50) for s in seeds]))
    r["ring_sym_proj"] = float(np.mean([ring_voltage_corr(s, source_uv=50, projection=True) for s in seeds]))
    r["ring_asym"] = float(np.mean([ring_voltage_corr(s, source_uv=50, symmetric=False) for s in seeds]))
    r["ring_asym_proj"] = float(np.mean([ring_voltage_corr(s, source_uv=50, symmetric=False, projection=True) for s in seeds]))
    out[name] = r

# observer
base = ring_voltage_corr(11110000)
seen = []
def hook(view):
    seen.append(view.copy())
    try:
        view[0] = 999.0
        seen.append("WRITE_ALLOWED")
    except ValueError:
        seen.append("write_raises")
with_obs = ring_voltage_corr(11110000, observer_hook=hook)
out["observer_diff"] = abs(base - with_obs)
out["observer_write"] = seen[-1]
out["validator"] = {
    "accept": validate_binaural({"volume_dbfs": -20, "flash_hz": 0})[0],
    "entrainment": validate_binaural({"entrainment_claim": True})[0],
    "volume": validate_binaural({"volume_dbfs": 0})[0],
    "flash": validate_binaural({"flash_hz": 10})[0],
    "stimulation": validate_binaural({"stimulation": True})[0],
}

def score(r):
    return {
        "H1": all(abs(r["beat"][str(d)] - d) <= 0.5 for d in (4, 10, 20, 40)),
        "H2": r["mono_power"] < 0.10 and r["beat10_power"] > 0.40,
        "H3": abs(r["carrier100"] - r["carrier400"]) <= 0.5,
        "H4": r["plv_coupled10"] > r["plv_uncoupled10"] + 0.20,
        "H5": r["plv_coupled10"] > r["plv_delta40"] + 0.20 and r["plv_coupled10"] > r["plv_delta4"] + 0.20,
        "H6": r["ring_sym_50uv"] >= r["ring_sym_10uv"] - 0.01,
        "H7": r["ring_asym_proj"] < r["ring_asym"] - 0.02,
        "H8": r["ring_sym_proj"] > r["ring_sym_50uv"] + 0.02,
    }
out["scores"] = {k: score(out[k]) for k in SETS}
out["scores"]["H9"] = out["observer_diff"] == 0.0 and out["observer_write"] == "write_raises"
out["scores"]["H10"] = out["validator"] == {"accept": True, "entrainment": False, "volume": False, "flash": False, "stimulation": False}
passed = sum(1 for h in [f"H{i}" for i in range(1, 11)]
             if (out["scores"]["A"].get(h, out["scores"].get(h))
                 and out["scores"]["B"].get(h, out["scores"].get(h))))
out["passed_both"] = passed
print(json.dumps(out, indent=1))
with open("results_v1.1.0.json", "w") as f:
    json.dump(out, f, indent=1)

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.0.0 voltage, frozen prereg, fresh seeds."""
import json
import numpy as np
from voltage import arm, run, validate_voltage

SETS = {"A": [10110000 + i for i in range(96)],
        "B": [10120000 + i for i in range(96)]}
ARMS = {
    "src10": dict(source_uv=10.0),
    "canon50": dict(),
    "src100": dict(source_uv=100.0),
    "src1mv": dict(source_uv=1000.0),
    "ze200k_zin1g": dict(z_e=200e3, z_in=1e9),
    "ze200k_zin1m": dict(z_e=200e3, z_in=1e6),
    "ze5k_zin1m": dict(z_e=5e3, z_in=1e6),
    "adc12": dict(bits=12),
    "adc16": dict(bits=16),
    "adc24": dict(bits=24),
    "clip_gain1000_off100mv": dict(gain=1000.0, offset_mv=100.0),
    "sym_noproj": dict(symmetric=True),
    "sym_C6proj": dict(symmetric=True, projection=True),
    "asym_noproj": dict(),
    "asym_C6proj": dict(projection=True),
    "cmrr60": dict(cmrr_db=60.0),
    "cmrr110": dict(cmrr_db=110.0),
}


def main():
    out = {}
    for name, seeds in SETS.items():
        r = {k: arm(seeds, **kw) for k, kw in ARMS.items()}
        c = lambda k: r[k]["corr"]
        seen = []
        base = run(seeds[0])
        obs = run(seeds[0],
                  observer_hook=lambda v: seen.append(v.copy()))
        diff = abs(base["corr"] - obs["corr"])
        raised = False
        try:
            v = np.zeros(2); v.flags.writeable = False; v[0] = 1
        except ValueError:
            raised = True
        h = {
            "H1": c("canon50") > c("src10") + 0.02,
            "H2": abs(c("src1mv") - c("src100")) < 0.01,
            "H3": c("ze200k_zin1g") > c("ze200k_zin1m") + 0.02,
            "H4": c("ze200k_zin1m") < c("ze5k_zin1m") - 0.02,
            "H5": c("adc24") > c("adc12") + 0.02,
            "H6": abs(c("adc24") - c("adc16")) < 0.01,
            "H7": (r["clip_gain1000_off100mv"]["clip_frac"] > 0.90
                   and c("clip_gain1000_off100mv") < c("canon50") - 0.02),
            "H8": (c("sym_C6proj") > c("sym_noproj") + 0.02
                   and c("asym_C6proj") < c("asym_noproj") - 0.02),
            "H9": c("cmrr60") < c("cmrr110") - 0.02,
            "H10": (diff == 0.0 and raised and len(seen) == 1
                    and validate_voltage({})[0]
                    and not validate_voltage(
                        {"applied_voltage_v": 1})[0]
                    and not validate_voltage(
                        {"stimulation_voltage_v": 1})[0]
                    and not validate_voltage(
                        {"stimulation_current_ma": 1})[0]
                    and not validate_voltage(
                        {"mode": "stimulation"})[0]),
        }
        out[name] = {"arms": r, "hypotheses": h,
                     "pass": sum(h.values()), "observer_diff": diff}
        print(name, out[name]["pass"], "/10",
              {k: round(v["corr"], 3) for k, v in r.items()})
        print(" ", h)
        print("  electrode_rms_uv", round(r["canon50"]
              ["electrode_rms_uv"], 2),
              "noise_floor_uv", round(r["canon50"]
              ["noise_floor_uv"], 3),
              "johnson5k", round(r["canon50"]["johnson_uv"], 3),
              "lsb12/16/24", [round(r[k]["lsb_uv"], 3)
                               for k in ("adc12", "adc16", "adc24")],
              "clip", round(r["clip_gain1000_off100mv"]
                            ["clip_frac"], 3))
    json.dump(out, open("results_v1.0.0.json", "w"), indent=1)


if __name__ == "__main__":
    main()

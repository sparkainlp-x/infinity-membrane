# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import brain_water as bw

def score(seeds):
    a = {m: bw.arm(seeds, medium=m)
         for m in ("dry", "tap", "saline", "seawater", "gated", "open")}
    k4 = bw.arm(seeds, medium="saline", k=4)
    thick = bw.arm(seeds, medium="saline", thickness=3.0)
    dried = bw.arm(seeds, medium="saline", drying=3.0)
    diff = bw.arm(seeds, medium="saline", differential=True)
    # observer
    base = bw.run(seeds[0], medium="saline")
    write_raises = []
    def hook(v):
        try:
            v[0] = 1.0; write_raises.append(False)
        except ValueError:
            write_raises.append(True)
    obs = bw.run(seeds[0], medium="saline", observer_hook=hook)
    write_raises = bool(write_raises and write_raises[0])
    ok_passive, _ = bw.validate_safety({"medium": "saline"})
    ok_stim, _ = bw.validate_safety({"stimulation_current_ma": 2})
    ok_dc, _ = bw.validate_safety({"patient_aux_dc_ua": 50})
    H = {
        "H1_saline_gt_dry": a["saline"]["corr"] > a["dry"]["corr"] + 0.05,
        "H2_saline_gt_tap": a["saline"]["corr"] > a["tap"]["corr"] + 0.02,
        "H3_seawater_shunt": a["seawater"]["corr"] < a["saline"]["corr"] - 0.02,
        "H4_gated_gt_open": a["gated"]["corr"] > a["open"]["corr"] + 0.02,
        "H5_more_electrodes": a["saline"]["corr"] > k4["corr"] + 0.05,
        "H6_thick_worse": thick["corr"] < a["saline"]["corr"] - 0.02,
        "H7_drying_worse": dried["corr"] < a["saline"]["corr"] - 0.02,
        "H8_differential_snr": diff["snr_db"] > a["saline"]["snr_db"] + 3,
        "H9_observer": abs(base["corr"] - obs["corr"]) == 0.0 and write_raises,
        "H10_safety_validator": ok_passive and not ok_stim and not ok_dc,
    }
    return {"arms": a, "k4": k4, "thick": thick, "dried": dried,
            "differential": diff, "H": H,
            "pass": int(sum(H.values())), "total": len(H)}

if __name__ == "__main__":
    out = {}
    for name, base in (("A", 8810000), ("B", 8820000)):
        out[name] = score([base + i for i in range(96)])
        print(name, out[name]["pass"], "/", out[name]["total"],
              {k: round(v["corr"], 3) for k, v in out[name]["arms"].items()},
              out[name]["H"])
    json.dump(out, open("results_v0.8.0.json", "w"), indent=1)

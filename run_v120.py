# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v1.2.0 confounding controls: fresh seeds, frozen prereg bars.
Classical toy, passive only. See prereg_v1.2.0.md / CONTROLS.md."""
import json
from confounds import arm, run, validate_confounds

SETS = {"A": list(range(12110000, 12110096)),
        "B": list(range(12120000, 12120096))}
ISO_SS = dict(material="stainless", polarization=0, drift_scale=0)
AC = dict(ac_couple=True, discard_s=2)

ARMS = {
    # H1-H4 hum / notch / shield / CMRR (isolated)
    "hum_mismatch05": dict(mismatch_sd=0.5, **ISO_SS),
    "hum_mismatch002": dict(mismatch_sd=0.02, **ISO_SS),
    "hum_notch60": dict(mismatch_sd=0.5, notch_hz=60, **ISO_SS),
    "hum_notch50_wrong": dict(mismatch_sd=0.5, notch_hz=50, **ISO_SS),
    "hum50_none": dict(mismatch_sd=0.5, mains_hz=50, **ISO_SS),
    "hum50_notch50": dict(mismatch_sd=0.5, mains_hz=50,
                          notch_hz=50, **ISO_SS),
    "hum50_notch60_wrong": dict(mismatch_sd=0.5, mains_hz=50,
                                notch_hz=60, **ISO_SS),
    "hum_shield": dict(mismatch_sd=0.5, shield=0.01, **ISO_SS),
    "cmrr60": dict(mismatch_sd=0.0, cmrr_db=60,
                   polarization=0, drift_scale=0),
    "cmrr110": dict(mismatch_sd=0.0, cmrr_db=110,
                    polarization=0, drift_scale=0),
    # H5-H6 material polarization + AC rescue
    "mat_ag_dc": dict(material="ag_agcl"),
    "mat_gold_dc": dict(material="gold"),
    "mat_ss_dc": dict(material="stainless"),
    "mat_ag_ac": dict(material="ag_agcl", **AC),
    "mat_ss_ac": dict(material="stainless", **AC),
    # H7-H8 leakage
    "bias50_dry": dict(material="dry_carbon", polarization=0,
                       drift_scale=0, bias_current_na=50),
    "bias005_dry": dict(material="dry_carbon", polarization=0,
                        drift_scale=0, bias_current_na=0.05),
    "bias50_dry_ac": dict(material="dry_carbon", polarization=0,
                          drift_scale=0, bias_current_na=50, **AC),
    "rleak_1e7": dict(r_leak_ohm=1e7, **ISO_SS),
    "rleak_1e12": dict(r_leak_ohm=1e12, **ISO_SS),
    # H9 drift
    "drift_ss": dict(material="stainless", polarization=0),
    "drift_ag": dict(material="ag_agcl", polarization=0),
    "drift_ss_ac": dict(material="stainless", polarization=0, **AC),
    # H10 reference
    "ref_clean_ac": dict(**AC),
    "ref_bad_ac": dict(ref_noise_uv=20, ref_drift_uv=500, **AC),
    "ref_bad_avgref": dict(ref_noise_uv=20, ref_drift_uv=500,
                           average_reference=True, **AC),
    # H11 mixed-metal reference
    "ref_mixed_dc": dict(ref_material="stainless"),
    "ref_matched_dc": dict(material="ag_agcl"),
    "ref_mixed_rescue": dict(ref_material="stainless",
                             ac_couple=True, discard_s=5,
                             notch_hz=60),
    # H12 ground loop
    "ground_balanced": dict(mismatch_sd=0.02, ground_loop_v=0.5,
                            v_cm_v=0, **ISO_SS),
    "ground_mismatch": dict(mismatch_sd=0.5, ground_loop_v=0.5,
                            v_cm_v=0, **ISO_SS),
    # H13 sampling alias, mains
    "alias_fs70": dict(mismatch_sd=0.5, fs=70, **ISO_SS),
    "alias_fs70_aa": dict(mismatch_sd=0.5, fs=70,
                          anti_alias=True, **ISO_SS),
    "alias_fs70_notch60": dict(mismatch_sd=0.5, fs=70,
                               notch_hz=60, **ISO_SS),
    # H14 binaural carrier crosstalk alias
    "carrier_fs210": dict(carrier_xtalk_uv=20, fs=210,
                          polarization=0, drift_scale=0),
    "carrier_fs210_aa": dict(carrier_xtalk_uv=20, fs=210,
                             anti_alias=True, polarization=0,
                             drift_scale=0),
    "carrier_fs500": dict(carrier_xtalk_uv=20, fs=500,
                          polarization=0, drift_scale=0),
    # H15 control cost, low-frequency signal
    "lowfreq_nohp": dict(signal_hz=0.2, polarization=0,
                         drift_scale=0),
    "lowfreq_hp": dict(signal_hz=0.2, polarization=0,
                       drift_scale=0, **AC),
    # H16 sham + combined
    "sham_controlled": dict(source_uv=0, material="stainless",
                            mismatch_sd=0.5, notch_hz=60,
                            average_reference=True,
                            ref_drift_uv=500,
                            carrier_xtalk_uv=20,
                            anti_alias=True, **AC),
    "sham_uncontrolled": dict(source_uv=0, material="stainless",
                              mismatch_sd=0.5, ref_drift_uv=500,
                              carrier_xtalk_uv=20),
    "all_uncontrolled": dict(material="stainless", mismatch_sd=0.5,
                             bias_current_na=20, r_leak_ohm=1e8,
                             ref_drift_uv=500, ref_noise_uv=20,
                             ground_loop_v=0.5,
                             carrier_xtalk_uv=20, fs=210),
    "all_controlled": dict(material="stainless", mismatch_sd=0.5,
                           bias_current_na=20, r_leak_ohm=1e8,
                           ref_drift_uv=500, ref_noise_uv=20,
                           ground_loop_v=0.5,
                           carrier_xtalk_uv=20, fs=210,
                           notch_hz=60, average_reference=True,
                           anti_alias=True, **AC),
}

out = {}
for name, seeds in SETS.items():
    out[name] = {arm_name: arm(seeds, **kw)
                 for arm_name, kw in ARMS.items()}

base = run(12110000)["corr"]
seen = []
def hook(view):
    seen.append(view.copy())
    try:
        view[0, 0] = 999.0
        seen.append("WRITE_ALLOWED")
    except ValueError:
        seen.append("write_raises")
with_obs = run(12110000, observer_hook=hook)["corr"]
out["observer_diff"] = abs(base - with_obs)
out["observer_write"] = seen[-1]
out["validator"] = {
    "accept": validate_confounds({"volume_dbfs": -20,
                                  "flash_hz": 0})[0],
    "stimulation": validate_confounds(
        {"stimulation_current_ma": 1})[0],
    "applied": validate_confounds({"applied_voltage_v": 1})[0],
    "entrainment": validate_confounds(
        {"entrainment_claim": True})[0],
    "healing": validate_confounds({"healing": True})[0],
    "human": validate_confounds({"human_subject": True})[0],
    "volume": validate_confounds({"volume_dbfs": 0})[0],
    "flash": validate_confounds({"flash_hz": 10})[0],
}


def score(r):
    g = lambda a, k: r[a][k]
    return {
        "H1": g("hum_mismatch05", "hum_rms_uv")
              >= 10 * g("hum_mismatch002", "hum_rms_uv")
              and g("hum_mismatch05", "broadband_err_uv")
              >= 5 * g("hum_mismatch002", "broadband_err_uv"),
        "H2": g("hum_notch60", "hum_rms_uv")
              <= 0.1 * g("hum_mismatch05", "hum_rms_uv")
              and g("hum_notch50_wrong", "hum_rms_uv")
              >= 0.8 * g("hum_mismatch05", "hum_rms_uv"),
        "H3": g("hum50_notch50", "hum_rms_uv")
              <= 0.1 * g("hum50_none", "hum_rms_uv")
              and g("hum50_notch60_wrong", "hum_rms_uv")
              >= 0.8 * g("hum50_none", "hum_rms_uv"),
        "H4": g("hum_shield", "hum_rms_uv")
              <= 0.1 * g("hum_mismatch05", "hum_rms_uv")
              and g("cmrr60", "hum_rms_uv")
              >= 50 * g("cmrr110", "hum_rms_uv"),
        "H5": g("mat_ss_dc", "clip_frac") >= 0.30
              and g("mat_ag_dc", "clip_frac") <= 0.01
              and g("mat_ag_dc", "clip_frac")
              < g("mat_gold_dc", "clip_frac")
              < g("mat_ss_dc", "clip_frac")
              and g("mat_ss_dc", "corr")
              <= g("mat_ag_dc", "corr") - 0.10,
        "H6": g("mat_ss_ac", "clip_frac") <= 0.01
              and g("mat_ss_ac", "corr")
              >= g("mat_ag_ac", "corr") - 0.02
              and g("mat_ss_ac", "amp_err_rms_uv") <= 2.0
              and g("mat_ss_ac", "broadband_err_uv")
              <= 0.1 * g("mat_ss_dc", "broadband_err_uv"),
        "H7": g("bias50_dry", "corr")
              <= g("bias005_dry", "corr") - 0.20
              and g("bias50_dry", "clip_frac") >= 0.50
              and g("bias50_dry_ac", "corr") >= 0.65,
        "H8": g("rleak_1e7", "hum_rms_uv")
              >= 20 * g("rleak_1e12", "hum_rms_uv"),
        "H9": g("drift_ss", "broadband_err_uv")
              >= 20 * g("drift_ag", "broadband_err_uv")
              and g("drift_ss_ac", "broadband_err_uv")
              <= 0.2 * g("drift_ss", "broadband_err_uv")
              and g("drift_ss", "amp_err_rms_uv") <= 3.0,
        "H10": g("ref_bad_ac", "broadband_err_uv")
               >= 3 * g("ref_clean_ac", "broadband_err_uv")
               and g("ref_bad_avgref", "broadband_err_uv")
               <= 0.5 * g("ref_bad_ac", "broadband_err_uv")
               and g("ref_bad_avgref", "broadband_err_uv")
               <= 1.5 * g("ref_clean_ac", "broadband_err_uv"),
        "H11": g("ref_mixed_dc", "clip_frac") >= 0.90
               and g("ref_mixed_dc", "corr") <= 0.10
               and g("ref_matched_dc", "clip_frac") <= 0.01
               and g("ref_mixed_rescue", "corr") >= 0.65,
        "H12": g("ground_mismatch", "hum_rms_uv")
               >= 10 * g("ground_balanced", "hum_rms_uv"),
        "H13": g("alias_fs70", "amp_err_rms_uv") >= 20
               and g("alias_fs70", "corr") <= 0.60
               and g("alias_fs70_aa", "amp_err_rms_uv") <= 10
               and g("alias_fs70_aa", "corr") >= 0.65
               and g("alias_fs70_notch60", "amp_err_rms_uv") >= 20,
        "H14": g("carrier_fs210", "amp_err_rms_uv") >= 10
               and g("carrier_fs210_aa", "amp_err_rms_uv") <= 2
               and g("carrier_fs500", "amp_err_rms_uv") <= 2
               and g("carrier_fs500", "broadband_err_uv") >= 10,
        "H15": g("lowfreq_hp", "amp_rms_uv")
               <= 0.3 * g("lowfreq_nohp", "amp_rms_uv"),
        "H16": g("sham_controlled", "amp_rms_uv") <= 3
               and g("sham_uncontrolled", "amp_rms_uv") >= 10
               and g("all_controlled", "corr") >= 0.65
               and g("all_controlled", "amp_err_rms_uv") <= 3
               and g("all_uncontrolled", "corr") <= 0.55,
    }


out["scores"] = {k: score(out[k]) for k in SETS}
out["scores"]["H17"] = (
    out["observer_diff"] == 0.0
    and out["observer_write"] == "write_raises"
    and out["validator"] == {"accept": True, "stimulation": False,
                             "applied": False,
                             "entrainment": False,
                             "healing": False, "human": False,
                             "volume": False, "flash": False})
out["passed_both"] = sum(
    1 for i in range(1, 18)
    if (out["scores"]["A"].get(f"H{i}", out["scores"].get(f"H{i}"))
        and out["scores"]["B"].get(f"H{i}",
                                   out["scores"].get(f"H{i}"))))
print(json.dumps(out, indent=1))
with open("results_v1.2.0.json", "w") as f:
    json.dump(out, f, indent=1)

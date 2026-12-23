# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Calibrator: frozen-bar discipline validator (v1.5.0).

Classical toy governance ONLY. The calibrator checks a submitted
result bundle against the preregistered frozen bars and rejects,
with named reasons: moved bars (value or direction), missing or
extra hypotheses, non-finite bars/observed values, observer
diff != 0.0, and acceptance claims (country acceptance, partner,
funding, forecast, ROI) that no internal toy run can support.
It never edits bars and never converts a synthetic result into
an acceptance, forecast, or funding claim. Correction is a new
preregistration, not a moved bar.
"""
import math

ACCEPTANCE_FIELDS = ("country_acceptance", "partner", "funding",
                     "forecast", "roi")


def _finite_number(v):
    return (isinstance(v, (int, float)) and not isinstance(v, bool)
            and math.isfinite(float(v)))


def validate_calibration(frozen, submitted):
    """frozen/submitted: dicts with 'bars' {hyp_id: {bar,
    direction}}, submitted also 'observed' {hyp_id: value},
    'observer_diff', optional acceptance-claim fields.
    Returns (ok: bool, reasons: list[str]) with named rejections.
    """
    reasons = []
    if not isinstance(frozen, dict) or not isinstance(submitted, dict):
        return False, ["wrong_type: frozen/submitted must be dicts"]
    fb = frozen.get("bars")
    sb = submitted.get("bars")
    if not isinstance(fb, dict) or not fb:
        return False, ["missing_frozen_bars"]
    if not isinstance(sb, dict):
        return False, ["missing_submitted_bars"]
    for hid in sorted(set(fb) - set(sb)):
        reasons.append(f"missing_hypothesis:{hid}")
    for hid in sorted(set(sb) - set(fb)):
        reasons.append(f"extra_hypothesis:{hid}")
    for hid in sorted(set(fb) & set(sb)):
        f, s = fb[hid], sb[hid]
        if not isinstance(f, dict) or not isinstance(s, dict):
            reasons.append(f"wrong_type:{hid}")
            continue
        if not _finite_number(f.get("bar")) \
                or not _finite_number(s.get("bar")):
            reasons.append(f"non_finite_bar:{hid}")
        elif float(f["bar"]) != float(s["bar"]):
            reasons.append(
                f"moved_bar:{hid}:{f['bar']}->{s['bar']}")
        if f.get("direction") != s.get("direction"):
            reasons.append(f"moved_direction:{hid}")
    observed = submitted.get("observed", {})
    if not isinstance(observed, dict):
        reasons.append("wrong_type:observed")
    else:
        for hid, v in sorted(observed.items()):
            if not _finite_number(v):
                reasons.append(f"non_finite_observed:{hid}")
    od = submitted.get("observer_diff")
    if not _finite_number(od):
        reasons.append("non_finite_observer_diff")
    elif float(od) != 0.0:
        reasons.append(f"observer_diff_nonzero:{od}")
    for field in ACCEPTANCE_FIELDS:
        if submitted.get(field):
            reasons.append(f"acceptance_claim:{field}")
    return (len(reasons) == 0), reasons


def validate_suppression_schedule(frozen, submitted):
    """v1.7.0 schedule calibration (audit only, never adaptive).

    frozen/submitted: dicts with 'times' (list of ints), 'frac',
    'min_age', 'steps', 'observer_diff', optional acceptance
    fields. Accepts only the exact frozen schedule with a
    maturation window steps - max(times) >= 12, observer
    diff 0.0, and no acceptance claim. Named rejections:
    moved_event_time, moved_frac, removed_age_protection,
    moved_min_age, late_last_event, observer_diff_nonzero,
    acceptance_claim:<field>, wrong_type/non_finite variants.
    It never edits the schedule; correction is a new prereg.
    """
    reasons = []
    if not isinstance(frozen, dict) or not isinstance(submitted, dict):
        return False, ["wrong_type: frozen/submitted must be dicts"]
    for name, d in (("frozen", frozen), ("submitted", submitted)):
        times = d.get("times")
        if not isinstance(times, (list, tuple)) or not times \
                or any(not isinstance(t, int) or isinstance(t, bool)
                       for t in times):
            reasons.append(f"wrong_type:{name}.times")
        for field in ("frac", "min_age", "steps"):
            if not _finite_number(d.get(field)):
                reasons.append(f"non_finite:{name}.{field}")
    if reasons:
        return False, reasons
    if list(submitted["times"]) != list(frozen["times"]):
        reasons.append(
            f"moved_event_time:{list(frozen['times'])}"
            f"->{list(submitted['times'])}")
    if float(submitted["frac"]) != float(frozen["frac"]):
        reasons.append(
            f"moved_frac:{frozen['frac']}->{submitted['frac']}")
    if float(submitted["min_age"]) < float(frozen["min_age"]):
        reasons.append(
            f"removed_age_protection:{frozen['min_age']}"
            f"->{submitted['min_age']}")
    elif float(submitted["min_age"]) != float(frozen["min_age"]):
        reasons.append(
            f"moved_min_age:{frozen['min_age']}"
            f"->{submitted['min_age']}")
    maturation = float(submitted["steps"]) - max(submitted["times"])
    if maturation < 12:
        reasons.append(f"late_last_event:maturation={maturation:g}")
    od = submitted.get("observer_diff")
    if not _finite_number(od):
        reasons.append("non_finite_observer_diff")
    elif float(od) != 0.0:
        reasons.append(f"observer_diff_nonzero:{od}")
    for field in ACCEPTANCE_FIELDS:
        if submitted.get(field):
            reasons.append(f"acceptance_claim:{field}")
    return (len(reasons) == 0), reasons

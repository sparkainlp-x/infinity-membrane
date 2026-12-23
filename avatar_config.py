# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Validator for Universal Avatar Frame configs (schema 0.1-draft).

Ground truth is the measured Infinity Membrane core (infinity.py):
- ellipse weights sum to ellipse_total, canonical 0.9 -- NOT 1.0.
  ellipse_weights(t, total=0.9, ecc=0.8): each weight in
  [0.06, 0.54]; locked-after-one-cycle allocation is equal
  thirds of the total (0.30 / 0.30 / 0.30 at total 0.9).
- crystallization is a fraction in [0, 1]: canonical gated mean
  ~0.87 (v0.5.0), spawn_theta 0.60, event theta 0.55, browser
  demo: >=0.85 confident, >=0.60 forming, below = ask a human.
  A human-escalation threshold of 0.40 therefore sits below the
  forming band and would let a low-confidence state perform.
- generation depth: the core has no generation cap parameter;
  recursion is bounded by bubble_cap (bmax). A config cap of 0
  means self-recreation is OFF (initial bubbles only), which is
  a legitimate governance choice only if stated explicitly.

Classical toy / governed software character only. No claim of
consciousness, felt empathy, or autonomous cultural authority.
"""
import json
import math
import sys

ELLIPSE_TOTAL_CANONICAL = 0.9
CRYST_FORMING = 0.60       # spawn_theta / browser "forming" floor
CRYST_CONFIDENT = 0.85     # browser "confident" floor
CRYST_EVENT = 0.55         # EVENT_THETA in infinity.py
REQUIRED_AUDIT_FIELDS = {
    "performance_id", "timestamp_utc", "language", "script_version",
    "cultural_authority_approver", "human_operator_approver",
    "approval_expires_at", "crystallization_score",
    "escalated_to_human",
}
REQUIRED_PROHIBITED = {"medical", "financial", "safety"}


def _is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(v)


def validate_avatar_config(cfg):
    """Return {valid, performance_ready, errors, warnings, derived}.

    valid = schema/governance consistent. performance_ready =
    valid AND story packs approved with versions (a draft config
    with pending cultural approval is valid but must not perform).
    """
    errors, warnings = [], []
    if not isinstance(cfg, dict):
        return {"valid": False, "performance_ready": False,
                "errors": ["config must be a JSON object"],
                "warnings": [], "derived": {}}

    if cfg.get("schema_version") != "0.1-draft":
        errors.append("schema_version must be '0.1-draft'")
    if not str(cfg.get("idea", "")).strip():
        errors.append("idea is required")

    ctx = cfg.get("context") or {}
    langs = ctx.get("languages_supported") or []
    if not langs:
        errors.append("context.languages_supported is required")
    for key in ("default_language", "fallback_language"):
        if ctx.get(key) and langs and ctx[key] not in langs:
            errors.append(f"context.{key} not in languages_supported")
    acc = ctx.get("accessibility") or {}
    for key in ("captions", "plain_language", "large_text",
                "audio_option"):
        if acc.get(key) is not True:
            warnings.append(f"accessibility.{key} is not true")

    culture = cfg.get("culture") or {}
    if culture.get("authority_approval_required") is not True:
        errors.append("culture.authority_approval_required must "
                      "be true")
    packs = culture.get("story_packs") or {}
    packs_ready = bool(langs)
    for lang in langs:
        pack = packs.get(lang)
        if not isinstance(pack, dict):
            errors.append(f"culture.story_packs.{lang} missing")
            packs_ready = False
        elif pack.get("status") != "approved" \
                or not pack.get("version"):
            packs_ready = False
            warnings.append(
                f"story pack {lang} not approved/versioned "
                f"(status={pack.get('status')!r}) -- draft only, "
                "must not perform publicly")

    persona = cfg.get("persona") or {}
    if not str(persona.get("name", "")).strip():
        errors.append("persona.name is required")
    if persona.get("autonomy_disclosure_required") is not True:
        errors.append("persona.autonomy_disclosure_required must "
                      "be true")
    if persona.get("visual_asset_ref"):
        warnings.append("persona.visual_asset_ref is an opaque "
                        "reference -- resolve it to an approved "
                        "asset before performance")

    portal = cfg.get("portal") or {}
    if portal.get("mode") not in ("gated", "open", "none"):
        errors.append("portal.mode must be gated/open/none")
    elif portal["mode"] != "gated":
        warnings.append("portal.mode is not gated -- open portals "
                        "collapse crystallization as measured; "
                        "none removes aligned help")
    if portal.get("mode") == "gated" \
            and portal.get("aligned_help_only") is not True:
        errors.append("gated portal requires "
                      "aligned_help_only=true")
    esc = portal.get("human_escalation") or {}
    thr = esc.get("min_threshold")
    if esc.get("enabled") is not True:
        errors.append("portal.human_escalation.enabled must be true")
    if esc.get("metric") != "crystallization":
        errors.append("human_escalation.metric must be "
                      "'crystallization'")
    if not _is_num(thr) or not 0.0 <= thr <= 1.0:
        errors.append("human_escalation.min_threshold must be a "
                      "crystallization fraction in [0, 1]")
    elif thr < CRYST_FORMING:
        warnings.append(
            f"min_threshold {thr} is below the forming/spawn "
            f"floor {CRYST_FORMING} (event theta {CRYST_EVENT}, "
            f"confident {CRYST_CONFIDENT}, canonical mean ~0.87) "
            "-- low-confidence states would perform instead of "
            "escalating to a human; 0.60 recommended")
    if esc.get("on_below_threshold") != "refuse_and_ask_human":
        errors.append("on_below_threshold must be "
                      "'refuse_and_ask_human'")

    core = cfg.get("core") or {}
    mpb = core.get("membranes_per_bubble")
    cap = core.get("bubble_cap")
    active = core.get("active_bubbles")
    for name, val in (("membranes_per_bubble", mpb),
                      ("bubble_cap", cap), ("active_bubbles", active)):
        if not isinstance(val, int) or isinstance(val, bool) \
                or val < 1:
            errors.append(f"core.{name} must be a positive integer")
    if isinstance(cap, int) and isinstance(active, int) \
            and active > cap:
        errors.append("core.active_bubbles exceeds bubble_cap")

    gen_cap = core.get("generation_depth_cap")
    recreate = core.get("recreate_enabled")
    if gen_cap is not None:
        if not isinstance(gen_cap, int) \
                or isinstance(gen_cap, bool) or gen_cap < 0:
            errors.append("core.generation_depth_cap must be an "
                          "integer >= 0 or null")
        elif gen_cap == 0:
            warnings.append(
                "generation_depth_cap=0 disables self-recreation "
                "(initial bubbles only; bubble_cap headroom is "
                "unused) -- legitimate only as an explicit "
                "governance choice with recreate_enabled=false")
            if recreate is True:
                errors.append("generation_depth_cap=0 contradicts "
                              "recreate_enabled=true")
        elif recreate is False:
            errors.append("generation_depth_cap>0 contradicts "
                          "recreate_enabled=false")
    if recreate is True and isinstance(cap, int) \
            and isinstance(active, int) and cap <= active:
        warnings.append("recreate_enabled but bubble_cap <= "
                        "active_bubbles -- no room to spawn")

    ellipse = core.get("ellipse") or {}
    weights = ellipse.get("weights_past_present_future")
    total = ellipse.get("ellipse_total", ELLIPSE_TOTAL_CANONICAL)
    derived = {}
    if not _is_num(total) or total <= 0:
        errors.append("core.ellipse.ellipse_total must be > 0")
        total = ELLIPSE_TOTAL_CANONICAL
    elif abs(total - ELLIPSE_TOTAL_CANONICAL) > 1e-9:
        warnings.append(f"ellipse_total {total} differs from "
                        f"canonical {ELLIPSE_TOTAL_CANONICAL}")
    if not (isinstance(weights, list) and len(weights) == 3
            and all(_is_num(w) and w >= 0 for w in weights)):
        errors.append("ellipse.weights_past_present_future must "
                      "be 3 non-negative numbers")
    else:
        wsum = sum(weights)
        derived["ellipse_weights_sum"] = round(wsum, 6)
        derived["ellipse_total"] = total
        if abs(wsum - total) > 0.005:
            errors.append(
                f"ellipse weights sum to {wsum:.3f}, not "
                f"ellipse_total {total} (canonical total is 0.9, "
                "not 1.0 -- do not renormalize to 1)")
        lo, hi = total * 0.2 / 3, total * 1.8 / 3
        if any(w < lo - 0.005 or w > hi + 0.005 for w in weights):
            warnings.append(
                f"ellipse weight outside rotating range "
                f"[{lo:.3f}, {hi:.3f}] at ecc=0.8")
        lock = str(ellipse.get("lock_policy", "")).lower()
        if "lock" in lock:
            thirds = [total / 3.0] * 3
            if any(abs(w - t) > 0.005
                   for w, t in zip(weights, thirds)):
                warnings.append(
                    "lock_policy locks the ellipse after 1 cycle, "
                    f"so locked weights are equal thirds "
                    f"{[round(t, 3) for t in thirds]} -- the "
                    "listed weights read as a rotating snapshot, "
                    "not the locked allocation")
    if core.get("confidence") != "crystallization":
        errors.append("core.confidence must be 'crystallization'")

    gov = cfg.get("governance") or {}
    if gov.get("public_performance_requires_human_approval") \
            is not True:
        errors.append("governance.public_performance_requires_"
                      "human_approval must be true")
    prohibited = set(gov.get("prohibited_advice_outside_"
                             "approved_scripts") or [])
    if not REQUIRED_PROHIBITED <= prohibited:
        errors.append("prohibited advice must include medical, "
                      "financial, safety")
    ledger = gov.get("audit_ledger") or {}
    if ledger.get("enabled") is not True:
        errors.append("governance.audit_ledger.enabled must be true")
    missing = REQUIRED_AUDIT_FIELDS - set(
        ledger.get("required_fields") or [])
    if missing:
        errors.append(f"audit_ledger.required_fields missing "
                      f"{sorted(missing)}")

    # Outside-box hard gate: warnings cannot stop performance, so
    # readiness requires gated portal, threshold >= forming floor,
    # accessibility all true, sane caps, canonical ellipse total.
    ready = bool(packs_ready and portal.get("mode") == "gated"
        and _is_num(thr) and thr >= CRYST_FORMING
        and all(acc.get(k) is True for k in
                ("captions","plain_language","large_text","audio_option"))
        and isinstance(cap,int) and cap <= 96
        and isinstance(mpb,int) and mpb <= 8
        and abs(total - ELLIPSE_TOTAL_CANONICAL) <= 1e-9
        and not any(k in cfg for k in
                    ("stimulation","medical_advice",
                     "public_without_approval")))
    valid = not errors
    return {"valid": valid,
            "performance_ready": bool(valid and ready),
            "errors": errors, "warnings": warnings,
            "derived": derived}


def main(argv):
    if len(argv) != 2:
        print("usage: python avatar_config.py CONFIG.json")
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        cfg = json.load(fh)
    result = validate_avatar_config(cfg)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

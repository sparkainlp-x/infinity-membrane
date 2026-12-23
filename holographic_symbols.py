# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Holographic symbols index: duplicate symbols, linked across modules.

Jean (2026-12-22): "Duplicate holographic symbols links".

Interpretation (ambiguity reported to Jean): one canonical registry of
holographic symbols; each symbol is deliberately DUPLICATED as a linked
card in every module where it carries meaning (collision, brain-water,
crystal, voltage, binaural, avatar, core), so the same glyph always
means the same thing and always links back to its definition and to
the module code/game/results. The validator distinguishes intentional
sharing (one symbol, many modules) from accidental duplication (two
symbols claiming one glyph/name/alias, repeated links, broken links).

Classical toy / governed software only. Symbols are labels for
simulation mechanics and governance rules, not claims about nature,
brains, consciousness, healing, or energy.
"""
import html
import os

REQUIRED_MODULES = ("collision", "brain-water", "crystal",
                    "voltage", "binaural", "avatar")

MODULES = {
    "core": {"title": "Infinity core", "code": "infinity.py",
             "page": "infinity-game.html", "doc": "README.md"},
    "collision": {"title": "Membrane collision", "code": "collision.py",
                  "page": "collision-game.html",
                  "doc": "results_v0.7.0.md"},
    "brain-water": {"title": "Brain-water electrode",
                    "code": "brain_water.py",
                    "page": "brain-water-game.html",
                    "doc": "BRAIN_WATER_ELECTRODE.md"},
    "crystal": {"title": "Crystal symmetry",
                "code": "crystal_symmetry.py",
                "page": "crystal-symmetry-game.html",
                "doc": "results_v0.9.0.md"},
    "voltage": {"title": "Voltage chain", "code": "voltage.py",
                "page": "voltage-game.html",
                "doc": "results_v1.0.0.md"},
    "binaural": {"title": "Binaural beat", "code": "binaural.py",
                 "page": "binaural-game.html",
                 "doc": "results_v1.1.0.md"},
    "avatar": {"title": "Universal Avatar Frame",
               "code": "avatar_config.py", "page": "avatar-frame.html",
               "doc": "UNIVERSAL_AVATAR_FRAME.md"},
}


def _m(module, role):
    return {"module": module, "role": role}


SYMBOLS = [
    {"id": "infinity", "glyph": "∞", "name": "Infinity recursion",
     "aliases": ["infinity membrane", "self-recreation"],
     "definition": "Recursion rule with an honest cap: a crystallized "
                   "bubble spawns a mutated child, capped (24 canonical). "
                   "Not literal infinity.",
     "modules": [_m("core", "duplicate membranes, bubble cap"),
                 _m("avatar", "generation depth, capped autonomy"),
                 _m("collision", "colliding bubble membranes")]},
    {"id": "bubble", "glyph": "◯", "name": "Bubble universe",
     "aliases": ["bubble", "membrane group"],
     "definition": "A group of membrane arrays. Metaphor label only; "
                   "not a universe.",
     "modules": [_m("core", "group of membranes"),
                 _m("collision", "one colliding partner"),
                 _m("avatar", "persona/memory state holder")]},
    {"id": "portal-gate", "glyph": "⦿", "name": "Gated portal",
     "aliases": ["gate", "gated", "aligned help only"],
     "definition": "Coupling mask passing only aligned help "
                   "(max(partner, 0)); open portals also pass drag. "
                   "The gate is the mechanism that makes growth safe.",
     "modules": [_m("core", "gated wormhole portals"),
                 _m("collision", "gated impulse: zero damage"),
                 _m("brain-water", "gated membrane interface"),
                 _m("avatar", "empathy/human gate, aligned help only")]},
    {"id": "time-ellipse", "glyph": "◐", "name": "Time ellipse",
     "aliases": ["ellipse", "past present future"],
     "definition": "Past (memory), present (x), future (target h) "
                   "weights; canonical total 0.9, locked thirds "
                   "0.30/0.30/0.30. Allocation wins, rotation adds "
                   "nothing (FAIL kept).",
     "modules": [_m("core", "past/present/future weights"),
                 _m("avatar", "memory / live moment / goal weights")]},
    {"id": "crystallization", "glyph": "❄", "name": "Crystallization",
     "aliases": ["cryst", "confidence"],
     "definition": "Fraction of sites crystallized on target, in "
                   "[0, 1]; spawn theta 0.60, confident >= 0.85. In "
                   "the avatar frame it is confidence: below 0.60, "
                   "ask a human.",
     "modules": [_m("core", "cryst metric, spawn rule"),
                 _m("collision", "cryst_post damage/recovery"),
                 _m("avatar", "confidence, human escalation")]},
    {"id": "observer", "glyph": "◎", "name": "Shadow observer",
     "aliases": ["observer diff", "watching"],
     "definition": "Read-only shadow copy each step; write raises, "
                   "no RNG, return ignored. Measured diff 0.0: "
                   "watching changes nothing.",
     "modules": [_m("core", "observer diff 0.0"),
                 _m("collision", "observer shadow 0.0"),
                 _m("brain-water", "observer 0.0"),
                 _m("crystal", "observer 0.0"),
                 _m("voltage", "observer 0.0"),
                 _m("binaural", "observer 0.0")]},
    {"id": "collision", "glyph": "✦", "name": "Membrane collision",
     "aliases": ["impact", "CERN metaphor"],
     "definition": "Two crystallized bubbles exchange an impulse "
                   "over an overlap mask; impact parameter and energy "
                   "proxy set damage. CERN is a geometry metaphor only.",
     "modules": [_m("collision", "impact, damage footprint, recovery")]},
    {"id": "water", "glyph": "💧", "name": "Water medium",
     "aliases": ["saline", "conductivity"],
     "definition": "Passive medium layer between synthetic source "
                   "and electrodes; saline reconstructs best, tap "
                   "worst, drying hurts. No brain/EEG claim.",
     "modules": [_m("brain-water", "tap/saline/seawater layer"),
                 _m("crystal", "medium inside crystal shell"),
                 _m("voltage", "saline path to ring electrodes")]},
    {"id": "electrode", "glyph": "⊙", "name": "Electrode ring",
     "aliases": ["electrode array", "ring layout"],
     "definition": "Passive sensing contacts; more electrodes and "
                   "better coverage beat layout symmetry. Nothing is "
                   "applied to a human.",
     "modules": [_m("brain-water", "electrode array geometry"),
                 _m("crystal", "ring inside symmetric shell"),
                 _m("voltage", "C6 ring, impedance divider"),
                 _m("binaural", "ring senses beat-modulated pattern")]},
    {"id": "crystal", "glyph": "⬡", "name": "Crystal symmetry",
     "aliases": ["C6", "hex lattice", "quartz geometry"],
     "definition": "Symmetric shell geometry (C6/C3/C2 orbit "
                   "projection). Helps a truly symmetric source, "
                   "destroys an asymmetric one: symmetry is a strong "
                   "prior, costly when wrong. Geometry only, no "
                   "healing/energy claim.",
     "modules": [_m("crystal", "orbit projection, hex lattice"),
                 _m("voltage", "C6 projection in volts"),
                 _m("binaural", "C6 projection of beat pattern"),
                 _m("avatar", "symmetry: projection in config")]},
    {"id": "voltage", "glyph": "⚡", "name": "Passive voltage",
     "aliases": ["microvolts", "signal chain"],
     "definition": "Sensed microvolt signal chain only: divider, "
                   "noise floor, CMRR, gain/offset, ADC. No voltage "
                   "or current applied to a human; validator rejects "
                   "stimulation configs.",
     "modules": [_m("voltage", "uV chain, clipping, common-mode"),
                 _m("binaural", "50 uV pattern over 1 uV floor")]},
    {"id": "binaural", "glyph": "∿", "name": "Binaural beat",
     "aliases": ["beat frequency", "delta"],
     "definition": "Left/right carriers fc -/+ delta/2; envelope "
                   "oscillates at delta, recovered exactly, mono null. "
                   "Software phase-locking only; no entrainment claim.",
     "modules": [_m("binaural", "beat recovery, Kuramoto locking")]},
    {"id": "sparky-heart", "glyph": "💙", "name": "Sparky blue heart",
     "aliases": ["Sparky", "blue heart"],
     "definition": "Avatar persona mark: dignity first, cultural "
                   "authority approves stories, human owns content "
                   "and culture. Persona, not consciousness.",
     "modules": [_m("avatar", "persona, empathy gates, audit ledger")]},
    {"id": "fail-kept", "glyph": "✗", "name": "FAIL kept",
     "aliases": ["negative result", "honest limits"],
     "definition": "Preregistered bars never move; failed items stay "
                   "in the record with exact numbers. The discipline "
                   "is the asset.",
     "modules": [_m("core", "v0.1/v0.3/v0.4/v0.5 FAILs kept"),
                 _m("collision", "off-axis, fatigue, scattering FAILs"),
                 _m("brain-water", "shunt/gate/SNR FAILs"),
                 _m("crystal", "coverage/alignment FAILs"),
                 _m("voltage", "divider/impedance/ADC FAILs"),
                 _m("binaural", "projection-benefit FAIL"),
                 _m("avatar", "pending story packs: not ready")]},
]


def validate(symbols=SYMBOLS, modules=MODULES, root=None):
    """Return list of duplicate/link errors; [] means clean.

    Intentional duplication = one symbol linked from many modules.
    Accidental duplication = two symbols claiming one glyph, name or
    alias; a symbol listing one module twice; unknown module; broken
    local link; a required module with no symbols at all.
    """
    errors = []
    seen_id, seen_glyph, seen_name = {}, {}, {}
    covered = set()
    for s in symbols:
        sid = s.get("id", "")
        if not sid:
            errors.append("symbol with empty id")
            continue
        if sid in seen_id:
            errors.append(f"duplicate symbol id: {sid}")
        seen_id[sid] = s
        glyph = s.get("glyph", "")
        if not glyph:
            errors.append(f"{sid}: empty glyph")
        elif glyph in seen_glyph:
            errors.append(
                f"duplicate glyph {glyph!r}: {seen_glyph[glyph]} and {sid}")
        else:
            seen_glyph[glyph] = sid
        for label in [s.get("name", "")] + list(s.get("aliases", [])):
            key = label.strip().lower()
            if not key:
                errors.append(f"{sid}: empty name/alias")
            elif key in seen_name and seen_name[key] != sid:
                errors.append(
                    f"duplicate name/alias {label!r}: "
                    f"{seen_name[key]} and {sid}")
            else:
                seen_name[key] = sid
        if not s.get("definition", "").strip():
            errors.append(f"{sid}: empty definition")
        mods = [m.get("module", "") for m in s.get("modules", [])]
        if not mods:
            errors.append(f"{sid}: no module links")
        for mod in mods:
            if mods.count(mod) > 1:
                errors.append(f"{sid}: module {mod} linked twice")
                break
        for mod in mods:
            if mod not in modules:
                errors.append(f"{sid}: unknown module {mod!r}")
            else:
                covered.add(mod)
    for mod in REQUIRED_MODULES:
        if mod not in covered:
            errors.append(f"required module has no symbols: {mod}")
    if root is not None:
        for mod, info in modules.items():
            for kind in ("code", "page", "doc"):
                path = os.path.join(root, info[kind])
                if not os.path.exists(path):
                    errors.append(f"{mod}: broken {kind} link {info[kind]}")
    return errors


def symbols_for_module(module, symbols=SYMBOLS):
    return [s for s in symbols
            if any(m["module"] == module for m in s["modules"])]


def render_markdown(symbols=SYMBOLS, modules=MODULES):
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "",
        "# Holographic Symbols Index — duplicate symbols, linked",
        "",
        "One canonical registry (`holographic_symbols.py`); each symbol "
        "is duplicated as a linked card in every module where it "
        "carries meaning. Same glyph, same meaning, links back to "
        "definition, code, page, and results. Classical toy / "
        "governed software only — symbols label simulation mechanics "
        "and governance rules, not nature, brains, or healing.",
        "",
        "Visual page: [holographic-symbols.html](holographic-symbols.html)",
        "",
        "## Symbols",
        "",
    ]
    for s in symbols:
        lines.append(f"### {s['glyph']} {s['name']} (`{s['id']}`)")
        lines.append("")
        lines.append(s["definition"])
        lines.append("")
        if s.get("aliases"):
            lines.append("Aliases: " + ", ".join(s["aliases"]) + ".")
            lines.append("")
        for m in s["modules"]:
            info = modules[m["module"]]
            lines.append(
                f"- **{info['title']}** — {m['role']}: "
                f"[code]({info['code']}) · [page]({info['page']}) · "
                f"[doc/results]({info['doc']})")
        lines.append("")
    lines.append("## Duplicated per module")
    lines.append("")
    for mod, info in modules.items():
        glyphs = " ".join(s["glyph"] for s in symbols_for_module(mod, symbols))
        lines.append(f"- **{info['title']}** ({mod}): {glyphs}")
    lines.append("")
    return "\n".join(lines)


def render_html(symbols=SYMBOLS, modules=MODULES):
    cards = []
    for s in symbols:
        links = []
        for m in s["modules"]:
            info = modules[m["module"]]
            links.append(
                f'<li><b>{html.escape(info["title"])}</b> — '
                f'{html.escape(m["role"])}: '
                f'<a href="{info["code"]}">code</a> · '
                f'<a href="{info["page"]}">page</a> · '
                f'<a href="{info["doc"]}">doc/results</a></li>')
        cards.append(
            f'<section class="card" id="{s["id"]}">'
            f'<div class="glyph">{html.escape(s["glyph"])}</div>'
            f'<h2>{html.escape(s["name"])}</h2>'
            f'<p>{html.escape(s["definition"])}</p>'
            f'<ul>{"".join(links)}</ul></section>')
    strips = []
    for mod, info in modules.items():
        dup = "".join(
            f'<a class="dup" href="#{s["id"]}" '
            f'title="{html.escape(s["name"])}">{html.escape(s["glyph"])}</a>'
            for s in symbols_for_module(mod, symbols))
        strips.append(
            f'<div class="strip"><b>{html.escape(info["title"])}</b>'
            f'<span>{dup}</span></div>')
    return f"""<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Holographic Symbols — Infinity Membrane</title>
<style>
body{{background:#050914;color:#e8f2ff;font-family:system-ui,sans-serif;
margin:0;padding:24px;max-width:1100px;margin-inline:auto}}
h1{{letter-spacing:.04em}} h1 span{{color:#37c8ff}}
.sub{{color:#9db8d8;max-width:70ch}}
.strip{{display:flex;gap:14px;align-items:center;padding:8px 0;
border-bottom:1px solid #1d3a6e}}
.strip b{{min-width:210px}} .dup{{font-size:26px;text-decoration:none;
margin-right:10px;color:#ffd76a}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));
gap:16px;margin-top:22px}}
.card{{background:#0a1428;border:1px solid #1d3a6e;border-radius:14px;
padding:18px}} .glyph{{font-size:52px;color:#37c8ff;line-height:1}}
.card h2{{margin:8px 0}} .card p{{color:#c6d9f2}}
a{{color:#37c8ff}} li{{margin:5px 0;color:#c6d9f2}}
</style></head><body>
<h1>HOLOGRAPHIC SYMBOLS <span>∞</span></h1>
<p class="sub">Duplicate symbols, linked: one canonical registry, each
symbol duplicated in every module where it carries meaning. Same glyph,
same meaning. Classical toy / governed software only — symbols label
simulation mechanics and governance rules, not nature, brains, or
healing. No flashing animation.</p>
{''.join(strips)}
<div class="grid">{''.join(cards)}</div>
</body></html>
"""


if __name__ == "__main__":
    import sys
    root = os.path.dirname(os.path.abspath(__file__))
    errs = validate(root=root)
    if errs:
        print("DUPLICATE/LINK ERRORS:")
        for e in errs:
            print("-", e)
        sys.exit(1)
    if "--write" in sys.argv:
        with open(os.path.join(root, "HOLOGRAPHIC_SYMBOLS.md"), "w") as f:
            f.write(render_markdown())
        with open(os.path.join(root, "holographic-symbols.html"), "w") as f:
            f.write(render_html())
        print(f"wrote index: {len(SYMBOLS)} symbols, "
              f"{len(MODULES)} modules, validator clean")
    else:
        print(f"{len(SYMBOLS)} symbols, {len(MODULES)} modules, "
              "validator clean (use --write to regenerate index)")

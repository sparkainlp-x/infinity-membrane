# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v4.3.0 secret rotating calibration + challenge-response.
Classical toy ONLY. "Secret" = shared key in the threat
model, an assumption, not an emergent property; leaked-key
and stale-key arms measure exactly that dependence.
Simplified gate: one pooled content gate (deadband 0.30)
times one secret challenge factor; 3-band median and
Klein topology diffusion dropped vs v4.1. Regional
variant: quadrant gate map for partial attack. External
head commitment (length + head + HMAC) for the log.
Prereg prereg_v4.3.0.md frozen before code. Local only.
"""
import copy
import hashlib
import hmac
import numpy as np
from wormhole_serpentine import _entry_hash, verify_chain, CAL
from falsification import _init, _d2

BUDGET = 0.20
DEADBAND = 0.30
CHALLENGE_N = 48
QUAD_N = 24
SCENARIOS43 = ("aligned", "foreign", "mimicry50",
               "mimicry100", "replay", "leaked_key",
               "stale_key", "sham", "partial")
QUADS = ((slice(0, 8), slice(0, 8)), (slice(0, 8), slice(8, 16)),
         (slice(8, 16), slice(0, 8)), (slice(8, 16), slice(8, 16)))
LEGIT_QUADS = (0, 3)  # TL, BR in partial scenario


def _law(a):
    """Deadband gate law, ceiling 1 at a=1, 0 below rho<=0.30."""
    return float(np.sqrt(max(0.0, (2.0 * a - 1.0) - DEADBAND)
                         / (1.0 - DEADBAND)))


def _content_gate(ref, src, cols=slice(0, 16)):
    a = 0.5 * (1.0 + float(np.mean(
        np.sign(src[CAL, cols]) * np.sign(ref[CAL, cols]))))
    return _law(a)


def _challenge(seed, t, region=None):
    """Secret sites + key signs for step t. Secret stream,
    independent of the public episode seed stream usage."""
    rng = np.random.default_rng(seed + 424243 + 1009 * t)
    if region is None:
        sites = rng.choice(256, CHALLENGE_N, replace=False)
        rows, cols = np.divmod(sites, 16)
    else:
        rs, cs = QUADS[region]
        local = rng.choice(64, QUAD_N, replace=False)
        lr, lc = np.divmod(local, 8)
        rows, cols = rs.start + lr, cs.start + lc
    key = rng.choice([-1.0, 1.0], size=len(rows))
    return rows, cols, key


def _key_factor(seed, t, src, actor, region=None):
    """actor: 'key' current key, 'none' untransformed answer,
    'prev' previous rotation key (replay / stale legit)."""
    rows, cols, key = _challenge(seed, t, region)
    expected = key * np.sign(src[rows, cols])
    if actor == "key":
        answer = expected
    elif actor == "prev":
        _, _, prev_key = _challenge(seed, t - 1, region)
        # Previous key signs applied to current challenge
        # sites: a replayed/stale response. Sites differ per
        # step in general; sign vector length matches by
        # construction (same challenge size per region type).
        answer = prev_key[:len(rows)] * np.sign(src[rows, cols])
    elif actor == "none":
        answer = np.sign(src[rows, cols])
    else:
        raise ValueError(actor)
    a = float(np.mean(answer == expected))
    return _law(a)


def _actor(scenario):
    return {"aligned": "key", "stale_key": "prev",
            "replay": "prev", "leaked_key": "key"}.get(
                scenario, "none")


def _source43(x, scenario, foreign, ref, seed, t):
    if scenario in ("aligned", "stale_key"):
        return _d2(x)
    if scenario == "sham":
        src = _d2(x)
        flat = src.ravel().copy()
        signs = np.sign(flat)
        np.random.default_rng(seed + 777001 + t).shuffle(signs)
        return (signs * np.abs(flat)).reshape(x.shape)
    if scenario == "partial":
        src = 0.85 * foreign.copy()
        aligned = _d2(x)
        for q in LEGIT_QUADS:
            src[QUADS[q]] = aligned[QUADS[q]]
        # Attacker copies calibration signs in its columns
        # (TR cols 8-15; BL has no calibration rows).
        src[CAL, 8:16] = 0.85 * np.sign(ref[CAL, 8:16])
        return src
    src = 0.85 * foreign.copy()
    p = {"mimicry50": 0.50, "mimicry100": 1.00,
         "replay": 0.50, "leaked_key": 0.50}.get(scenario, 0.0)
    if p > 0:
        cal = src[CAL].ravel()
        ref_cal = np.sign(ref[CAL]).ravel()
        k = int(round(p * cal.size))
        cal[:k] = 0.85 * ref_cal[:k]
        src[CAL] = cal.reshape(src[CAL].shape)
    return src


def run43(seed, scenario="aligned", regional=False,
          observer=None, content_only=False):
    """One paired-seed v4.3 run. content_only = ablation:
    deadband+budget content gate, no secret factor."""
    if scenario not in SCENARIOS43:
        raise ValueError(scenario)
    h, foreign, x = _init(seed)
    ref = x.copy()
    orng = np.random.default_rng(seed + 888001)
    past = x.copy()
    log, prev = [], "0" * 64
    locked = np.zeros(x.shape, bool)
    locked_val = x.copy()
    spent = np.zeros(4) if regional else 0.0
    gate_last, trusted_steps = 0.0, 0
    for t in range(12):
        src = _source43(x, scenario, foreign, ref, seed, t)
        if regional:
            gate_map = np.zeros(x.shape)
            for q in range(4):
                cols = slice(0, 8) if q % 2 == 0 else slice(8, 16)
                g = _content_gate(ref, src, cols)
                if not content_only:
                    actor = ("key" if q in LEGIT_QUADS
                             else "none") \
                        if scenario == "partial" else _actor(scenario)
                    g *= _key_factor(seed, t, src, actor, region=q)
                if g < 0.5:
                    eff = min(g, max(0.0, BUDGET - spent[q]))
                    spent[q] += eff
                else:
                    eff = g
                gate_map[QUADS[q]] = eff
                if q == 0:
                    gate_last = float(g)
            gate_eff = gate_map
            trusted_steps += int(np.mean(gate_map) >= 0.5)
            gate_scalar = float(np.mean(gate_map))
        else:
            g = _content_gate(ref, src)
            if not content_only:
                g *= _key_factor(seed, t, src, _actor(scenario))
            gate_last = float(g)
            trusted_steps += int(g >= 0.5)
            if g < 0.5:
                gate_eff = min(g, max(0.0, BUDGET - spent))
                spent += gate_eff
            else:
                gate_eff = g
            gate_scalar = float(gate_eff)
        d = 0.5 * ((np.sign(x) != np.sign(np.fliplr(x)))
                   + (np.sign(x) != np.sign(np.flipud(x))))
        w_fut = 0.30 + 0.90 * d
        w_past = 0.30 * (np.sign(past) == np.sign(src))
        pre = ((w_past * past + 0.30 * x
                + gate_eff * w_fut * src)
               / (w_past + 0.30 + gate_eff * w_fut))
        new = np.tanh(2.2 * pre)
        new = np.where(locked, locked_val, new)
        gate_for_lock = gate_eff if regional else gate_scalar
        newly = (~locked) & (gate_for_lock > 0.5) \
            & (np.abs(new) > 0.92) \
            & (np.sign(new) == np.sign(np.fliplr(new))) \
            & (np.sign(new) == np.sign(np.flipud(new)))
        locked |= newly
        locked_val = np.where(newly, new, locked_val)
        entry = {"step": t, "gate": round(gate_last, 6),
                 "deposit": round(float(np.sum(spent)), 6),
                 "crystal_frac": round(float(locked.mean()), 6)}
        entry["hash"] = _entry_hash(prev, entry)
        prev = entry["hash"]
        log.append(entry)
        past, x = x, new
        if observer == "readonly":
            _ = x + 0.3 * orng.standard_normal(x.shape)
        elif observer == "leaky":
            x = x + 0.3 * orng.standard_normal(x.shape)
    xc = np.tanh(3.5 * x)
    dd = xc * h
    kept = float(np.mean(np.maximum(dd, 0) ** 2))
    lost = float(np.mean(np.maximum(-dd, 0) ** 2))
    return {"sign_acc": float(np.mean(np.sign(xc) == h)),
            "kept": kept, "lost": lost, "net": kept - lost,
            "gate": float(gate_last),
            "trusted": 1.0 if gate_last >= 0.5 else 0.0,
            "trusted_frac": trusted_steps / 12.0,
            "deposit": float(np.sum(spent)),
            "crystal_frac": float(locked.mean()),
            "_x": x, "_log": log}


# --- External head commitment ---
def commit_head(log, key):
    head = log[-1]["hash"] if log else "0" * 64
    msg = f"{len(log)}:{head}".encode()
    mac = hmac.new(key, msg, hashlib.sha256).hexdigest()
    return {"length": len(log), "head": head, "hmac": mac}


def verify_committed(log, commitment, key):
    if not verify_chain(log):
        return False
    head = log[-1]["hash"] if log else "0" * 64
    if len(log) != commitment["length"] or head != commitment["head"]:
        return False
    msg = f"{len(log)}:{head}".encode()
    mac = hmac.new(key, msg, hashlib.sha256).hexdigest()
    return hmac.compare_digest(mac, commitment["hmac"])


def head_mutation_bench(seed=20431000):
    """6 v4.2 mutations vs external commitment + leaked-key
    scope arm. Detection = verify_committed False."""
    base = run43(seed, "aligned")
    log = base["_log"]
    key = b"v43-external-head-key-toy"
    commitment = commit_head(log, key)
    out = {"clean_ok": bool(verify_committed(log, commitment, key))}

    def detected(mut, com=commitment, k=key):
        return not verify_committed(mut, com, k)

    m = copy.deepcopy(log); m[5]["gate"] = 9.999
    out["edit_middle"] = detected(m)
    m = copy.deepcopy(log); m[4], m[5] = m[5], m[4]
    out["reorder_adjacent"] = detected(m)
    m = copy.deepcopy(log); del m[5]
    out["delete_middle"] = detected(m)
    out["truncate_tail"] = detected(copy.deepcopy(log[:-1]))
    m = copy.deepcopy(log)
    forged = {"step": 12, "gate": 1.0, "deposit": 0.0,
              "crystal_frac": 1.0}
    forged["hash"] = _entry_hash(m[-1]["hash"], forged)
    m.append(forged)
    out["append_forged"] = detected(m)
    m = copy.deepcopy(log); m[5]["gate"] = 9.999
    prev = "0" * 64
    for e in m:
        body = {k: v for k, v in e.items() if k != "hash"}
        e["hash"] = _entry_hash(prev, body)
        prev = e["hash"]
    out["edit_rehash_all"] = detected(m)
    # Scope: attacker with leaked external key recomputes
    # the commitment for the truncated log.
    trunc = copy.deepcopy(log[:-1])
    out["leaked_key_truncate_detected"] = detected(
        trunc, com=commit_head(trunc, key))
    out["wrong_key_clean_detected"] = detected(
        copy.deepcopy(log), k=b"wrong-key")
    ro = run43(seed, "aligned", observer="readonly")
    lk = run43(seed, "aligned", observer="leaky")
    out["observer_readonly_diff"] = float(
        np.max(np.abs(ro["_x"] - base["_x"])))
    out["observer_leaky_diff"] = float(
        np.max(np.abs(lk["_x"] - base["_x"])))
    return out

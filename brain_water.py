# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Brain-water-electrode membrane: classical toy ONLY.

Synthetic source pattern ("brain" metaphor) -> water layer ->
electrode array -> reconstruction. Passive sensing only.
No claim about brains, EEG, consciousness, medicine, or
living systems. Safety validator encodes literature summary
limits; it is not a medical device design.
"""
import numpy as np

N = 32
# relative conductivity (S/m, literature order-of-magnitude):
# tap ~0.02, saline 0.9% ~1.6, seawater ~5.0, dry = no medium
SIGMA = {"dry": 0.0, "tap": 0.02, "saline": 1.6, "seawater": 5.0,
         "gated": 1.6, "open": 1.6}


def blur(x, alpha, iters):
    y = x.copy()
    for _ in range(iters):
        nb = 0.25 * (np.roll(y, 1, 0) + np.roll(y, -1, 0)
                     + np.roll(y, 1, 1) + np.roll(y, -1, 1))
        y = (1 - alpha) * y + alpha * nb
    return y


def source(rng):
    yy, xx = np.mgrid[0:N, 0:N]
    s = np.zeros((N, N))
    for _ in range(5):
        cx, cy = rng.uniform(6, N - 6, 2)
        amp = rng.uniform(0.6, 1.4) * rng.choice([-1, 1])
        s += amp * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / 18.0)
    return s / (np.std(s) + 1e-9)


def electrodes(k):
    side = int(round(np.sqrt(k)))
    pos = np.linspace(4, N - 5, side).round().astype(int)
    return [(int(y), int(x)) for y in pos for x in pos]


def run(seed, medium="saline", k=16, thickness=1.0, drying=1.0,
        differential=False, observer_hook=None):
    rng = np.random.default_rng(seed)
    s = source(rng)
    sigma = SIGMA[medium]
    if medium == "dry":
        # sparse contact, high impedance noise, dropout
        field = s.copy()
        noise_sd, dropout = 0.55, 0.35
    else:
        # water: conductivity spreads potential (blur/shunt grows
        # with sigma and thickness); impedance noise falls with sigma
        alpha = min(0.85, 0.10 + 0.16 * np.log10(1 + sigma * 10)
                    * thickness)
        iters = int(round(6 * thickness * (0.5 + sigma / 3.0)))
        if medium == "gated":
            alpha *= 0.45; iters = max(1, iters // 2)  # aligned channels
        if medium == "open":
            alpha = min(0.9, alpha * 1.5)
        field = blur(s, alpha, iters)
        # shunt: high sigma attenuates local contrast
        field = field / (1.0 + 0.18 * sigma * thickness)
        noise_sd = (0.30 / np.sqrt(0.05 + sigma)) * drying
        dropout = 0.02 if medium != "tap" else 0.12
    pos = electrodes(k)
    vals = np.array([field[y, x] for y, x in pos])
    common = rng.normal(0, 0.8)  # mains/common-mode proxy
    vals = vals + common + rng.normal(0, noise_sd, len(vals))
    drop = rng.random(len(vals)) < dropout
    vals[drop] = common + rng.normal(0, noise_sd, drop.sum())
    if differential:
        vals = vals - vals.mean()
        s_cmp = s - s.mean()
    else:
        s_cmp = s
    if observer_hook is not None:
        view = vals.copy(); view.flags.writeable = False
        observer_hook(view)
    # inverse-distance reconstruction
    yy, xx = np.mgrid[0:N, 0:N]
    num = np.zeros((N, N)); den = np.zeros((N, N))
    for (y, x), v in zip(pos, vals):
        w = 1.0 / ((yy - y) ** 2 + (xx - x) ** 2 + 4.0)
        num += w * v; den += w
    rec = num / den
    corr = float(np.corrcoef(rec.ravel(), s_cmp.ravel())[0, 1])
    sig = float(np.var(s_cmp)); err = float(np.var(rec - s_cmp))
    snr = 10 * np.log10(sig / max(err, 1e-12))
    # crosstalk: neighbour electrode correlation beyond source's own
    return {"corr": corr, "snr_db": float(snr),
            "noise_sd": float(noise_sd)}


def arm(seeds, **kw):
    rs = [run(s, **kw) for s in seeds]
    return {key: float(np.mean([r[key] for r in rs]))
            for key in rs[0]}


def validate_safety(cfg):
    """Literature summary gate. Passive only for this concept."""
    if cfg.get("stimulation_current_ma", 0) > 0:
        return False, "stimulation not allowed in this concept"
    # Passive only: ANY applied/patient-auxiliary current rejected.
    for k in ("patient_aux_dc_ua", "patient_aux_ac_ua",
              "applied_current_ua", "injected_current_ua"):
        v = cfg.get(k, 0)
        if not isinstance(v,(int,float)) or v != v or v > 0:
            return False, f"{k}: passive only, applied current rejected"
    if cfg.get("medium") == "tap" and cfg.get("stimulation_current_ma", 0) > 0:
        return False, "tap water contact for stimulation: burn risk"
    return True, "passive sensing config within summary limits"

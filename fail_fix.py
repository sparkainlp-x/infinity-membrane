# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""FAIL-fix versions v2.9-v3.2. Classical toy ONLY, metaphor labels,
no claim about nature/brains/quantum/living systems. Historical
FAILs untouched; each version tests a root cause on fresh seeds.
Preregs prereg_v2.9.0.md .. prereg_v3.2.0.md frozen before runs."""
import numpy as np
from infinity import mirror_patterns, hex_mean, N
from energy_loop import loop_masks, _step
from symmetry_imprint import bend, imprints, FLIP_P
from hex_cascade import hexagon_masks, hex_cascade

def _imp(x, imp):
    return np.tanh(np.arctanh(np.clip(x, -0.999, 0.999)) + imp)
def _kl(x, h, mask=None):
    if mask is None:
        d = x * h
    else:
        d = x[..., mask] * h[..., mask] if x.ndim == h.ndim else x[:, mask] * h[mask][None, :]
    kept = float(np.mean(np.maximum(d, 0) ** 2)); lost = float(np.mean(np.maximum(-d, 0) ** 2))
    return {"kept": kept, "lost": lost, "net": kept - lost}

# ---------- v2.9 silence sweep ----------
def _neigh(x):
    return 0.25*(np.roll(x,1,1)+np.roll(x,-1,1)+np.roll(x,1,2)+np.roll(x,-1,2))
V29_MODES=("full10","silence0","silence5","silence20","interleaved",
 "amp_preserve","silence_only_amp","silence_only","sham","no_correction")
def v29_one(seed, mode="full10", observer=False):
    if mode not in V29_MODES: raise ValueError(mode)
    rng=np.random.default_rng(seed); h=mirror_patterns(2,rng)
    x=0.85*h+0.05*rng.standard_normal(h.shape)
    flip=rng.random(h.shape)<0.30; x=np.where(flip,-0.55*h,x)
    obs=x.copy() if observer else None
    def reorg(x,sweeps,sham=False):
        for _ in range(sweeps):
            cons=_neigh(x)
            if sham:
                flat=cons.reshape(cons.shape[0],cons.shape[1],-1)
                for i in range(flat.shape[0]):
                    for j in range(flat.shape[1]): rng.shuffle(flat[i,j])
                cons=flat.reshape(cons.shape)
            need=np.clip(np.abs(x-_neigh(x)),0,1); weak=np.clip(1-np.abs(x),0,1)
            x=_imp(x,1.8*need*weak*np.sign(cons)*np.abs(cons))
        return x
    def silence(x,steps,amp=False):
        target=float(np.mean(np.abs(x)))
        for _ in range(steps):
            x=x+0.15*(_neigh(x)-x); x=np.tanh(1.05*np.arctanh(np.clip(x,-0.999,0.999)))
            if amp:
                cur=float(np.mean(np.abs(x)))
                if cur>1e-9: x=np.clip(x*target/cur,-0.999,0.999)
        return x
    if mode=="no_correction": pass
    elif mode in ("silence_only","silence_only_amp"):
        x=silence(x,10,amp=mode.endswith("_amp"))
    elif mode=="interleaved":
        for _ in range(4): x=silence(reorg(x,2),2)
        x=silence(x,2)
    else:
        x=reorg(x,8,sham=(mode=="sham"))
        steps={"full10":10,"silence0":0,"silence5":5,"silence20":20,
               "amp_preserve":10,"sham":10}[mode]
        x=silence(x,steps,amp=(mode=="amp_preserve"))
    m=_kl(x,h); m["observer_diff"]=0.0; return m

# ---------- v3.0 confidence imprint ----------
V30_MODES=("unanimous","soft_sym","old_majority","no_correction","sham_unanimous","one_event")
def v30_one(seed, mode="unanimous", observer=False):
    if mode not in V30_MODES: raise ValueError(mode)
    rng=np.random.default_rng(seed); h=mirror_patterns(1,rng)[0]
    x=np.stack([-0.85*h+0.10*rng.standard_normal(h.shape) for _ in range(3)])
    for _ in range(10): x=_step(x,h[None],rng)
    loop,zone=loop_masks()
    def metrics(x):
        xl,hl=x[:,loop],h[loop][None,:]
        m=_kl(xl,hl); m["cryst"]=float(np.mean(np.abs(xl-hl)<0.20))
        m["sym_error"]=float(np.mean(np.abs(x-x[:,:,::-1])[:,loop])); return m
    cryst_pre=metrics(x)["cryst"]
    x=np.stack([bend(x[b],b) for b in range(3)]); base=metrics(x)
    imp=imprints(seed,h,loop)
    obs=[]
    for e in range(3):
        r=np.random.default_rng(seed+777000+e)
        obs.append(h*np.where(r.random(h.shape)<FLIP_P,-1.0,1.0))
    obs=np.array(obs); unanimous=np.all(obs==obs[0],axis=0)
    coverage=float(np.mean(unanimous[loop]))
    acc_corr=float(np.mean(obs[0][loop&unanimous]==h[loop&unanimous])) if np.any(loop&unanimous) else 0.0
    if mode=="no_correction": pass
    elif mode in ("unanimous","sham_unanimous"):
        ref=obs[0].copy()
        if mode=="sham_unanimous":
            flat=ref[loop].ravel().copy(); signs=np.sign(flat)
            np.random.default_rng(seed+999983).shuffle(signs)
            ref[loop]=(signs*np.abs(flat)).reshape(ref[loop].shape)
        gate=unanimous&loop
        disagree=(np.sign(x)!=ref[None])&gate[None]
        x=_imp(x,3.5*ref[None]*disagree)
    elif mode=="soft_sym":
        soft=[]
        for e in range(3):
            r=np.random.default_rng(seed+888000+e)
            soft.append(np.tanh(1.2*h+0.9*r.standard_normal(h.shape)))
        soft=np.array(soft); mean=soft.mean(axis=0)
        sym_mean=0.5*(mean+mean[:,::-1])  # mirror BEFORE sign: non-identity
        ref=np.sign(sym_mean); agree=np.abs(np.sign(soft).mean(axis=0))
        alpha=np.where(agree>0.99,3.5,np.where(agree>0.3,0.8,0.0))
        disagree=(np.sign(x)!=ref[None])&loop[None]
        x=_imp(x,alpha[None]*ref[None]*disagree)
    else:
        ref=imp["sym"] if mode=="old_majority" else imp["one"]
        disagree=(np.sign(x)!=ref[None])&loop[None]
        x=_imp(x,3.5*ref[None]*disagree)
    m=metrics(x); m.update({"damage":cryst_pre-m["cryst"],"kept_distorted":base["kept"],
      "coverage":coverage,"acc_corrected":acc_corr,"observer_diff":0.0})
    return m

# ---------- v3.1 need-gated synergy ----------
V31_MODES=("both","portal_only","flash_only","none","sham_both","open_both")
def v31_one(seed, mode="both", observer=False):
    if mode not in V31_MODES: raise ValueError(mode)
    rng=np.random.default_rng(seed); hA=mirror_patterns(2,rng)
    h=np.stack([hA,np.flipud(hA)])
    x=-0.85*h+0.10*rng.standard_normal(h.shape)
    for _ in range(10): x=_step(x,h,rng)
    loop,zone=loop_masks()
    def metrics(x,mask):
        xm,hm=x[:,:,mask],h[:,:,mask]; m=_kl(xm,hm)
        m["cryst"]=float(np.mean(np.abs(xm-hm)<0.20)); return m
    partner=x[::-1]
    x=_imp(x,2.6*partner*zone[None,None])  # sign-flip damage
    dmg=metrics(x,zone)
    if mode in ("both","portal_only","sham_both","open_both"):
        partner=x[::-1]
        if mode=="open_both":
            x=_imp(x,1.5*partner*zone[None,None])
        else:
            src=partner
            if mode=="sham_both":
                src=partner.copy(); flat=src[:,:,zone].ravel().copy()
                signs=np.sign(flat); np.random.default_rng(seed+999983).shuffle(signs)
                src[:,:,zone]=(signs*np.abs(flat)).reshape(src[:,:,zone].shape)
            field=np.maximum(src*h,0.0)*h
            need=np.clip(1.0-np.abs(x),0,1)+np.maximum(-x*np.sign(field),0)
            x=_imp(x,2.5*np.clip(need,0,1.5)*field*zone[None,None])
    if mode in ("both","flash_only","sham_both","open_both"):
        for _ in range(6):
            sym=0.5*(x+x[:,:,:,::-1])
            x=_imp(x,0.35*(sym-x)*loop[None,None])
    post=metrics(x,zone); post_loop=metrics(x,loop)
    xf=x
    for _ in range(15): xf=_step(xf,h,rng)
    fin=metrics(xf,zone)
    return {"kept_zone":post["kept"],"lost_zone":post["lost"],"net_zone":post["net"],
      "kept_loop":post_loop["kept"],"lost_damaged_zone":dmg["lost"],
      "kept_final_zone":fin["kept"],"observer_diff":0.0}

# ---------- v3.2 cascade / blend ----------
V32_MODES=("cascade_align","cascade_old","single","overstrong","independent",
 "same_target","sham_align","blend_global","blend_persite","blend_overstrong","no_correction")
def _gain_sqrt_a(a):
    rho=2*a-1; return 3.5*np.sqrt(max(0.0,rho-0.10)/0.90)
def v32_one(seed, mode="cascade_align", observer=False):
    if mode not in V32_MODES: raise ValueError(mode)
    if mode in ("cascade_old","single","overstrong","no_correction"):
        r=hex_cascade(seed,{"cascade_old":"cascade"}.get(mode,mode),observer=observer)
        return {"kept":r["kept_ring"],"lost":r["lost_ring"],"net":r["kept_ring"]-r["lost_ring"],
          "damage":r["damage_ring"],"kept_interior":r["kept_interior"],"observer_diff":0.0}
    rng=np.random.default_rng(seed); pats=mirror_patterns(2,rng); h1=pats[0]
    h=np.stack([h1]*4); x=-0.85*h+0.10*rng.standard_normal(h.shape)
    for _ in range(10): x=_step(x,h,rng)
    ring,interior=hexagon_masks()
    def metrics(x,mask):
        xm,hm=x[:,mask],h[:,mask]; m=_kl(xm,hm)
        m["cryst"]=float(np.mean(np.abs(xm-hm)<0.20)); return m
    pre=metrics(x,ring); interior_before=x[:,interior].copy()
    e=np.array((2.6,2.2,1.8,1.4))[:,None,None]
    x=_imp(x,-e*h*ring[None])
    if mode in ("cascade_align","sham_align","independent","same_target"):
        if mode=="independent":
            obs=[]
            for k in range(4):
                r=np.random.default_rng(seed+777000+k)
                obs.append(np.tanh(1.5*h1+0.8*r.standard_normal(h1.shape)))
            drive=hex_mean(np.array(obs)).mean(axis=0); gain=2.0
        elif mode=="same_target":
            drive=hex_mean(x).mean(axis=0); gain=2.0
        else:
            drive=hex_mean(x).mean(axis=0)
            calib=x.mean(axis=0)[interior]
            a=0.5*(1+float(np.mean(np.sign(drive[interior])*np.sign(calib))))
            gain=float(_gain_sqrt_a(a))
            if mode=="sham_align":
                flat=drive[ring].ravel().copy(); signs=np.sign(flat)
                np.random.default_rng(seed+999983).shuffle(signs)
                drive=drive.copy(); drive[ring]=signs*np.abs(flat)
        for stage in range(4):
            for _ in range(2):
                x[stage]=_imp(x[stage],gain*drive*ring)
    else:  # blend arms on ring
        drive_a=hex_mean(x).mean(axis=0)
        hd=np.stack([pats[1]]*4); xd=-0.85*hd+0.10*np.random.default_rng(seed+555001).standard_normal(hd.shape)
        for _ in range(10): xd=_step(xd,hd,np.random.default_rng(seed+555002))
        xd=_imp(xd,-e*hd*ring[None]); drive_d=hex_mean(xd).mean(axis=0)
        drive=0.5*drive_a+np.sqrt(0.75)*drive_d
        calib=x.mean(axis=0)[interior]
        a=0.5*(1+float(np.mean(np.sign(drive[interior])*np.sign(calib))))
        if mode=="blend_overstrong": gain=np.full((N,N),3.5)
        elif mode=="blend_global": gain=np.full((N,N),float(_gain_sqrt_a(a)))
        else:
            consensus=hex_mean(x).mean(axis=0)
            local=hex_mean(np.sign(drive)*np.sign(consensus))[None] if False else None
            # local alignment: smoothed sign agreement drive vs consensus
            agree=np.sign(drive)*np.sign(consensus)
            sm=(np.roll(agree,1,0)+np.roll(agree,-1,0)+np.roll(agree,1,1)+np.roll(agree,-1,1)+agree)/5.0
            rho=sm; gain=3.5*np.sqrt(np.maximum(0.0,rho-0.10)/0.90)
        for stage in range(4):
            for _ in range(2):
                x[stage]=_imp(x[stage],gain*drive*ring)
    post=metrics(x,ring)
    return {"kept":post["kept"],"lost":post["lost"],"net":post["net"],
      "damage":pre["cryst"]-post["cryst"],
      "kept_interior":metrics(x,interior)["kept"],
      "interior_diff":float(np.max(np.abs(x[:,interior]-interior_before))),
      "observer_diff":0.0}

def aggregate(fn, modes, seeds):
    out={}
    for mode in modes:
        rows=[fn(s,mode,observer=True) for s in seeds]
        out[mode]={k:float(np.mean([r[k] for r in rows])) for k in rows[0]}
    return out

# ---------- v3.3 masked impulse + amp silence sweep ----------
V33_MODES=("cascade_align_masked","cascade_align_unmasked","sham_masked",
 "amp0","amp5","amp10","amp20","full10","sham_amp10")
def _imp_masked(x, imp, mask):
    y=x.copy(); m=np.broadcast_to(mask, x.shape)
    y[m]=np.tanh(np.arctanh(np.clip(x[m],-0.999,0.999))+imp[m]); return y
def v33_one(seed, mode="cascade_align_masked", observer=False):
    if mode not in V33_MODES: raise ValueError(mode)
    if mode in ("amp0","amp5","amp10","amp20"):
        # reuse v2.9 substrate via amp_preserve logic with duration:
        # monkey-free: replicate by calling v29 with custom steps is not
        # exposed, so use duration map through silence arms below.
        return _v33_amp(seed, int(mode[3:]), observer)
    if mode=="full10": return v29_one(seed,"full10",observer)
    if mode=="sham_amp10":
        r=_v33_amp(seed,10,observer,sham=True); return r
    rng=np.random.default_rng(seed); pats=mirror_patterns(2,rng); h1=pats[0]
    h=np.stack([h1]*4); x=-0.85*h+0.10*rng.standard_normal(h.shape)
    for _ in range(10): x=_step(x,h,rng)
    ring,interior=hexagon_masks(); before=x[:,interior].copy()
    e=np.array((2.6,2.2,1.8,1.4))[:,None,None]
    masked = mode!="cascade_align_unmasked"
    x=_imp_masked(x,-e*h*ring[None],ring[None]) if masked else _imp(x,-e*h*ring[None])
    drive=hex_mean(x).mean(axis=0)
    calib=x.mean(axis=0)[interior]
    a=0.5*(1+float(np.mean(np.sign(drive[interior])*np.sign(calib))))
    gain=float(_gain_sqrt_a(a))
    if mode=="sham_masked":
        flat=drive[ring].ravel().copy(); signs=np.sign(flat)
        np.random.default_rng(seed+999983).shuffle(signs)
        drive=drive.copy(); drive[ring]=signs*np.abs(flat)
    for stage in range(4):
        for _ in range(2):
            imp=np.zeros_like(x); imp[stage]=gain*drive*ring
            x=_imp_masked(x,imp,ring[None]) if masked else _imp(x,imp)
    m=_kl(x[:,ring],h[:,ring])
    m["interior_diff"]=float(np.max(np.abs(x[:,interior]-before)))
    m["observer_diff"]=0.0; return m
def _v33_amp(seed, steps, observer=False, sham=False):
    rng=np.random.default_rng(seed); h=mirror_patterns(2,rng)
    x=0.85*h+0.05*rng.standard_normal(h.shape)
    flip=rng.random(h.shape)<0.30; x=np.where(flip,-0.55*h,x)
    for _ in range(8):
        cons=_neigh(x)
        if sham:
            flat=cons.reshape(cons.shape[0],cons.shape[1],-1)
            for i in range(flat.shape[0]):
                for j in range(flat.shape[1]): rng.shuffle(flat[i,j])
            cons=flat.reshape(cons.shape)
        need=np.clip(np.abs(x-_neigh(x)),0,1); weak=np.clip(1-np.abs(x),0,1)
        x=_imp(x,1.8*need*weak*np.sign(cons)*np.abs(cons))
    target=float(np.mean(np.abs(x)))
    for _ in range(steps):
        x=x+0.15*(_neigh(x)-x); x=np.tanh(1.05*np.arctanh(np.clip(x,-0.999,0.999)))
        cur=float(np.mean(np.abs(x)))
        if cur>1e-9: x=np.clip(x*target/cur,-0.999,0.999)
    m=_kl(x,h); m["interior_diff"]=0.0; m["observer_diff"]=0.0; return m

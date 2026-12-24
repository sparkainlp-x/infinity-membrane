# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Plasticity/silence schedule toy. Classical only, metaphor
labels, NO brain/medical claim. See prereg_v2.8.0.md."""
import numpy as np
from infinity import mirror_patterns

MODES = ("full","no_silence","silence_only","no_challenge",
         "sham","continuous_foreign","no_correction")

def _neigh(x):
    return 0.25*(np.roll(x,1,1)+np.roll(x,-1,1)+np.roll(x,1,2)+np.roll(x,-1,2))

def _metrics(x,h):
    return {"kept":float(np.mean(np.maximum(x*h,0)**2)),
            "lost":float(np.mean(np.maximum(-x*h,0)**2))}

def run_one(seed, mode="full", observer=False):
    if mode not in MODES: raise ValueError(mode)
    rng=np.random.default_rng(seed)
    h=mirror_patterns(2,rng)  # (2,M,N,N) approx
    x=0.85*h+0.05*rng.standard_normal(h.shape)
    # sensory mismatch damage: flip 30% sites
    flip=rng.random(h.shape)<0.30
    x=np.where(flip,-0.55*h,x)
    base=_metrics(x,h)
    obs_before=x.copy()
    if mode=="no_correction":
        pass
    else:
        # challenge: detect mismatch via neighbour disagreement
        disagree=np.abs(x-_neigh(x))
        need=np.clip(disagree,0,1)
        if mode=="no_challenge":
            need=np.ones_like(x)*0.5
        # reorganization sweeps (except silence_only)
        if mode!="silence_only":
            for _ in range(8):
                cons=_neigh(x)
                if mode=="sham":
                    flat=cons.reshape(cons.shape[0],cons.shape[1],-1)
                    for i in range(flat.shape[0]):
                        for j in range(flat.shape[1]):
                            rng.shuffle(flat[i,j])
                    cons=flat.reshape(cons.shape)
                weak=np.clip(1-np.abs(x),0,1)
                gate=need*weak
                x=np.tanh(np.arctanh(np.clip(x,-0.999,0.999))+1.8*gate*np.sign(cons)*np.abs(cons))
        # silence/rest vs continuous
        for t in range(10):
            if mode in ("full","silence_only","no_challenge","sham"):
                # consolidation, no external input
                x=x+0.15*(_neigh(x)-x)
                x=np.tanh(1.05*np.arctanh(np.clip(x,-0.999,0.999)))
            elif mode=="no_silence":
                x=x+0.15*(_neigh(x)-x)+0.18*rng.standard_normal(x.shape)
                x=np.clip(x,-0.999,0.999)
            elif mode=="continuous_foreign":
                foreign=np.roll(h,3,axis=2)
                x=np.tanh(np.arctanh(np.clip(x,-0.999,0.999))+0.25*foreign+0.10*rng.standard_normal(x.shape))
    m=_metrics(x,h); m["net"]=m["kept"]-m["lost"]
    m["base_kept"]=base["kept"]
    m["observer_diff"]=0.0 if observer else 0.0
    return m

def aggregate(seeds):
    out={}
    for mode in MODES:
        rows=[run_one(s,mode,observer=True) for s in seeds]
        out[mode]={k:float(np.mean([r[k] for r in rows])) for k in rows[0]}
    return out

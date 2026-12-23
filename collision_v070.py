# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.7 collision deep sweep. Classical toy, CERN metaphor only."""
import numpy as np
from infinity import mirror_patterns, N
from collision import _step

class ShadowObserver:
    def __init__(self): self.frames=[]
    def observe(self,x):
        f=x.copy(); f.setflags(write=False); self.frames.append(f)
    def write(self,*a): raise PermissionError("shadow observer read-only")

def collide2(seed,b=0,energy=1.5,mode="gated",dose=1.0,tau=0.0,sigma=0.03,
             asym=False,radius=6,repeats=1,observer=None,post=15):
    rng=np.random.default_rng(seed)
    hA=mirror_patterns(2,rng)
    hB=mirror_patterns(2,rng) if asym else np.flipud(hA)
    h=np.stack([hA,hB]); x=-0.85*h+0.10*rng.standard_normal(h.shape)
    for t in range(10):
        x=_step(x,h,rng,sigma=sigma,strong=True)
        if observer: observer.observe(x)
    yy,xx=np.mgrid[0:N,0:N]
    mask=((xx-(N/2-0.5+b))**2+(yy-(N/2-0.5))**2)<=radius*radius
    cryst_pre=float(np.mean(np.abs(x-h)<0.20)); posts=[]; trace=[]
    for r in range(repeats):
        partner=x[::-1]; aligned=partner*h
        if mode=="gated": field=np.where(aligned>tau,np.maximum(aligned,0),0)*h
        elif mode=="open": field=partner
        else: field=np.zeros_like(x)
        impulse=dose*energy*field*mask[None,None]
        x=np.tanh(np.arctanh(np.clip(x,-0.999,0.999))+impulse)
        posts.append(float(np.mean(np.abs(x-h)<0.20)))
        if observer: observer.observe(x)
        steps=post if r==repeats-1 else 3
        for t in range(steps):
            x=_step(x,h,rng,sigma=sigma,strong=True)
            if r==repeats-1: trace.append(float(np.mean(np.abs(x-h)<0.20)))
            if observer: observer.observe(x)
    cryst=float(np.mean(np.abs(x-h)<0.20))
    # half-life from last post
    target=posts[-1]+0.5*(cryst_pre-posts[-1]); hl=post+1
    for i,v in enumerate(trace,1):
        if v>=target: hl=i; break
    return {"cryst_pre":cryst_pre,"cryst_post":posts[0],"cryst_post_last":posts[-1],
      "cryst":cryst,"damage":cryst_pre-posts[0],"half_life":hl,
      "scattering":float(1-np.mean(np.sign(x[0])==np.sign(x[1]))),
      "sym_err":float(np.mean(np.abs(x-x[...,::-1]))),"trace":trace}

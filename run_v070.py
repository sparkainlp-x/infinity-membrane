# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, numpy as np
from collision_v070 import collide2, ShadowObserver
def mean(seeds,**kw):
    rs=[collide2(s,**kw) for s in seeds]
    return {k:float(np.mean([r[k] for r in rs])) for k in rs[0] if k!="trace"} | {"half_life_med":float(np.median([r["half_life"] for r in rs]))}
def run(base):
    S=[base+i for i in range(96)]; o={}
    o["E"]={str(e):mean(S,mode="open",energy=e) for e in (.25,.5,1,1.5,3,6)}
    o["b"]={str(b):mean(S,mode="open",b=b) for b in (0,4,8,12)}
    o["gated"]=mean(S,mode="gated"); o["open"]=mean(S,mode="open")
    o["dose25"]=mean(S,mode="gated",dose=.25); o["tau5"]=mean(S,mode="gated",tau=.5)
    o["E3"]=mean(S,mode="open",energy=3); o["rep5"]=mean(S,mode="open",repeats=5)
    o["asym"]=mean(S,mode="gated",asym=True); o["noise"]=mean(S,mode="open",sigma=.15)
    o["r"]={str(r):mean(S,mode="open",radius=r) for r in (3,6,9)}
    # observer exact
    a=collide2(S[0],mode="open"); ob=ShadowObserver(); c=collide2(S[0],mode="open",observer=ob)
    o["observer_diff"]=max(abs(a[k]-c[k]) for k in a if k!="trace")
    try: ob.write(); o["observer_write_raises"]=False
    except PermissionError: o["observer_write_raises"]=True
    # calibrator mini-validator
    def validate(rec):
        if rec.get("country_acceptance"): return False
        if rec.get("bar_moved"): return False
        return rec.get("observer_diff")==0.0
    o["calibrator"]=[validate({"observer_diff":o["observer_diff"]}),
      validate({"observer_diff":0,"country_acceptance":True}),
      validate({"observer_diff":0,"bar_moved":True})]
    d=[o["E"][str(e)]["damage"] for e in (.25,.5,1,1.5,3,6)]
    inv=sum(1 for i in range(5) if d[i+1]<d[i]-0.005)
    o["H"]={
 "H1":bool(d[4]-d[0]>=0.10 and inv<=1),
 "H2":bool(o["b"]["12"]["damage"]<o["b"]["0"]["damage"]-0.03),
 "H3":bool(o["gated"]["cryst_post"]>=o["open"]["cryst_post"]+0.05 and o["open"]["cryst_post"]-0.005<=o["dose25"]["cryst_post"]<=o["gated"]["cryst_post"]+0.005),
 "H4":bool(o["tau5"]["cryst_post"]>=o["gated"]["cryst_post"]-0.005),
 "H5":bool(o["E3"]["half_life_med"]<=5),
 "H6":bool(o["rep5"]["cryst"]<=o["open"]["cryst"]-0.02 or o["rep5"]["cryst_post_last"]<=o["rep5"]["cryst_post"]-0.02),
 "H7":bool(o["asym"]["cryst_post"]<=o["gated"]["cryst_post"]-0.02),
 "H8":bool(o["noise"]["cryst_post"]<=o["open"]["cryst_post"]-0.02),
 "H9":bool(o["r"]["3"]["damage"]<o["r"]["6"]["damage"]-0.02 and o["r"]["9"]["damage"]>=o["r"]["6"]["damage"]-0.005),
 "H10":bool(o["observer_diff"]==0.0 and o["observer_write_raises"]),
 "H11":bool(o["calibrator"]==[True,False,False]),
 "H12":bool(o["open"]["scattering"]>o["gated"]["scattering"]+0.02)}
    o["pass"]=sum(o["H"].values()); return o
res={"primary":run(7710000),"robust":run(7720000)}
print(json.dumps(res,indent=1))
json.dump(res,open("results_v0.7.0.json","w"),indent=1)

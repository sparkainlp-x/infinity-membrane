# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json, numpy as np
from collision import collide
def mean(seeds, **kw):
    rs=[collide(s, strong=True, **kw) for s in seeds]
    return {k: float(np.mean([r[k] for r in rs])) for k in rs[0]}
out={}
for label,base in [("primary",6610000),("robustness",6620000)]:
    seeds=[base+i for i in range(96)]
    arms={"gated":mean(seeds,mode="gated"),"open":mean(seeds,mode="open"),
      "none":mean(seeds,mode="none"),"open_b4":mean(seeds,mode="open",b=4),
      "open_b8":mean(seeds,mode="open",b=8),
      "open_E05":mean(seeds,mode="open",energy=0.5),
      "open_E30":mean(seeds,mode="open",energy=3.0),
      "gated_E05":mean(seeds,mode="gated",energy=0.5),
      "gated_E30":mean(seeds,mode="gated",energy=3.0),
      "project":mean(seeds,mode="gated",project=True),
      "observer":mean(seeds,mode="gated",observer=True)}
    h={"H1":arms["gated"]["cryst_post"]-arms["open"]["cryst_post"],
       "H2":arms["gated"]["cryst_post"]-arms["none"]["cryst_post"],
       "H3":arms["open_b4"]["cryst_post"]-arms["open"]["cryst_post"],
       "H4":[arms["gated_E05"]["deposited"],arms["gated"]["deposited"],arms["gated_E30"]["deposited"]],
       "H5":arms["open_E30"]["cryst_post"]-arms["open_E05"]["cryst_post"],
       "H6":1-arms["project"]["sym_err"]/max(arms["gated"]["sym_err"],1e-12),
       "H7":(1-arms["open"]["cryst_post_overlap"])-(1-arms["open"]["cryst_post_outside"]),
       "H8":arms["open"]["cryst"]-arms["open"]["cryst_post"],
       "H9":abs(arms["observer"]["cryst_post"]-arms["gated"]["cryst_post"])}
    v={"H1":h["H1"]>=0.050,"H2":h["H2"]>=-0.005,"H3":h["H3"]>=0.020,
       "H4":h["H4"][0]<h["H4"][1]<h["H4"][2],"H5":h["H5"]<=-0.050,
       "H6":h["H6"]>=0.30,"H7":h["H7"]>=0.050,"H8":h["H8"]>=0.050,
       "H9":h["H9"]==0.0}
    out[label]={"arms":arms,"hypotheses":h,"verdicts":v}
    print(label,json.dumps({"h":h,"v":v},indent=1))
both={k:out["primary"]["verdicts"][k] and out["robustness"]["verdicts"][k] for k in out["primary"]["verdicts"]}
out["both_pass"]=both; out["score"]=f"{sum(both.values())}/9"
print("SCORE",out["score"],both)
json.dump(out,open("results_v0.6.2.json","w"),indent=1)

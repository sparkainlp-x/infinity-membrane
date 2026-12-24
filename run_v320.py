# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json; from fail_fix import v32_one,V32_MODES,aggregate
out={s:aggregate(v32_one,V32_MODES,[b+i for i in range(64)]) for s,b in [("A",20241000),("B",20242000)]}
out["ALL"]=aggregate(v32_one,V32_MODES,[20241000+i for i in range(64)]+[20242000+i for i in range(64)])
open("results_v3.2.0.json","w").write(json.dumps(out,indent=1)); print(json.dumps(out["ALL"],indent=1))

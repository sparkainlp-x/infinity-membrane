# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json; from fail_fix import v31_one,V31_MODES,aggregate
out={s:aggregate(v31_one,V31_MODES,[b+i for i in range(64)]) for s,b in [("A",20231000),("B",20232000)]}
out["ALL"]=aggregate(v31_one,V31_MODES,[20231000+i for i in range(64)]+[20232000+i for i in range(64)])
open("results_v3.1.0.json","w").write(json.dumps(out,indent=1)); print(json.dumps(out["ALL"],indent=1))

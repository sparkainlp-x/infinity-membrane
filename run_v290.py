# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json; from fail_fix import v29_one,V29_MODES,aggregate
out={s:aggregate(v29_one,V29_MODES,[b+i for i in range(64)]) for s,b in [("A",20211000),("B",20212000)]}
out["ALL"]=aggregate(v29_one,V29_MODES,[20211000+i for i in range(64)]+[20212000+i for i in range(64)])
open("results_v2.9.0.json","w").write(json.dumps(out,indent=1)); print(json.dumps(out["ALL"],indent=1))

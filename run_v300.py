# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json; from fail_fix import v30_one,V30_MODES,aggregate
out={s:aggregate(v30_one,V30_MODES,[b+i for i in range(64)]) for s,b in [("A",20221000),("B",20222000)]}
out["ALL"]=aggregate(v30_one,V30_MODES,[20221000+i for i in range(64)]+[20222000+i for i in range(64)])
open("results_v3.0.0.json","w").write(json.dumps(out,indent=1)); print(json.dumps(out["ALL"],indent=1))

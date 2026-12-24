# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json; from fail_fix import v33_one,V33_MODES,aggregate
out={s:aggregate(v33_one,V33_MODES,[b+i for i in range(64)]) for s,b in [("A",20251000),("B",20252000)]}
out["ALL"]=aggregate(v33_one,V33_MODES,[20251000+i for i in range(64)]+[20252000+i for i in range(64)])
open("results_v3.3.0.json","w").write(json.dumps(out,indent=1)); print(json.dumps(out["ALL"],indent=1))

# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from plasticity_silence import aggregate
out={k:aggregate([b+i for i in range(128)]) for k,b in
     [("A",20110000),("B",20120000)]}
print(json.dumps(out,indent=1))
open("results_v2.8.0.json","w").write(json.dumps(out,indent=1))

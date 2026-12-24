# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from arena34 import V34_MODES, aggregate34, score34
A = [20341000 + i for i in range(64)]; B = [20342000 + i for i in range(64)]
out = {"A": aggregate34(V34_MODES, A), "B": aggregate34(V34_MODES, B),
       "ALL": aggregate34(V34_MODES, A + B)}
out["score"] = score34(out["ALL"], out["B"])
out["passed"] = sum(out["score"].values()); out["total"] = len(out["score"])
open("results_v3.4.0.json", "w").write(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))

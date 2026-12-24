# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Exploratory audit arithmetic for v2.7. Classical toy only.
Not a preregistered hypothesis; no new claim. Wilson intervals are
descriptive: hypotheses within a version are not independent Bernoulli
trials, so intervals must not be read as confirmatory inference."""
import math
SCORES = {"v1.9": (9,12), "v2.0": (12,12), "v2.1": (10,12),
 "v2.2": (4,12), "v2.3": (12,12), "v2.4": (8,12),
 "v2.5": (11,12), "v2.6": (10,12), "v2.7": (11,12)}
def wilson(k, n, z=1.959964):
    if n <= 0 or not 0 <= k <= n: raise ValueError((k,n))
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return p, max(0.0,c-h), min(1.0,c+h)
def totals():
    return sum(a for a,_ in SCORES.values()), sum(b for _,b in SCORES.values())
# False accept = foreign (misaligned) help deposits gain>0.
# False reject proxy = aligned help gain below overstrong ceiling 3.5.
# From results_v2.7.0.md means (n=128 paired), not per-seed rates.
ABLATION_V27 = {
 "no_correction":      {"kept":0.1914,"lost":0.0997,"net":0.0917,"gain":0.0},
 "sqrt_misaligned":    {"kept":0.1914,"lost":0.0997,"net":0.0917,"gain":0.0},
 "overstrong_misaligned":{"kept":0.2369,"lost":0.2268,"net":0.0101,"gain":3.5},
 "linear_blend50":     {"kept":0.2540,"lost":0.0973,"net":0.1568,"gain":1.6549},
 "sqrt_blend50":       {"kept":0.2786,"lost":0.1057,"net":0.1730,"gain":2.2519},
 "overstrong_blend50": {"kept":0.3233,"lost":0.1288,"net":0.1944,"gain":3.5},
 "sqrt_aligned":       {"kept":0.4855,"lost":0.0472,"net":0.4383,"gain":3.4600},
}

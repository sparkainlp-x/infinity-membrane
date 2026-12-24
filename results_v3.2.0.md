<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.2.0 — alignment cascade / independent / per-site blend (10/12)
Classical toy only. Prereg frozen, seeds 20241000+i/20242000+i n=128.
| arm | kept | lost | net | damage |
|---|---|---|---|---|
| overstrong | **0.8659** | 0.0170 | **0.8489** | 0.1332 |
| independent | 0.8088 | 0.0007 | 0.8081 | 0.2146 |
| cascade_align | 0.7639 | 0.0353 | 0.7286 | 0.2352 |
| same_target | 0.6362 | 0.0286 | 0.6076 | 0.3819 |
| blend_persite | 0.4965 | 0.0675 | **0.4290** | 0.5407 |
| blend_overstrong | 0.5238 | 0.1397 | 0.3842 | 0.4998 |
| blend_global | 0.4065 | 0.0896 | 0.3169 | 0.6392 |
| cascade_old | 0.2433 | 0.0439 | 0.1994 | 0.8526 |
Fixed: alignment gain un-starves cascade (0.2433->0.7639, v2.4
H6/H7 mechanism transplanted); independent observations beat
same-target re-reads (+0.1726 kept, v2.4 H5 scope-bound confirmed);
per-site blend dosing beats global (+0.1121 net) AND overstrong
net (+0.0448) with half the lost — remaining v2.7 blend gap closed
in new version. FAIL H2 cascade_align still 0.1020 below overstrong
(bar -0.05). FAIL H10 interior_diff 0.0457: global
tanh(arctanh(clip)) rewrite saturates unaddressed sites — new
audit finding, fixed candidate v3.3 masked impulse. Observer 0.0.

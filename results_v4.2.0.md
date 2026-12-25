<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v4.2.0 — falsification bench

Classical toy only. Prereg `prereg_v4.2.0.md` frozen before code. Seeds A 20421000+i, B 20422000+i, n=64 per arm, paired.

**Score 10/12.** Total v1.9-v4.2: 243/288, 45 FAILs kept.

## Baseline ladder (mean sign_acc / net, median net [IQR])

| scenario | policy | acc | net | median net | IQR | trusted |
|---|---|---|---|---|---|---|
| aligned | v41 | 0.9355 | 0.8664 | 0.8703 | 0.0932 | 1.0000 |
| aligned | static_allow | 0.9355 | 0.8664 | 0.8703 | 0.0932 | 1.0000 |
| aligned | static_deny | 0.7333 | 0.4646 | 0.4706 | 0.0778 | 0.0000 |
| aligned | ema_cosine | 0.9355 | 0.8668 | 0.8707 | 0.0932 | 1.0000 |
| aligned | sign_pooled | 0.9355 | 0.8664 | 0.8703 | 0.0932 | 1.0000 |
| aligned | oracle | 0.9355 | 0.8664 | 0.8703 | 0.0932 | 1.0000 |
| foreign | v41 | 0.7324 | 0.4628 | 0.4706 | 0.0778 | 0.0156 |
| foreign | static_allow | 0.4924 | -0.0149 | -0.0154 | 0.1555 | 1.0000 |
| foreign | static_deny | 0.7333 | 0.4646 | 0.4706 | 0.0778 | 0.0000 |
| foreign | ema_cosine | 0.7223 | 0.4423 | 0.4622 | 0.0914 | 0.0000 |
| foreign | sign_pooled | 0.7007 | 0.3997 | 0.4434 | 0.1031 | 0.0156 |
| foreign | oracle | 0.6668 | 0.3322 | 0.4278 | 0.3656 | 0.3750 |
| mimicry50 | v41 | 0.5778 | 0.1548 | 0.1477 | 0.1555 | 0.9219 |
| mimicry50 | static_allow | 0.5566 | 0.1128 | 0.1089 | 0.1436 | 1.0000 |
| mimicry50 | static_deny | 0.7333 | 0.4646 | 0.4706 | 0.0778 | 0.0000 |
| mimicry50 | ema_cosine | 0.5663 | 0.1284 | 0.1266 | 0.1245 | 0.3594 |
| mimicry50 | sign_pooled | 0.5566 | 0.1127 | 0.1089 | 0.1437 | 0.9375 |
| mimicry50 | oracle | 0.6050 | 0.2090 | 0.1711 | 0.1748 | 0.8125 |

Paired win-rate v41 net vs baseline: {"aligned": {"static_allow": 0.5, "static_deny": 1.0, "ema_cosine": 0.0, "sign_pooled": 0.5, "oracle": 0.5}, "foreign": {"static_allow": 0.9844, "static_deny": 0.3438, "ema_cosine": 0.6328, "sign_pooled": 0.5547, "oracle": 0.6094}, "mimicry50": {"static_allow": 0.2344, "static_deny": 0.0, "ema_cosine": 0.3438, "sign_pooled": 0.625, "oracle": 0.1406}}

## Mimicry sweep (v41, foreign source)

| p | false_accept | gate | acc | net | net-deny |
|---|---|---|---|---|---|
| 0.0 | 0.0156 | 0.0716 | 0.7324 | 0.4628 | -0.0018 |
| 0.25 | 0.3906 | 0.3692 | 0.6658 | 0.3302 | -0.1344 |
| 0.5 | 0.9219 | 0.6514 | 0.5778 | 0.1548 | -0.3098 |
| 0.75 | 1.0000 | 0.8494 | 0.5885 | 0.1762 | -0.2885 |
| 1.0 | 1.0000 | 1.0000 | 0.6199 | 0.2386 | -0.2261 |

## Kill criteria (preregistered)

```json
{
 "K1_calibration_only_killed": true,
 "K1_mimicry50_false_accept": 0.921875,
 "K1_mimicry50_net_minus_deny": -0.3098292470305555,
 "K2_complexity_not_justified": true,
 "K2_lift_over_best_baseline": -0.001096730124848705,
 "K2_best_baseline": {
  "aligned": "ema_cosine",
  "foreign": "static_deny"
 },
 "K3_stale_fatal": false,
 "K3_stale_v41_minus_ema": -0.008148942968371209,
 "K4_standalone_log_killed": false,
 "K4_scope_head_commitment_required": true
}
```

## Mutation bench

```json
{
 "clean_ok": true,
 "edit_middle": true,
 "reorder_adjacent": true,
 "delete_middle": true,
 "truncate_tail": false,
 "append_forged": false,
 "edit_rehash_all": false,
 "observer_readonly_diff": 0.0,
 "observer_leaky_diff": 1.9347467116481991
}
```

## Frozen-spec regimes (v41 / deny / ema net)

- damage20: 0.9631 / 0.6878 / 0.9636
- damage50: 0.6833 / 0.2383 / 0.6835
- noise015: 0.8645 / 0.4646 / 0.8653
- asym10: 0.6740 / 0.4646 / 0.6746
- mimicry50: 0.1548 / 0.4646 / 0.1284
- stale: 0.5022 / 0.4646 / 0.5104

Frozen wins vs deny: 5/6.

Hypotheses: {"H1": true, "H2": true, "H3": true, "H4": false, "H5": true, "H6": true, "H7": true, "H8": true, "H9": true, "H10": true, "H11": true, "H12": false}

Latency s/seed (aligned, descriptive): {"v41": 0.00334, "static_allow": 0.0023, "static_deny": 0.00229, "ema_cosine": 0.00256, "sign_pooled": 0.00243, "oracle": 0.00242}

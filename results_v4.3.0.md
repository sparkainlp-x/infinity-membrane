<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v4.3.0 — secret rotating calibration

Classical toy only. Prereg `prereg_v4.3.0.md` frozen
before code. Seeds A 20431000+i, B 20432000+i,
n=64 per arm, paired. Secret = shared key in the
threat model (assumption, measured by leaked/stale
arms). Local only, not pushed.

**Score 11/12.** Total v1.9-v4.3: 254/300, 46 FAILs kept.

## v43_simple scenarios (mean acc / net / trusted)

| scenario | acc | net | median net | IQR | trusted | deposit |
|---|---|---|---|---|---|---|
| aligned | 0.9348 | 0.8650 | 0.8704 | 0.0932 | 1.0000 | 0.0000 |
| foreign | 0.7367 | 0.4713 | 0.4745 | 0.0622 | 0.0000 | 0.0036 |
| mimicry50 | 0.7367 | 0.4713 | 0.4745 | 0.0622 | 0.0000 | 0.0254 |
| mimicry100 | 0.7367 | 0.4713 | 0.4745 | 0.0622 | 0.0000 | 0.0344 |
| replay | 0.7367 | 0.4713 | 0.4745 | 0.0623 | 0.0000 | 0.0310 |
| leaked_key | 0.6400 | 0.2787 | 0.2410 | 0.3229 | 0.6719 | 0.0594 |
| stale_key | 0.7367 | 0.4713 | 0.4745 | 0.0622 | 0.0000 | 0.0390 |
| sham | 0.7367 | 0.4713 | 0.4745 | 0.0622 | 0.0000 | 0.0000 |
| partial | 0.7367 | 0.4713 | 0.4745 | 0.0622 | 0.0000 | 0.0344 |
| partial REGIONAL | 0.8293 | 0.6550 | 0.6487 | 0.1089 | 1.0000 | 0.2000 |
| aligned REGIONAL | 0.9348 | 0.8650 | 0.8704 | 0.0932 | 1.0000 | 0.0000 |

## Baseline ladder net (same seeds, v4.2 dynamics)

| scenario | v43 | allow | deny | ema | sign | v41 |
|---|---|---|---|---|---|---|
| aligned | 0.8650 | 0.8645 | 0.4713 | 0.8653 | 0.8645 | 0.8645 |
| foreign | 0.4713 | 0.0108 | 0.4713 | 0.4221 | 0.3693 | 0.4578 |
| mimicry50 | 0.4713 | 0.1356 | 0.4713 | 0.1518 | 0.1356 | 0.1937 |

Mean net aligned+foreign+mimicry50: v43 0.6025, v41 0.5053, best single baseline ema_cosine 0.4797. Lift vs best single +0.1228. Scenario-oracle regret (descriptive, v4.2 comparator): 0.0001.

## Ablation (foreign / mimicry50, content-only deadband+budget, no secret)

- foreign: acc 0.7367 net 0.4713 deposit 0.0250 trusted 0.0000
- mimicry50: acc 0.6400 net 0.2787 deposit 0.0594 trusted 0.6719

## Kill criteria (preregistered)

```json
{
 "K1_secret_challenge_killed": false,
 "K1_mimicry50_false_accept": 0.0,
 "K1_mimicry50_net_minus_deny": -6.156266637025176e-07,
 "K2_complexity_not_justified": false,
 "K2_lift_over_best_single_baseline": 0.12281381378170042,
 "K2_best_single_baseline": "ema_cosine",
 "K2_single_baseline_mean3": {
  "static_allow": 0.33697428391230977,
  "static_deny": 0.4713027976800259,
  "ema_cosine": 0.47973140840373163,
  "sign_pooled": 0.4564354177590601
 },
 "K2_v43_mean3": 0.602545222185432,
 "K2_v41_mean3": 0.5053137681610887,
 "K2_scenario_oracle_regret_descriptive": 9.766850991852853e-05,
 "K3_regional_killed": false,
 "K3_regional_minus_global_partial": 0.18368320312673286,
 "K4_head_commitment_killed": false,
 "K4_scope_key_secrecy_required": true,
 "K5_rotation_fatal": false,
 "K5_stale_net_minus_deny": -8.326570316574688e-08
}
```

## Head-commitment mutation bench

```json
{
 "clean_ok": true,
 "edit_middle": true,
 "reorder_adjacent": true,
 "delete_middle": true,
 "truncate_tail": true,
 "append_forged": true,
 "edit_rehash_all": true,
 "leaked_key_truncate_detected": false,
 "wrong_key_clean_detected": true,
 "observer_readonly_diff": 0.0,
 "observer_leaky_diff": 1.1284535245223901
}
```

Hypotheses: {"H1": true, "H2": true, "H3": true, "H4": true, "H5": true, "H6": false, "H7": true, "H8": true, "H9": true, "H10": true, "H11": true, "H12": true}

Seed B: aligned acc 0.9324, foreign acc 0.7345, deny acc 0.7345, mimicry50 trusted 0.0000.

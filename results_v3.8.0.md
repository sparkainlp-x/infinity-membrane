<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v3.8.0 — observer with noise input (12/12)
Classical toy only. Observer = read-only channel
y_t = x_t + sigma*N(0,1), separate RNG stream; noise enters
the read, never the state (leaky arm excepted, negative
control). No quantum/brain/nature claim. Prereg frozen
before code/run, seeds 20381000+i / 20382000+i, n=128,
ceiling bars. Jean: observer need a noise input.

| mode | sigma | true_acc | net | est_acc | est_err | est_sym | state_diff |
|---|---|---|---|---|---|---|---|
| no_observer | - | 0.9042 | 0.8042 | 0.9042 | 0.0000 | 0.0117 | 0.0 |
| obs_s0 | 0.0 | 0.9042 | 0.8042 | 0.9042 | 0.0000 | 0.0117 | 0.0 |
| obs_s01 | 0.1 | 0.9042 | 0.8042 | 0.9042 | 0.0000 | 0.1150 | 0.0 |
| obs_s03 | 0.3 | 0.9042 | 0.8042 | 0.9034 | 0.0010 | 0.3432 | 0.0 |
| obs_s06 | 0.6 | 0.9042 | 0.8042 | 0.8580 | 0.0462 | 0.6861 | 0.0 |
| obs_s10 | 1.0 | 0.9042 | 0.8042 | 0.7631 | 0.1411 | 1.1434 | 0.0 |
| denoised_s10 | 1.0 | 0.9042 | 0.8042 | 0.9003 | 0.0044 | 0.0000 | 0.0 |
| sham_obs | 0.3 | 0.9042 | 0.8042 | 0.4958 | 0.4084 | 1.1295 | 0.0 |
| leaky | 1.0 | 0.7247 | 0.4474 | 0.6522 | 0.0726 | 1.1540 | 1.9630 |

What holds: READ-ONLY INVARIANT IS NOW REAL, not obs-obs —
paired same-seed trajectories with/without observer are
bit-identical (state_diff max exactly 0.0, net_diff 0.0) at
every sigma 0..1.0, both seed sets. Noise degrades only the
ESTIMATE: est_acc 0.9042 -> 0.7631 at sigma=1.0, monotone;
est_sym inflates ~linearly in sigma (0.0117 -> 1.1434) while
true sym_error never moves. Denoising (mean last 4 reads +
mirror average) recovers est_acc to 0.9003, est_err 0.0044.
Sham observer (shuffled signs) sits at chance 0.4958.
Leaky observer breaks the invariant detectably
(state_diff 1.9630) and hurts: net 0.8042 -> 0.4474,
true_acc 0.9042 -> 0.7247 — proof the invariant test can
fail, so its passing in obs arms means something.

Honest caveats kept: denoised est_sym = 0.0000 is
tautological (mirror-averaging forces symmetry by
construction); only its est_acc recovery is evidence.
Observer estimate uses final read only (denoised: last 4);
no observer-driven control tested — the moment estimates
feed back into dosing, read-only ends and a new prereg is
needed. Calibration rows undamaged by construction.
Next falsifiable: observer-estimated gate dosing under
noise (feedback arm, invariant expected to break by design,
score net vs sigma), correlated/structured noise, read
budget frontier (K reads vs est_err).
Total v1.9-v3.8: 203/240, 37 FAILs kept. Local only, not pushed.

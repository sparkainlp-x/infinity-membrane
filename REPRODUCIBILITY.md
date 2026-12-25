<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Reproducibility — Infinity Membrane

Classical toy simulation only. This file records the exact environment,
commands, seed map, and file hashes needed to reproduce the stored
results. Snapshot taken 2026-12-22 (23:32 AST); hashes below cover the
versioned science artifacts (preregs, run scripts, modules, tests,
results, lock file) as of that snapshot. Documentation, HTML games,
`examples/`, and this file itself are excluded from the hash list, so
doc edits do not invalidate it. If a listed file changes, its hash must
be regenerated and the change explained — never silently.

## Environment (measured, not assumed)

| Component | Exact version |
|---|---|
| CPython | 3.11.10 |
| numpy (only runtime dependency) | 2.4.6 |
| pytest (test stack) | 9.2.0 |
| iniconfig | 2.3.1 |
| packaging | 26.3 |
| pluggy | 1.7.0 |
| Pygments | 2.21.0 |
| Platform of record | Linux x86_64, glibc 2.39 |

Pinned in `requirements-lock.txt` (the interpreter version cannot be
expressed there; use CPython 3.11.10 to create the venv).

Caution: a bare system `python3` on the authoring machine is CPython
3.12.3 with numpy 1.26.4 and no pytest. That interpreter is **not** the
environment of record and was not used for verification. Always run
through the locked venv below; `python3 run_vXXX.py` in README means
the venv's python once activated.

## Deterministic setup and commands

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
export PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
```

Single-thread BLAS + fixed hash seed remove the two usual sources of
run-to-run float/ordering drift. All randomness comes from
`numpy.random.default_rng` (PCG64) with explicit integer seeds — there
is no unseeded `random`, no wall-clock input to any scored quantity
(one exception below), no network, no parallelism in the code.

Tests (74 tests at snapshot):

```bash
.venv/bin/python -m pytest -q -p no:cacheprovider
```

Version runs — **warning: every `run_v*.py` overwrites its
`results_v*.json` (and `.md` where present) in the current directory.**
Copy the repo (or at least the stored results) aside first, run from
the repo root, then compare hashes:

```bash
cp -a . /tmp/infinity-check && cd /tmp/infinity-check
.venv/bin/python run_v010.py   # v0.1.0
.venv/bin/python run_v020.py   # v0.2.0
.venv/bin/python run_v030.py   # v0.3.0
.venv/bin/python run_v040.py   # v0.4.0
.venv/bin/python run_v050.py   # v0.5.0 (timing fields differ, see below)
.venv/bin/python run_v060.py   # v0.6.0
.venv/bin/python run_v061.py   # v0.6.1
.venv/bin/python run_v062.py   # v0.6.2
.venv/bin/python run_v070.py   # v0.7.0
.venv/bin/python run_v080.py   # v0.8.0
.venv/bin/python run_v090.py   # v0.9.0
.venv/bin/python run_v100.py   # v1.0.0
.venv/bin/python run_v110.py   # v1.1.0
sha256sum results_v*.json      # compare with the hash list below
```

Known non-byte-identical output: `run_v050.py` stores wall-clock
compute-cost fields (`caps.*.sec_per_run`, `sec_per_bubble_step`,
`sec_per_spawn`, from `time.perf_counter`). Those three fields per cap
will differ on every rerun and on every machine; all scored quantities
in `results_v0.5.0.json` are seed-determined. Compare v0.5.0 with those
fields excluded. No other run script reads the clock.

## Seed map

Every scored arm uses paired seeds: the same seed list for each arm in
a version, primary + robustness/A+B splits, fresh per version and
disjoint from earlier versions and from the pilot block. Ranges are
inclusive–exclusive as written in code (`range(base, base+96)`).

| Version | Script | Primary / A seeds | Robustness / B seeds | n per split |
|---|---|---|---|---|
| pilot (excluded from scoring) | — | 990000–990031 | — | 32 |
| v0.1.0 | `run_v010.py` | 1410000–1410095 | 1420000–1420095 | 96 |
| v0.2.0 | `run_v020.py` | 2410000–2410095 | 2420000–2420095 | 96 |
| v0.3.0 | `run_v030.py` | 3410000–3410095 | 3420000–3420095 | 96 |
| v0.4.0 | `run_v040.py` | 4410000–4410095 | 4420000–4420095 | 96 |
| v0.5.0 | `run_v050.py` | 5410000–5410095 | 5420000–5420095 | 96 |
| v0.5.0 scaling | `run_v050.py` | 5430000–5430015 | 5440000–5440015 | 16 |
| v0.6.0 | `run_v060.py` | 6410000–6410095 | 6420000–6420095 | 96 |
| v0.6.1 | `run_v061.py` | 6510000–6510095 | 6520000–6520095 | 96 |
| v0.6.2 | `run_v062.py` | 6610000–6610095 | 6620000–6620095 | 96 |
| v0.7.0 | `run_v070.py` | 7710000–7710095 | 7720000–7720095 | 96 |
| v0.8.0 | `run_v080.py` | 8810000–8810095 | 8820000–8820095 | 96 |
| v0.9.0 | `run_v090.py` | 9910000–9910095 | 9920000–9920095 | 96 |
| v1.0.0 | `run_v100.py` | 10110000–10110095 | 10120000–10120095 | 96 |
| v1.1.0 | `run_v110.py` | 11110000–11110095 | 11120000–11120095 | 96 |
| v1.2.0 | `run_v120.py` | 12110000–12110095 | 12120000–12120095 | 96 |
| v1.3.0 | `run_v130.py` | 13110000–13110095 | 13120000–13120095 | 96 |
| v1.4.0 | `run_v140.py` | 15110000–15110095 | 15120000–15120095 | 96 |

Derived streams (same for every version that uses them):

- `infinity.run(seed)`: `SeedSequence(seed).spawn(6)` in fixed order
  `r_init, r_weak, r_car, r_noise, r_portal, r_spawn`, each wrapped in
  `default_rng`; plus the ellipse-scramble stream
  `default_rng(SeedSequence([seed, 3400000]))`.
- `checks_8_9.analyze_run` (v0.4.0 shuffle nulls):
  `default_rng(SeedSequence([seed, 4400000]))`.
- `checks_v050.analyze_run` (v0.5.0 shuffle nulls):
  `default_rng(SeedSequence([seed, 5400000]))`.
- `collision.collide`, `collision_v070.collide2`, `brain_water.run`,
  `crystal_symmetry.run`, `voltage.run`, and the three `binaural`
  functions: `default_rng(seed)` directly, one stream per call.
- `crystal_symmetry.random_layout` defaults to seed 7 (the fixed
  "random12" layout in v0.9.0 is therefore identical for every seed —
  a fixed layout control, not a per-seed draw).
- `binaural.beat_estimate` defaults to seed 0; v1.1.0 passes the split
  seeds explicitly (first 24 per split for beat estimates, all 96 for
  PLV / ring-correlation arms).
- `avatar_config.py` and `holographic_symbols.py`: no RNG, fully
  deterministic transforms of their inputs.
- Tests use small fixed seeds only (0–4 in `test_infinity.py`, 1 in
  `test_binaural.py`/`test_crystal_symmetry.py`, 500–507 arm check,
  8810000–8810023 in `test_brain_water.py`); seed-disjointness between
  versions is itself asserted in `test_infinity.py`.

## Clean-run verification (2026-12-22)

Performed in a fresh copy of the repo (no `__pycache__`, no
`.pytest_cache`) with the locked environment above and the
deterministic env vars set:

- Full test suite: **74 passed** in 3.54 s.
- `run_v110.py` rerun twice: `results_v1.1.0.json` byte-identical to
  the stored file both times (SHA-256
  `cf1ee61a592552d54e52ba10b8db2544effbe484baa208391a5e11851135df93`),
  stdout identical between the two reruns; score 9/10 both splits.
- `run_v062.py` rerun once: `results_v0.6.2.json` byte-identical to
  the stored file (SHA-256
  `eab7fe5d70a80177ebb5cfca2ccb91e86cc078b4f764cec2dd1d3a80cb8b800c`);
  score 8/9, H3 the kept FAIL.

The remaining version scripts were not rerun in this verification;
their stored hashes below are the comparison target for a full audit.

## SHA-256 hashes (snapshot 2026-12-22)

Verify with `sha256sum -c` on the block below from the repo root.

```text
7455238e7ff0dc28d37a7aafae6446f6ad29244fbb37b06d65b70fa85d70cda7  avatar_config.py
ed34dadc281aaabf4d39df1464a2820a8a20eb91ed2f5a1ac697eeaa150613be  binaural.py
81caf155e5d948ddbf42dd4ff9d952b0f937e0434a68e8373f3948b0431575de  brain_water.py
3fdac34b451746851ac4090c0bde0cc4e394e25b54e214c1c3f314b6da81b19d  checks_8_9.py
e5e7bb97e5adcc45e870edb567eb55202312b3b8c771349ccbff54a6c6222dc3  checks_v050.py
1be846aec91df50285aab46d5370e61ca3350f18a97cbff5bcf2664e251a40e1  collision-game.html
23b811c864ae18e0a1856d550659ff029f8f3305880f39b7c0cf16123c9c3ee4  collision.py
8a7bf632a4842f2e9a92d9476b578b07e09d3eb7c14db041be743c09d15e840a  collision_v070.py
39cb81d8c153bc60b02ae5d7e9faf75bdfdec7f52acf36df851a7b92946e5d0e  crystal_symmetry.py
125f43eb24ba078e73b631976050d22d8fc8c45f33d1acddd62134be267ad8bb  holographic_symbols.py
fe816c9f81246e23f5eeeee8c86cda221bdb914f7cae99106e7bfd30f1cf6aa2  infinity.py
4559320e6ba801fa52047ebe36b288ce10c579b1b761cdf5bf3ad0804ba24040  prereg_v0.1.0.md
18390a87d6f363b7b36bf59bdeb398dd1145c816dfc271739bb51c45020e8d12  prereg_v0.2.0.md
fdb785508b5cc550ed216c7650d4108c8ff8119e964cc3d82d5b7eaadc96bac2  prereg_v0.3.0.md
b55ce149eaabf50475665a9357fee1f09e5e73f0883bc14664c2214144b21866  prereg_v0.4.0.md
6d79eb869eaaf2af67b7003a7873a5b97dac7440a0330ca17b9e233ab2f436c1  prereg_v0.5.0.md
390f0e8e1f98611621f0e5b8887f2a6b7c86826d7cf7cc3e0b35aa062257f7a6  prereg_v0.6.0.md
45323b871b8be63db8313e0bdf047071cd8edb90629c5d1bc48715543b819395  prereg_v0.6.1.md
7865353e7ea4b347a49455200436254a106696182cc646ff6320948cb5767403  prereg_v0.6.2.md
fa8e99f2fbe59c18fedac8ffd83812f4eb51f4972c5ea82d73f48d6447cdc759  prereg_v0.7.0.md
06552f73f5137c38353ed06324c8d6025127b08d4fc75acb9982795eac187278  prereg_v0.8.0.md
0c8841e93679b91d88aae61c628b739dd1e0783b4e90837657c055c9dc2661d5  prereg_v0.9.0.md
f35f6066f379f8cefddb154ae5a56f819e18e2be3395d64761db09d57c012ce8  prereg_v1.0.0.md
66d89330bbd19c8e6c21a7434c2f7a66f66995fc547411d01324161625b85552  prereg_v1.1.0.md
536a12b9a2420ba5305e51943ede64c3737a00d57e059669e35472ec6e70530f  requirements-lock.txt
b217577f720e7ae8652383505033c09ff356f66afca9daabe09cda3685e865dd  results_v0.1.0.json
085087c0c34e5a5780aa4ebe4c408c69908fae0df68bc7b584f7d43a854867bb  results_v0.1.0.md
4eaa5175690f4dc24c24e538c5e06fffd8eb0e2d2013f52f665493b76ce70557  results_v0.2.0.json
94f8c368e7d3030bcf13f1b1b9570eb6fb52b8222be3c0b7d088e2a296648358  results_v0.2.0.md
315eec4a6a7c3cd8113a45d845f942214cfe8eb40a0521c5fe7d38e5bca37c5d  results_v0.3.0.json
972c3e45987325a73124678722061c3f82e8ee89c857b145ca8a4d5cfbbcee21  results_v0.3.0.md
82599b5c8ab700d7a4e24e3b66357eeac42fa7bca152a235f9b89681750ba7ae  results_v0.4.0.json
d5a0c531fba5d796f1fc2763d5045c43852adf50e7ad6b3e1368463b4f3b5c5a  results_v0.4.0.md
3fc3ff4a33709edb19a3a5af4859e8ce3aadad15743194a76b29969023e18b93  results_v0.5.0.json
3d52c4016d6844fa64c3189a69c036e79d1bae85331bc99ec788042f4e046392  results_v0.5.0.md
27ca5fd3bea3a024dea5246e0faee00c3a1713f76d588d9c6ec191c5745e47ff  results_v0.6.0.json
bf2b205683f69b800ae3f0c8d20c7150fa06e3ca2e7ad6645e814c98cf46133c  results_v0.6.1.json
eab7fe5d70a80177ebb5cfca2ccb91e86cc078b4f764cec2dd1d3a80cb8b800c  results_v0.6.2.json
30c53ff0cd8d988bd445e58836e982c6fd74024bbe757f5bc37be21506845a2b  results_v0.6.2.md
de745a22403806d2db0881bc9f1fcf22746626fa43d51754aa8b427faf02697e  results_v0.7.0.json
06f4720abd4d3347e9c948f7ccdd8ba6692b906d773f9af2b330de15255794cd  results_v0.7.0.md
53456f9e250d2459f31e2628e16d6e6eb2b5c7e11404db2b3dff77da3a656b42  results_v0.8.0.json
185f546f187934c6ba79a05239b9aef178a639c53c18cb12cb76639e56e3eb0e  results_v0.8.0.md
e5d8bca0f29337951ee4dc8bf809f343bc0b1ce1c7b8d3c79d940e9079893307  results_v0.9.0.json
a6bc5085018f2feb689f7a9fae5a87fc615567641230053896c905be64dad0ca  results_v0.9.0.md
e3f30d1b5046d573bb4e9da8078380ddf16f9148be770926cb042c70676e436c  results_v1.0.0.json
79c00767378b0629f8a4a6402338b95b303b8151a45257fecc5ddfd0b6959d40  results_v1.0.0.md
cf1ee61a592552d54e52ba10b8db2544effbe484baa208391a5e11851135df93  results_v1.1.0.json
138f4e610b16626934a1f181b91b3dee286aef9db74b0abf003a84e23d849958  results_v1.1.0.md
cafa8cf676f492789f28ae350a14b5f2ee8c1d669031027e43e94a00900581c5  run_v010.py
7a7c95be63e7e8b8af7be61aef643cac9b9a6603dc37f82cf0efee5e337ed859  run_v020.py
186489c2970a1754477002ff61370a6818576b4bb77ec27eebd88b5b5244a48a  run_v030.py
155397fe80a98bc2af410f1c274966a5586466f525b7b9b402adc848b2f70005  run_v040.py
db61d0b4528ef1847bd960b2d860e2e260a73b84886b22454b3d9377987690d0  run_v050.py
556d4825552340f0b1bec7d5e6d3b239f0ec02303a59daab4e32b5e476d88c2c  run_v060.py
bc1a08ded0ea7c0e37e8c20f85052ddc926d298e8f66e70db0df30d9ba21d350  run_v061.py
a444abdc6699ce01774e1eb84b9cf3b476396b00d6417b32a6411160b81875e9  run_v062.py
76945bab74abb3e663e0b2f1840a6241aceba069fbcc4402de4732114939f177  run_v070.py
c5074ad24c15e9617a2ca1e187c2b9a0f8401e7e008c5ffbb6a2bfca423167d4  run_v080.py
713f5db00ecb9267826a83ab54f5c22c4c6c37dd4e6f40a9b0ab87c85aacdd9b  run_v090.py
7b7f0c878f355e0c5beac49160c0794359076a11b7dde6b5ab482af050ee94f8  run_v100.py
21c3564342aef5fdf64bbf7bca5eaf11967a681ff05142e2d1c9871a14e42cfb  run_v110.py
3bcd827ace18eac6448dca56347aadeb9d1f5faea7114d560ad8ba5beff14afc  test_avatar_config.py
a3ea918a28fa8cd4031a1e34422b48a29019dfc16b0f57f249dca618b2be41c1  test_binaural.py
82cb46190e18d9257f4a40a1c153e2b8ce7d9cdb123cb08276ce7af6d37d799c  test_brain_water.py
d693cc37e55970c0f7fe8ea87423849d9b616de8921f22c137b8ce89e45b122b  test_collision.py
f1c958bfcc31973869db165e25714867f095bac6838a12377c4dbe12c09c7b26  test_collision_v070.py
09e5794d27ce11f536b22f2e3d4d601f02c002528c52def16b1c3c39b220f856  test_crystal_symmetry.py
efa6cf824e8af114f93ad698afbb998a066c8c03b23b1d5bf166e8e92f1bc7d0  test_holographic_symbols.py
fbcab0cca840ca931e1737425b1c1b1cb619637e41a7e2ad41fa8053dea531ef  test_infinity.py
f3faa87e8186bdcf1278d4f62607c4201048fa807e6f1f525890c0ddee4752d2  test_voltage.py
b53b70db52d451c6211ddad2b5e62411621a5052279ee77a6f19e5596ab60886  voltage.py
```

## Addendum 2026-12-24 — v3.9.0 to v4.2.0 (Phase 0)

The snapshot above predates v2.8.0. Current local state:
v4.2.0, tests 277/277, total v1.9.0-v4.2.0 243/288,
45 FAILs kept. Public main then was v3.8.0 `effd88b`;
v3.9.0-v4.3.0 pushed 2026-12-24 (see below).
Zenodo DOI 10.5281/zenodo.25590317 is v2.7.0 only.

Integrity: `SHA256SUMS` and `MANIFEST.sha256` cover
every tree file except caches and themselves.
Verify: `sha256sum -c SHA256SUMS` (exit 0 = clean).
Regenerate after any edit: `python3 make_manifest.py`
then rebuild SHA256SUMS the same way (see report).

Non-destructive replay (legacy runners overwrite
results in the current directory):
`python3 replay.py run_v410.py --out-dir /tmp/replay-v410`
copies .py files to the out-dir and runs there; the
original tree is untouched (verified by hash before/
after, 2026-12-24). `run_v420.py --out-dir DIR` writes
only inside DIR.

Known replay drift, disclosed: run_v410.py replay
scores 11/12 vs stored 10/12. H5 strict inequality
max_klein < max_torus, both mathematically 8.0,
eigensolver noise ~1e-15 flips the bit. Dynamics
identical. Stored FAIL stands. Future spectral
comparisons must use tolerances.

Environment of record unchanged: CPython 3.11.10,
numpy 2.4.6, pytest 9.2.0 (requirements-lock.txt).
v4.2.0 seeds A 20421000+i, B 20422000+i, n=64/arm.

## Addendum 2026-12-24 — v4.3.0

v4.3.0 secret rotating calibration: 11/12, tests
281/281, total v1.9.0-v4.3.0 254/300, 46 FAILs kept
(H6 leaked-key trusted 0.6719 < 0.90 bar). Seeds A
20431000+i, B 20432000+i, n=64/arm. Replay:
`python3 run_v430.py --out-dir /tmp/v430-out`.
Public main: v4.3.0, pushed 2026-12-24 (prior head
v3.8.0 `effd88b`). Zenodo DOI
10.5281/zenodo.25590317 is v2.7.0 only.

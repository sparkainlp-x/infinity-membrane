# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
import pytest
import infinity as I


def test_patterns_mirror_symmetric():
    h = I.mirror_patterns(8, np.random.default_rng(0))
    assert np.array_equal(h, np.flip(h, axis=-1))


def test_ellipse_weights_sum_and_rotation():
    for t in range(40):
        w = I.ellipse_weights(t)
        assert abs(w.sum() - 0.9) < 1e-12
        assert (w > 0).all()
    w0, w5 = I.ellipse_weights(0), I.ellipse_weights(5)
    assert not np.allclose(w0, w5)          # phase really rotates
    wf = I.ellipse_weights(7, ecc=0.0)
    assert np.allclose(wf, 0.3)             # fixed = equal thirds


def test_run_deterministic():
    a, b = I.run(123), I.run(123)
    assert a["crystallized"] == b["crystallized"]
    assert a["traj"] == b["traj"]


def test_observer_readonly_zero_diff():
    plain = I.run(1410000, return_state=True)
    calls = []
    obs = I.run(1410000, observer=True,
                observer_hook=lambda t, v: calls.append(v.flags.writeable),
                return_state=True)
    assert len(calls) == I.STEPS and not any(calls)
    assert float(np.max(np.abs(plain["x"] - obs["x"]))) == 0.0


def test_no_recreate_no_spawns():
    r = I.run(7, recreate=False)
    assert r["spawns"] == 0 and r["bubbles_final"] == 4
    assert r["max_generation"] == 0


def test_recreation_respects_cap():
    r = I.run(7, bubbles=1, bmax=6)
    assert r["bubbles_final"] <= 6
    assert r["spawns"] == r["bubbles_final"] - 1


def test_portal_none_is_ablation():
    a = I.arm(range(500, 508))
    b = I.arm(range(500, 508), portal_mode="none")
    assert a["crystallized"] != b["crystallized"]


def test_invalid_args():
    with pytest.raises(ValueError):
        I.run(1, portal_mode="magic")
    with pytest.raises(ValueError):
        I.run(1, ellipse="spiral")
    with pytest.raises(ValueError):
        I.run(1, rho=1.5)


def test_cryst_bounds_and_D():
    r = I.run(99)
    assert 0.0 <= r["crystallized"] <= 1.0
    assert 0.0 <= r["self_knowing_D"] <= 1.0
    assert r["symmetry_error"] >= 0.0


def test_v02_canonical_frozen_fields():
    assert I.V02_CANONICAL == {"membranes": 2, "ellipse": "fixed",
                               "portals": 0.30, "portal_mode": "gated",
                               "calib": 3.0, "bmax": 24}
    assert I.V01_CANONICAL == {}


def test_v02_seeds_disjoint_from_v01_and_pilot():
    import run_v010
    import run_v020
    v02 = set(run_v020.SPLITS["primary"]) | set(
        run_v020.SPLITS["robustness"])
    v01 = set(run_v010.SPLITS["primary"]) | set(
        run_v010.SPLITS["robustness"])
    pilot = set(range(990000, 990032))
    assert len(v02) == 192 and not (v02 & v01) and not (v02 & pilot)


def test_v02_run_bounds_and_cap24():
    r = I.run(777, **I.V02_CANONICAL)
    assert 0.0 <= r["crystallized"] <= 1.0
    assert 4 <= r["bubbles_final"] <= 24
    assert r["spawns"] == r["bubbles_final"] - 4
    assert r["symmetry_error"] >= 0.0


def test_v02_observer_zero_diff():
    plain = I.run(778, return_state=True, **I.V02_CANONICAL)
    obs = I.run(778, observer=True, observer_hook=lambda t, v: None,
                return_state=True, **I.V02_CANONICAL)
    assert float(np.max(np.abs(plain["x"] - obs["x"]))) == 0.0


def test_v03_canonical_equals_v02_and_bit_identical():
    assert I.V03_CANONICAL == I.V02_CANONICAL
    # stored v0.2.0 primary seed 2410000 crystallized (results json)
    r = I.run(2410000, **I.V03_CANONICAL)
    assert r["crystallized"] == 0.88623046875


def test_scrambled_is_matched_null():
    kw = {k: v for k, v in I.V03_CANONICAL.items() if k != "ellipse"}
    a = I.run(4242, ellipse="scrambled", **kw)
    b = I.run(4242, ellipse="scrambled", **kw)
    assert a["crystallized"] == b["crystallized"]      # deterministic
    c = I.run(4242, ellipse="rotating", **kw)
    assert a["crystallized"] != c["crystallized"]      # identity broken
    # weight multiset preserved each step by construction
    for t in range(20):
        w = I.ellipse_weights(t)
        assert abs(w.sum() - 0.9) < 1e-12


def test_cull_removes_best_half_and_regrows():
    r = I.run(4243, steps=55, cull_at=40, **I.V03_CANONICAL)
    assert r["culled"] == 12
    assert r["post_cull_cryst"] < r["pre_cull_cryst"]
    assert r["bubbles_final"] == 24                    # regrown to cap
    r0 = I.run(4243, **I.V03_CANONICAL)
    assert r0["culled"] == 0 and r0["pre_cull_cryst"] is None


def test_inheritance_delta_recorded():
    r = I.run(4244, **I.V03_CANONICAL)
    assert len(r["spawn_deltas"]) == r["spawns"] == 20
    assert abs(r["inheritance_delta"]
               - float(np.mean(r["spawn_deltas"]))) < 1e-12
    assert -1.0 <= r["inheritance_delta"] <= 1.0


def test_v03_seeds_disjoint():
    import run_v010
    import run_v020
    import run_v030
    v03 = set(run_v030.SPLITS["primary"]) | set(
        run_v030.SPLITS["robustness"])
    old = (set(run_v010.SPLITS["primary"])
           | set(run_v010.SPLITS["robustness"])
           | set(run_v020.SPLITS["primary"])
           | set(run_v020.SPLITS["robustness"])
           | set(range(990000, 990032)))
    assert len(v03) == 192 and not (v03 & old)


def test_D_final_and_portal_flux_bounds():
    r = I.run(4245, **I.V03_CANONICAL)
    assert 0.0 <= r["D_final"] <= 1.0
    assert r["portal_flux"] >= 0.0
    rn = I.run(4245, portal_mode="none",
               **{k: v for k, v in I.V03_CANONICAL.items()
                  if k != "portal_mode"})
    assert rn["portal_flux"] == 0.0


def test_v04_chsh_ceiling_and_wave_flaw():
    import checks_8_9 as C
    rng = np.random.default_rng(0)
    # aligned classical phases: paste S_wave exceeds 2 (flaw),
    # proper CHSH never does
    aligned = np.column_stack([np.zeros(500), np.zeros(500)])
    assert C.wave_correlator_paste(aligned) > 2.0
    assert C.chsh_proper(aligned) <= 2.0 + 1e-9
    for _ in range(20):
        pairs = rng.uniform(-np.pi, np.pi, size=(300, 2))
        assert C.chsh_proper(pairs) <= 2.0 + 1e-9


def test_v04_pt_residual_synthetic():
    import checks_8_9 as C
    rng = np.random.default_rng(1)
    base = rng.standard_normal((4, 2, 16, 16))
    base = 0.5 * (base + np.flip(base, axis=-1))   # mirror-symmetric
    snaps = [base.copy() for _ in range(40)]
    assert C.pt_residual(snaps) < 1e-9
    noisy = [base + 0.03 * rng.standard_normal(base.shape)
             for _ in range(40)]
    # noise floor: sigma=0.03 alone puts residual >> 1e-3
    assert C.pt_residual(noisy) > 0.01


def test_v04_mi_and_visibility_synthetic():
    import checks_8_9 as C
    rng = np.random.default_rng(2)
    a = rng.standard_normal(512)
    assert C.mutual_info_binned(a, a) > 0.5
    assert C.mutual_info_binned(a, rng.standard_normal(512)) < 0.1
    assert abs(C.phase_visibility(np.zeros(4)) - 1.0) < 1e-12
    assert C.phase_visibility(
        np.array([0.0, np.pi / 2, np.pi, 3 * np.pi / 2])) < 1e-9


def test_v04_seeds_disjoint_and_protocol():
    import checks_8_9 as C
    import run_v010
    import run_v020
    import run_v030
    import run_v040
    v04 = set(run_v040.SPLITS["primary"]) | set(
        run_v040.SPLITS["robustness"])
    old = (set(run_v010.SPLITS["primary"])
           | set(run_v010.SPLITS["robustness"])
           | set(run_v020.SPLITS["primary"])
           | set(run_v020.SPLITS["robustness"])
           | set(run_v030.SPLITS["primary"])
           | set(run_v030.SPLITS["robustness"])
           | set(range(990000, 990032)))
    assert len(v04) == 192 and not (v04 & old)
    assert C.V04_PROTOCOL["ellipse"] == "rotating"
    assert C.V04_PROTOCOL["recreate"] is False
    assert C.V04_PROTOCOL["portals"] == 0.30


def test_v05_mechanisms_default_off_canonical_bit_identical():
    # stored v0.2.0 primary seed, mechanisms default off
    r = I.run(2410000, **I.V03_CANONICAL)
    assert r["crystallized"] == 0.88623046875


def test_v05_projection_exact_symmetry_and_locked_weights():
    r = I.run(5410000, ellipse="locked", symmetry_project=True,
              anneal_at=20, recreate=False, steps=80,
              **{k: v for k, v in I.V03_CANONICAL.items()
                 if k != "ellipse"})
    assert r["symmetry_error"] == 0.0
    assert 0.0 <= r["crystallized"] <= 1.0


def test_v05_fullcycle_and_cmi_synthetic():
    import checks_v050 as V
    rng = np.random.default_rng(3)
    base = rng.standard_normal((4, 2, 16, 16))
    snaps = [base.copy() for _ in range(80)]
    assert V.full_cycle_residual(snaps) < 1e-9
    noisy = [base + 0.03 * rng.standard_normal(base.shape)
             for _ in range(80)]
    assert V.full_cycle_residual(noisy) > 0.01
    h = np.tile(I.mirror_patterns(2, rng)[None], (4, 1, 1, 1))
    te = V.transfer_entropy(snaps, h, np.random.default_rng(4))
    assert abs(te) < 0.05


def test_v05_seeds_disjoint():
    import run_v010, run_v020, run_v030, run_v040, run_v050
    v05 = set()
    for d in (run_v050.SPLITS, run_v050.SCALE_SPLITS):
        for v in d.values():
            v05 |= set(v)
    old = set(range(990000, 990032))
    for m in (run_v010, run_v020, run_v030, run_v040):
        for v in m.SPLITS.values():
            old |= set(v)
    assert not (v05 & old)


def test_v05_scaling_one_bubble_grows():
    kw = {k: v for k, v in I.V03_CANONICAL.items() if k != "bmax"}
    r = I.run(5430000, bubbles=1, bmax=48, steps=200,
              ellipse="locked", symmetry_project=True,
              anneal_at=20, **{k: v for k, v in kw.items()
                               if k != "ellipse"})
    assert r["bubbles_final"] == 48
    assert r["max_generation"] >= 4
    assert r["crystallized"] >= 0.80

<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v1.1.0 — Binaural frequency, crystal brain-water voltage (toy)
Frozen 2026-12-22 before v1.1 runs. Jean: "Binaural frequency."
Pilot on excluded seeds 900000s disclosed; bars below frozen after
pilot, before fresh runs. Fresh paired seeds 11110000+i /
11120000+i, n=96+96 for stochastic arms. FAILs kept.
Classical toy audio/signal ONLY: left/right carriers fc-/+delta/2,
envelope beat at delta, Kuramoto membrane phase-locking in
software, C6 crystal ring passive microvolt sensing (v0.8-v1.0
chain). NO brain entrainment, EEG, medical, healing, consciousness
or stimulation claim. Demo volume capped -12 dBFS, flash <=3 Hz
(WCAG 2.2 SC 2.3.1), listener starts/stops ordinary headphone sound.

- H1 beat recovery: estimated beat within 0.5 Hz of delta for
  delta = 4/10/20/40 Hz at fc=200, noise 0.05 (all required)
- H2 mono null: delta=0 peak power fraction < 0.10 and
  delta=10 peak power fraction > 0.40
- H3 carrier invariance: |beat(fc=100) - beat(fc=400)| <= 0.5 Hz
  at delta=10
- H4 membrane locking: PLV(coupling=2, delta=10) >
  PLV(coupling=0, delta=10) + 0.20
- H5 Arnold tongue: PLV(delta=10) > PLV(delta=40) + 0.20 and
  PLV(delta=10) > PLV(delta=4) + 0.20 at coupling=2
  (oscillators centred 10 Hz)
- H6 voltage sensing: ring corr(50 uV) >= corr(10 uV) - 0.01
  symmetric source, noise floor 1 uV (plateau expected)
- H7 symmetry prior cost: C6 projection on asymmetric source
  corr < no projection - 0.02 at 50 uV
- H8 symmetry prior benefit: C6 projection on symmetric source
  corr > no projection + 0.02 at 50 uV
- H9 observer shadow diff exact 0.0, write raises
- H10 safety validator rejects entrainment/medical/stimulation/
  volume >-12 dBFS/flash >3 Hz, accepts capped toy config

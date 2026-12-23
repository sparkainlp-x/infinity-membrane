<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v1.1.0 — Binaural frequency, crystal brain-water voltage (toy)
Frozen prereg `prereg_v1.1.0.md` (pilot on excluded 900000s
disclosed), fresh paired seeds 11110000+i / 11120000+i, n=96+96
stochastic arms. **9/10 both seed sets, H8 FAIL kept.**
Classical toy audio/signal ONLY. No brain entrainment, EEG,
medical, healing, consciousness or stimulation claim.

| arm | A | B |
|---|---|---|
| beat estimate delta 4/10/20/40 Hz | exact | exact |
| mono peak power / beat10 power | .024/.512 | .027/.512 |
| carrier 100 vs 400 Hz beat | 10.0/10.0 | 10.0/10.0 |
| PLV coupled delta10 | .809 | .796 |
| PLV uncoupled delta10 | .352 | .313 |
| PLV delta4 / delta40 | .156/.030 | .164/.029 |
| ring sym 10 uV / 50 uV corr | .548/.559 | .573/.586 |
| ring sym + C6 projection | .572 | .593 |
| ring asym / asym + projection | .685/.278 | .695/.293 |

- H1-H3 PASS beat recovered exact, mono null, carrier invariant:
  envelope arithmetic, as designed.
- H4/H5 PASS membrane phase-locks in software near its 10 Hz
  centre (PLV .81/.80), Arnold tongue: delta4 .16, delta40 .03.
  This is Kuramoto arithmetic, not a brain result.
- H6 PASS voltage plateau 50 vs 10 uV (+.011/+.013).
- H7 PASS symmetry prior cost asymmetric (-.407/-.402).
- H8 FAIL symmetry benefit symmetric (+.013/+.008, bar +.02):
  at 50 uV / 1 uV floor there is little noise left for orbit
  averaging to remove. Bar not moved.
- H9 PASS observer diff 0.0, write raises.
- H10 PASS validator rejects entrainment/medical/stimulation/
  volume >-12 dBFS/flash >3 Hz; demo capped, static visual.

Reading: binaural beat is exact envelope arithmetic and a
software membrane locks to it only near resonance. Combined with
v1.0 voltage (7/10), the chain's real bottlenecks remain offset
clipping, common-mode mismatch, and wrong symmetry priors — not
beat frequency. Demo: `binaural-game.html` (headphones, capped
volume, start/stop, no flash). Next falsifiable: projection
benefit at 5 uV / higher noise floor; locking bandwidth vs
coupling strength sweep.

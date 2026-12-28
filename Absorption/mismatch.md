# 30Y · Check how bright the two waves were before subtracting

[Research record](README.md) · [Literature and design](mismatch-protocol.md) · [Proof](mismatch-proof.md)

Two almost equal numbers can have a small difference. Did two small waves produce it? Or did two enormous waves almost cancel? When the reference on one screen is even slightly out of step with the other, that distinction matters.

**A false signal is possible.** Give both screens the same bright coherent wave. As the common reference turns, let the relative error vary smoothly by at most .000003 radians. The difference of the two readings can now have the dip that our [lower test](grid.md) looks for. The incoming waves can be fixed well before the reference is chosen.

![Tiny phase differences can turn very large nearly equal readings into a misleading small difference. The count of large readings catches the failure.](mismatch.png)

## One more number from the same experiment

Count how often the magnitude of the late reading exceeds six in the calibrated units. Keep every pair in both score averages. If the alarm count is too high, draw no conclusion about either end of the interval.

| Simulated input | Mean lower score | Mean upper score | Alarms in 262,144 gates |
|---|---:|---:|---:|
| Intended pulse | −.0691 | .8165 | 0 |
| Late list shuffled | +.5219 | .7024 | 0 |
| Bright control | −.2459 | ≈0 | 262,144 |

The bright control alone would give a false exclusion on the low side, despite coming from a compatible oscillator at .70. It fails the alarm check. [Disabling just the alarm](mismatch-sample.csv) restores the mistake.

**Why counting large readings helps.** A long arrow viewed from random directions usually looks long. Even if the underlying field is unknown, a mathematically blurred version has a positive distribution of arrows. We can bound the fraction of very long ones from the alarm count. Shorter arrows change little under a small turn. For longer ones, each score has a hard limit on its size. Combining those two facts bounds the total error.

The [proof and proposed test](mismatch-proof.md) allow four alarms and require the low score below −.044 and the high score above .800 to exclude both outside ranges. The simulation is evidence about the equations. It provides no measurements of the actual alignment or response of real sensors. A detector that clips silently could hide precisely the readings this check needs.

The result places **no upper bound on total energy**. A tiny fraction of the pulses can still carry enormous energy. The next question is how much occupation of a single excitation can be inferred inside the surviving oscillator models.

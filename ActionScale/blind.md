# 33I · Which phase can a detector afford to ignore?

[Research record](README.md) · [Mathematical argument](blind-proof.md) · [Prior work and protocol](blind-protocol.md) · [Previous example](credit.md)

Imagine a recorder with a clock and one wire. By noon it has recorded all the signed wave motion up to noon. Could it report something useful by then while ignoring the same quarter-cycle shift of **every** frequency in the signal?

**No, under two precise conditions.** The recorder must allow general broadband histories, including long tails. Its answer must vary continuously with the input measured in the action norm, or it must assign a nonnegative amount bounded by the action. In either case an exactly phase-independent answer can only be constant. For the second kind of recorder that constant is zero.

## The surprising part of turning a pulse

Start a pulse a tenth of a time unit after noon. Its signed field is positive for one unit, then negative for one, then silent. The running account of [33H](credit.md) correctly reports zero at noon. Now turn **every frequency** by a quarter cycle and play this second waveform from its beginning, including its long leading tail. By noon the recorder will already have credited **5.42%** of the action. Both complete pulses carry exactly the same amount.

![The turned example leaves a measurable past. Reproducing a highly oscillating past by turning a future waveform may cost hundreds of millions of units of action.](blind.png)

These are two different preparations. No one operating after noon changed what the recorder had seen. The mathematical operation used to design the second wave mixes times on opposite sides of noon. The name “phase” can obscure this physical difference.

## Why changing the accounting rule cannot fix it exactly

Every wave that starts after noon must give the same report at noon as silence. If the report ignores a quarter turn, every turned version must give that answer too. The remarkable fact is that the past portions of those turned waves can approximate **any** history as closely as desired. Even a limited source leaves the exact result in force, since a large change can be broken into many small comparisons within the limit.

That last argument becomes fragile when the measurements have errors. In the right panel, reproducing one unit of a slowly varying history needs about 6.4 units of action in the original wave. For the fastest example the bill is **453 million**. The horizontal scale counts oscillations in the logarithm of time before noon. This illustrates a mathematical instability. An exact theorem alone gives a poor laboratory tolerance. The [proof](blind-proof.md) builds recorders insensitive to phase to any chosen finite accuracy on a unit budget, each still fully responsive to a specially chosen pulse.

## What could actually be tested?

Use a signed traveling-wave measurement with independent power, time and phase calibration. Program the two traces described above, including the entire earlier part of the second trace to a known error. Integrate the calibrated causal memory through the deadline and normalize to the common complete action. If the **total** uncertainty per reading is bounded by .01, an absolute difference above .02 rejects exact symmetry of that recorder for this pair. The .1-delay example still clears the threshold with both errors adverse. The 1-unit example gives only .0123. The .25 example gives .0373 and can miss the cutoff. [All six examples](blind-pulse.csv) and the [continuous scan](blind-delay.csv) are design calculations. Individual delays were selected for illustration. No device has been tested. Repeated tests require simultaneous control of calibration errors, including tail truncation.

A second wire offering an independent component changes the answer. Turn two real components into each other **at each instant** and add their squares. This [control](blind-channels.csv) is exactly causal and phase insensitive. The distinction matters to the proposed geometry. A common quarter turn of a complete waveform, a rotation of two physical components and the unobservable overall phase of a quantum state have different meanings.

The same obstruction applies to continuous click probabilities on coherent inputs satisfying the two operational conditions. Ordinary wave theory already predicts the effect. It establishes no deviation from quantum mechanics, and supplies neither a unit of action nor a rule selecting one detector.

[Cost table](blind-data.csv) · [Convergence](blind-grid.csv) · [Code](blind.py) · [Plot](blind_plot.py) · [Replay](README.md#replay)

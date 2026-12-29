# 37C · What can a familiar wave tell us about an unfamiliar pulse?

[Current guide](chain.md) · [Mathematical argument](calibrate-proof.md) · [Instrument and checks](calibrate-check.md) · [Prior work](calibrate-protocol.md)

Slide a reference wave across a pulse, changing its phase and size. Mark the probability of silence at each setting. Call this picture the pulse's scan. On ordinary wave inputs suppose a machine always moves the whole picture by a known amount when we add a reference.

**Does the same rule work for an unknown pulse?** We can make it work with a small extra step.

## Borrow a reference, then return it

Add a random wave to the input. Record its settings. Run the machine, then subtract the wave that the calibration says this extra input should produce. Use a fresh random choice with a continuous density. It can come from a small disk. Keep every trial.

Here is the reason to trust the procedure, given the measured mixture rules. Consider two ways to prepare an input.

1. Start with the unfamiliar pulse and add a random reference drawn according to the blank scan.
2. Start with blank and add a random reference drawn according to the unfamiliar pulse's scan.

Both preparations have the same scan. This is the same averaging operation with its two ingredients exchanged. If identical randomized preparations are interchangeable, the output of the second recipe tells us an average of the responses of the first. Repeat the comparison with a different center for the random wave. The blank averaging has a special property. It can make differences incredibly small, but it cannot hide an exact difference over a set of positive volume if every center is known exactly.

This fixes the response for almost every added wave. After subtracting its calibrated contribution, we obtain the same predicted scan for every unfamiliar input. Calibrating a reverse device and confirming return in one order on all ordinary waves then gives a two-way inverse on the corrected unknown inputs. That supplies the shift and reversal rules used in the [argument about phase geometry](pairing.md).

## What could still go wrong?

Imagine a mathematical machine that treats one exact displacement differently. A continuous random choice never lands there. A regular grid sometimes does. The [counterexample](calibrate-proof.md#4-a-device-that-reads-an-atom) respects averaging on a restricted family of pulses, yet the raw answer at the exceptional setting is wrong.

![Odd grids hit the exceptional setting and even grids miss it. Rapidly varying differences can be suppressed by many orders of magnitude by averaging.](calibrate.png)

The unmodified machine gives the same answer if its response changes continuously under small input shifts. [Stronger rules for mixed preparations](mixing.md) can supply this continuity in the reconstructed finite-energy theory. In a noisy experiment, exact recovery from averaging can be unstable. An ideal continuum of calibrations remains an assumption.

Ordinary quantum optics already uses coherent waves to determine optical devices. This result identifies how much of that procedure follows from exchangeable measurements before a quantum theory of the device is assumed. The [proposed comparison](calibrate-check.md) predicts 29.49% silence with compensation and 31.04% without it. No experiment has been carried out.

# 36H · Which changes of clock leave a match unchanged?

[Research log](README.md) · [Screen and predictions](clock-protocol.md) · [Derivation](clock-proof.md) · [Checks and instrument](clock-check.md)

Suppose we prepare two waves and ask a receiver whether they match. A perfect copy always passes. Compare two independent pairs. Now mix the two signals in equal proportions, keeping their sum and difference, and do the same to the two references. **Should the chance of passing both tests change?**

If the chance stays the same for every pair, continuity already gives a surprisingly strong answer. The negative logarithm of the pass rate must be a squared distance between the waves, possibly blind to some differences. But we still have to decide how much a high note counts.

## A clock that selects a distance

Plot the accumulated signed wave amplitude over a cycle, the integral of the real field in power-normalized units. Imagine wrapping the plot around a disk. Look at the rim using a disk symmetry that crowds some times together and spreads others apart. Prepare the changed waveform, including the change in slope. Repeat this for signal and reference. The extra assumption is that this **one specific distortion** never changes their chance of matching. Also allow ordinary shifts of the time origin.

![A warped sine primitive and the energy and action of two retimings](clock.png)

Then, up to one calibration, the distance counts each frequency's energy in the difference wave divided by its angular frequency. This is exactly the [minimum cost of filling in the time boundary](../ActionScale/boundary.md). The reason is that our distorted fundamental contains every harmonic in a known proportion. Comparing it with each high note in turn fixes their relative weights. This uses established mathematics about the disk. It gives a way to state the symmetry as a question about two real waveforms.

**A number to check.** Calibrate a cosine primitive to pass against a blank about 37% of the time. With the disk map in the picture, the rate of the clock ranges from one quarter to four times normal. Energy grows to 2.125 times its original value. The distance predicts the same 37% pass rate. A model that simply counts energy predicts 12%. A conventional coherent field with a flat photon efficiency gives the first answer directly from the empty count probability. No new quantum effect is predicted.

## Where the explanation breaks

Try a different smooth clock that speeds up twice per cycle. The sine and cosine costs now change in opposite directions. Even their average increases by 7.92%. There is no nontrivial rule with all our other assumptions that also respects every smooth change of clock.

One disk map is enough for the ideal theorem. It is a poor ruler for very high frequencies because their trace in one fixed waveform becomes tiny. A different disk map can help, at a cost in bandwidth and precision. And a **source** that prepares a known waveform is doing a different job from a **device** that must retime whatever unknown signal arrives.

The usual electromagnetic travel time stays fixed. The auxiliary direction describes a mathematical extension of a time history. We still need a physical reason for the special symmetry, the value of the action scale and the occurrence of a particular record.

# 36U · One drive, one quarter turn and one number

[Previous comparison](reverse.md) · [Proof](echo-proof.md) · [How to measure it](echo-check.md)

Use the same powered device twice. Each time, it doubles one wave component and halves the other. Turn the phase through a quarter cycle between uses. The component that was stretched is now compressed, and the one that was compressed is stretched. The combined action on ordinary wave amplitudes is just the quarter turn.

Now try this with no incoming wave. The detector at the end always stays quiet. Suppose that result is exact. **What can we predict at other angles, or with a different sequence of drives?**

## A peak with no room above it

Use the same calibration and assumptions about displacing and mixing preparations as in [the previous experiment](reverse.md). They imply that the two components of the empty-input response have a bell-shaped distribution. Their fluctuations might still be correlated. Even an exact return leaves room for that.

Nudge the rotation a little to either side. The probability of silence is already one. It has nowhere to go but down. A hidden correlation would give the curve a slope at its peak. One side would have a probability above one. In a worked example the prediction just off center is **100.44% silence**. That rules out the correlation.

![Different models agree at one peak. A correlation that passes there gives impossible nearby probabilities. One rate calibrates the remaining freedom.](echo.png)

## What remains

A single number survives. It acts like the fraction of power seen by the receiver. With a known gain, the chance of silence after **one** drive determines it. The rest of the curve can be predicted without fitting another parameter.

| Effective transmission | Silence after one drive | Two drives with a quarter turn | Two with no rotation |
|---|---:|---:|---:|
| 0, ordinary wave labels | 100% | 100% | 100% |
| Half | 83.86% | 100% | 52.44% |
| Full | 80.00% | 100% | 47.06% |

The same number controls the measured transformation of any available pulse, including irregular ones. Under the assumptions, any two finite sequences of stretches and rotations with the same net action on wave amplitudes give the same final quiet scan. A hidden memory that remembers the sequence could break that prediction.

This gives a simpler way to describe the drive. The [exchanged probe of 36T](reverse.md) selects full transmission if its two normalized rates agree. Just observing an echo cannot select it. At full transmission the drive supplies the [reference needed to infer multimode states](missing.md). At partial transmission it remains to be proved which preparations a more sensitive receiver could see.

The rotation here is a turn in the two components of a wave. It is neither a turn in physical space nor a claim about light choosing a faster route through time. The external drive still supplies energy.

[Prior work and comparison](echo-protocol.md) · [Research index](README.md)

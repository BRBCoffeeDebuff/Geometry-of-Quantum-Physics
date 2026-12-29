# 35H · Predict a fringe without knowing how bright the source is

[Plan and literature](pair-protocol.md) · [Derivation and sharpness](pair-proof.md) · [Data](pair-data.csv)

Send the source through two very weak taps in series. At each tap a detector watches for any light. On every launch record whether the first detector stayed quiet and whether both did. These two fractions can certify a result on a **separate** interference experiment. They can do so even if our estimate of the average brightness is wildly wrong.

The path experiment lets a wave control where a small part of the light goes. One path leaves the light alone. Three others divert one part in 256 with phases a third of a turn apart. Recombine two paths at a time and count “plus” outputs using [six fixed settings](silence.md). Above 75%, no reader of this light can always give either a certain path answer or instructions for perfectly repairing the wave by adjusting its phases. That conclusion applies to this particular form of recovery.

## What an instrument would measure

Randomly interleave calibration and interference runs from a stable source. In calibration each tap takes 0.58536% of the light reaching it. Call the first quiet fraction $q$ and the joint quiet fraction $w$. For the specified optics the true plus probability is at least

$$
 0.5+0.730769\,q-0.517759\,w
$$

up to the displayed rounding. Use [the full coefficients](pair-test.csv) for a test. The second fraction tells us something about fluctuations. Subtracting the square of the first from the second gives the variance of the conditional chance of silence. A source that sends the same photon number every time has zero such variance, though its detectors frequently give different answers.

| Source | First quiet | Both quiet | Linear floor | Actual plus prediction |
|---|---:|---:|---:|---:|
| Exactly 64 | 68.679% | 47.168% | 75.767% | 75.767% |
| Poisson, mean 64 | 68.754% | 47.375% | 75.714% | 75.751% |
| Mix 0 and 128 to match the first reading | 68.679% | 53.905% | 72.278% | 74.665% |
| Equal mix of 0 and 128 | 73.584% | 61.124% | 72.125% | 74.718% |

The [one-tap test](floor.md) needed an independent mean. The third row shows why. The new test catches the difference. The [sharp lower bound](pair-proof.md) improves the line for other inputs. It allows arbitrarily bright pulses, even if they are very rare.

![The green area marks a sufficient condition for exceeding 75%. Two sources with identical first readings are vertically separated. Another set of sources shares both readings at very different brightnesses.](pair.png)

## What can fool the test?

* On 128 photons, effective detection efficiencies of [50.073% and 50.221%](pair-fake.csv) with the same physical taps give **both** nominal 64-photon quiet fractions. The actual path score is only **74.436%**. This is a false inference if those losses are ignored.
* Reverse the three phases in the path experiment. The calibration readings stay fixed and the 64-photon score becomes **68.347%**. The assumed orientation supplies indispensable information.
* The apparent numbers can also change if modes see different rotations or if ignored reports are counted as silence. Keep unready, dark, multiple, delayed and missed responses. Calibrate their contribution or withhold the inference.

For the preselected comparison use **153,118 independent calibration launches**, a total bias bound .001 in the linear score and the [fixed threshold](pair-test.csv) .75383384. Above it reject a predicted score at or below .75 with at most 1% directional error, assuming the device model. The 64-photon example passes with at least 99% probability. Treat both readings on a launch as one observation. Do not search over tap settings or combine this error guarantee with other study designs. A separate, direct path measurement checks the model.

## What became simpler?

Two binary readings replace a measurement of brightness for **one interference bound**. They do not reconstruct the incoming light. We supplied photon statistics, the passive rotation, reference phases and a response law. Standard optics gives the same result. A countable number of photons and a common action per photon are different claims. Can we justify even the counting rule from the way experiments divide light?

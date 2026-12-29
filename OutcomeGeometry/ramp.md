# 35N · Can turning up a wave guarantee one unit?

[Design and sources](ramp-protocol.md) · [Proof and error guarantee](ramp-proof.md) · [Numerical check](ramp-data.csv)

**No, under the same distance and fluctuation limits.** The [preceding result](local.md) explained which detector receives a unit *if* we can supply exactly one. Preparing that one is a separate problem.

Start from silence. Keep a single color and wave shape. Increase the amplitude on one calibrated knob. At each position measure the full distribution of absorbed energy, with the blank launches included. The question is whether the same ruler can govern this family of preparations as well as the division of a fixed pulse.

## Two ways to move

A small turn of the amplitude knob changes the frequency of the different readings. Draw the square root of each probability as a coordinate. These points lie on a sphere. Suppose this drawing cannot move farther than the corresponding wave drawing.

A small delay changes the phase instead. If the [time ruler also limits that change](curvature.md), and the clock measures the energy we actually read, it caps the variance of the readings.

Large fluctuations make it easier for a small change of probabilities to move the average a long way. A steady reading has much less room to do this. When the average reaches the calibrated wave energy, both limits have to be used fully at every intermediate strength. The [old statistical equality behind this](ramp-protocol.md) fixes the form of the changing probabilities.

The result is the ordinary **Poisson law**, even if the instrument was initially allowed to report any nonnegative real energy. With mean one the probabilities are

| Outcome | Probability |
|---|---:|
| Blank | 36.79% |
| Exactly one unit | 36.79% |
| Two or more units | 26.42% |

No setting on this family gives exactly one more often than $1/e$. Making a single-quantum source by another process remains entirely possible.

![The probability of exactly one unit peaks at mean one. The right panel contrasts this with a sure single, a rare bright contamination and a small gain error.](ramp.png)

## Why a good endpoint test can mislead us

A distribution with 1% blanks, about 98.99% singles and about .01% very bright 100-unit pulses has **exactly the same mean and variance** as the mean-one Poisson distribution. It cannot have followed this whole path from silence. The intermediate preparations matter.

Simply attenuating an already prepared single photon also gives a counterexample to an assumption. Its probability of transmission is the squared field transmission. Near full transmission the square-root probability drawing turns faster than the straight amplitude coordinate allows. A physical splitter follows a rotation in a larger space that includes the unused port. There is no contradiction with quantum theory.

## A check that tolerates small energy errors

Multiplying every energy reading by .9999 removes the exact peak at one. So for an observed energy $X$ in candidate units, record $2^{-X}$ as well. A blank scores 1, a single .5, two .25. This score changes smoothly with the reading.

For mean between .9999 and 1 at the unit setting, and both speed and variance assumptions along the path, the [proof](ramp-proof.md) puts the average score between **.60064 and .61246**. A sure single scores .5. A [1,029-launch comparison](ramp-test.csv) separates these two cases with .01 directional risk under the stated .003 bias allowance. Establishing the path and mean calibration requires separate data. No hardware was tested.

## What changed in the explanation?

The calculation works on distributions of actual readings. No complex state was needed in the proof. The price is two limits on the apparatus and an independently chosen energy unit. One common brightness knob determines the total distribution and leaves room for unusual correlations between detectors. [Independent amplitude controls](ramp-proof.md) with the same limits and separate calibrated means remove that freedom. This sharpens the question of how many changes to the input are genuinely needed.

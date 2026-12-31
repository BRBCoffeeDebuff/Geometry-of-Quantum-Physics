# 27G · Can a wheel count the light as it comes in?

[Research record](README.md) · [Prior work and frozen comparison](wheel-protocol.md) · [Proof](wheel-proof.md) · [Detector and checks](wheel-test.md)

Imagine a water wheel with a mark on its rim. Pour in exactly one turn's worth of water. You see the mark pass once. If the wheel starts at a uniformly random angle, the chance it has passed by the time you pour in a third of the water is exactly one third.

That is a simple picture for a single light pulse. Use the **accumulated action** of the wave to advance the wheel. At a fixed carrier frequency, action is proportional to the pulse energy in this model. The wheel gives the expected event probabilities for one unit. It needs a random starting angle and a calibration saying how much action turns it once. Those are still two separate inputs.

**Now pour in two turns.** The marks pass exactly half a pulse apart in accumulated action. In ordinary quantum theory, two photons occupying the same pulse can arrive almost together. Both descriptions give the same average counts in each time window. Their fluctuations are very different.

## The cost of two nearby marks

Suppose the device has some internal store and pays one full unit at each mark. It can have gears, memory, a random seed or advance knowledge of the pulse. Consider two marks after 10% and 20% of a two-unit pulse. Only 0.2 unit comes in between them. To pay out two units, the device must already hold **at least 1.8** just before the first mark. A store that tops out at 1.5 cannot do this.

![The balance for two marks a tenth apart, fraction of quantum records that fit and fraction producing a short measured gap](wheel.png)

The same accounting works for a whole train. Track how much has come in, subtract one at each mark and measure the vertical span of that curve. This is the **least possible capacity** for that record when the initial fill can be chosen with the detector's random seed. The span is a rescaled version of an established statistic for the spread of points around a circle.

| Marks in the same pulse mode | Fraction of perfect quantum records a store of 1.5 could pay for |
|---:|---:|
| 1 | 100% |
| 2 | 50% |
| 3 | 16.67% |
| 4 | 4.69% |
| 8 | 0.015% |

[Exact formula and assumptions](wheel-proof.md) · [Independent checks](wheel-feasibility.csv). This is a restriction on devices that actually pay for their marks from the specified continuous wave and store. An electronic counter issuing a powered signal may work quite differently.

## What the instrument would say

Time-stamp every mark on each source launch. Convert each time to a fraction of the calibrated pulse. Score one if there are exactly two recorded marks and the gap is between 5% and 23% of the pulse in this coordinate. Score zero otherwise, including every missed launch. A short recovery time, independent timing and pulse calibrations and a bound on spurious pairs are needed. The [instrument calculation](wheel-test.md) allows loss, extra marks and a fraction of wrong source preparations.

Out of 10,000 **simulated** launches, the wheel scored once and the quantum example scored 1,940 times. A larger classical store programmed with the correct random thresholds scored 1,957 times. It can reproduce the entire distribution in this single measurement. That control is the reason to be careful about the conclusion.

**What failed?** The one-turn explanation makes an incorrect prediction about the next turn. A calibrated unit of action was built into it. The ordinary quantum calculation only needs one occupied pulse mode, its photon number and a detector response. It also takes the unit as given. No faster route through time is implicated.

**What remains uncertain?** The calculation assumed that the same smooth action profile is physically delivered on every launch. Matching its average is insufficient. The next check lets the shape change arbitrarily and asks whether a bound on the available frequency band is enough.

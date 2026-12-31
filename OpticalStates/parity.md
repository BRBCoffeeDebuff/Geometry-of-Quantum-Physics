# 36K · How to test whether a single map can hold all the comparisons

[Why the map matters](../OutcomeGeometry/gram.md) · [Prior work](parity-protocol.md) · [Proof](parity-proof.md) · [Instrument and data](parity-check.md)

Imagine two laboratories comparing pulses of light. Each has two ways to do it.

* **Keep the pulses separate.** Measure each against a wave reference. Each reading is a point, giving two components of the field per mode. Plot how far apart the two readings fall.
* **Bring the pulses together.** Mix them equally. Count the total marks in the ports where identical waves cancel. Report $+1$ for an even count, including zero, and $-1$ for an odd count.

The second average is a familiar optical way to compare two quantum states. We asked the question backwards. Can a common map of the preparations follow from ordinary experimental probabilities alone?

## A calibration with a geometric consequence

On the first apparatus take half the squared distance between the two readings. Even two blank signals give a spread because the reference measurement is noisy. In one mode the stipulated spread for zero counts is an exponential distribution with mean one. For one count use the sum of two such independent variables. For two counts use three, and so on.

Weight these curves by the count frequencies from the second apparatus. Suppose the resulting histogram agrees with the first for **every** pair. This is a comparison of distributions across experiments. It never assigns a hidden count to either separate reading.

Then the signed averages are dot products of vectors on a single real map. Every direction used by those vectors can be reached by linear combinations and limits of the ordinary wave vectors. A hidden distinction that the waves cannot see cannot affect these averages. Two strong mathematical assumptions in the [optical probability argument](rays.md) now have an operational route, **if** the averages are independently identified with the matched-test probabilities.

## Two ways this can mislead

First, a dot product can be negative. We found legal histograms obeying the calibration with a signed comparison of **minus one thirtieth**. The calibration by itself never establishes that a signed mean is a pass probability.

Second, an exact inference can be desperately hard to make from data. Combine two opposite waves with a plus sign or a minus sign. With equal weight these form the even and odd optical superpositions. At separation parameter 2, no yes/no question about one ordinary wave reading can separate the two probabilities by more than 1.18 percentage points. Interfering with a second, even preparation separates the ideal odd-count rates by **50 percentage points**. At 95% collection the difference is still 22.48 points.

![Separate wave readings lose sensitivity to the relative sign much faster than a joint count comparison at high efficiency](parity.png)

The standard quantum calculation is short. Swapping the two inputs changes the sign of the difference mode, so its parity measures the exchange of the two states. Our converse is useful for seeing exactly which experiments could justify the map. It costs a calibrated count, a continuous wave receiver and a consistency rule for their statistics. It supplies no reason for the action per mark and no new departure from quantum optics.

# 27K · Can a meter make its own steps?

[Research record](README.md) · [Prior work and fixed tests](repeat-protocol.md) · [Proof](repeat-proof.md) · [Detector and controls](repeat-test.md)

[A meter that rounds to the nearest rung](resonance.md) can make a smooth vibration look quantized. Let us give the meter still more freedom. It may use **any rule at all** for turning a vibration into a label. Can we check its consistency without seeing its inner workings?

Imagine describing the oscillator by one arrow, with length for the strength of the vibration and direction for the point in its cycle. A push adds a second arrow. Let the first meter change the oscillator however it likes. Then rotate the surviving arrow by a random angle, add a small random push, and ask a **fresh second meter** for its reading. No message about the first reading goes to that meter.

## How can we check a rule we do not know?

First try the second meter on a quiet reference, pushed by known amounts. Vary the direction. Add some random variation to each push. This gives a curve of the chance that it reports one. The random variation smooths even a jagged response. With two extra checks on the quiet reference we can limit the effect of its own noise, under the [stated reference assumption](repeat-proof.md#two-tests-of-the-reference).

Now ask for two reports of one. We give the oscillator a **larger** random nudge before the second reading. If one classical arrow is all the information passed on, the larger nudge can be represented by a mixture of the earlier calibration experiments. A mixture cannot raise the chance above their maximum. This is the useful idea behind the result.

![The measured calibration curve, joint probabilities and a hidden radius outside the calibration region](repeat.png)

## A concrete example

The calibration allowed a conservative upper limit of 45% for a repeated one when the arrow left by the first meter is within the tested range. Count **all** launches. If 7,330 first readings are one, that limit corresponds to about 3,299 repeats in expectation at those first readings. The ordinary quantum simulation gave **4,559**. That is 22.8% of all 20,000 launches. The [decision rule](repeat-test.md) includes sampling error and calibration allowances.

In quantum mechanics a first nondestructive reading of one puts the oscillator in the first excited state. It can keep that label after a small disturbance more often than a coherent vibration does. The model assumes that state change. We have not explained how it occurs.

## Two ways the comparison can fail

* A second meter that already knows the first answer can repeat it. Giving the instruments separate names is insufficient to establish independence.
* The first meter can kick the oscillator to a much larger amplitude where we have barely tested the second one. A fixed meter can use that large radius to read a stored label. Both broken controls beat the test.

The second failure has a measurable cost if the coordinates mean actual displacement. Under the classical assumptions, explaining the quantum example needs **at least 8.50% of all launches** to have both a first one and a hidden radius above two, at simultaneous 99% confidence. This is a proposed check on the state after the first reading. The simulation gives no experimental upper bound on that radius. It cannot by itself exclude the explanation.

This study trades trusted energy readout for control of the pushes, a model of the reference noise, independent instruments and a bound on large changes. It leaves open whether a richer classical state could explain the measurements. It supplies no action unit and no new prediction beyond quantum theory.

# 30Z · One excitation available, how much retained?

[Research record](README.md) · [Prior work and planned test](unit-protocol.md) · [Proof and checks](unit-proof.md)

Suppose a light pulse is divided equally. One part is sampled early and one later. Turn a reference wave by the same random angle at both screens, allowing for the travel time. Measure how much of each wave points along the reference. Preserve the two readings as a pair, including trials when both seem quiet.

Two familiar operations undo the division. Subtract the readings to recover one component of the signal. Add them to recover a component entering the spare port. Divide both answers by the square root of two to restore the scale. Do this on many fresh pulses. The **shapes** of the two distributions tell us something we could miss by looking only at their widths.

## A result and its price

What if we are unsure how large one step of the oscillator is in these instrument units? Two scores first rule out very small and very large steps. Two more look for the shapes associated with one excitation in the signal and none in the spare. All four can be calculated from the same list of pairs.

In the [simulated example](unit-data.csv), 95% of launches contain one excitation and 5% contain none. The four tests pass. Even allowing for the uncertainty in step size and the specified errors, **over 62.6%** of the joint state must occupy the one-in-signal, zero-in-spare sector, at the stated statistical confidence. Dividing the light passively preserves the total. The actual apparatus would record currents. It would never tell us which of these particular trials contained a unit. Shuffling the second list keeps each separate histogram intact and destroys the result.

![Left, the three lower bounds inferred from the two sets of readings. Right, the same report rate with different amounts going to the detector and to a hidden output.](unit.png)

This calculation assumes quantum oscillators, the probability rule, a common action scale and calibrated projections with continuously randomized matched angles. It allows arbitrary correlations and extra excitations. The [finite angle](grid.md) and [alignment](mismatch.md) checks established earlier cover two different scores. Extending them to this number test is open.

## Three receivers give the same answer

Replace the field readers on separate, randomly selected launches with two lamps. Imagine a little switch at each lamp. When an excitation arrives, the switch records its arrival. The switch can send the energy to a sensitive pad, to a hidden output, or coherently toward both. Count only energy in the pads at a specified time before reset. The switch has two states of equal energy.

| How often the pad captures the excitation | Silent | Early mark | Late mark | Both | Mean retained by pads | Mean hidden |
|---|---:|---:|---:|---:|---:|---:|
| Never | 5% | 47.5% | 47.5% | 0% | 0 | .95 |
| Half the time | 5% | 47.5% | 47.5% | 0% | .475 | .475 |
| Always | 5% | 47.5% | 47.5% | 0% | .95 | 0 |

These are [three possible energy-conserving instruments](unit-receiver.csv) for exactly the same forecast. Units are the excitation energy of the chosen oscillator. The numbers in the last columns are averages. Counting marks, even perfectly, leaves all three possibilities open. A calorimeter measuring the pad itself would tell them apart.

Geometry made the sum and the difference useful. Standard optical theory gives precisely this construction and these probabilities. We still need a reason for the quantum oscillator, the size of its step and the way the lamp retains the energy. The next test should target what can leave the receiver unseen.

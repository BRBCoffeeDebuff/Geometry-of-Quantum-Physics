# 31A · Did the marked pad keep the energy?

[Research record](README.md) · [Prior work and test design](pad-protocol.md) · [Proof and reproducible checks](pad-proof.md)

A flag can light even if all the energy goes elsewhere. Let's put a thermometer on the part of the detector we really care about, the pad. Read it after the pulse and before the apparatus resets.

**First decide where the thermometer ends.** Imagine three sealed boxes. In the first, the thermometer reads the pad. In the second, all the energy goes into a second chamber that the thermometer also senses. In the third, a battery heats the pad, while the pulse goes down a side channel. The flags, their times and both temperature records can agree exactly in all three boxes.

| Box | What the pad keeps | What leaves by another route | What the battery supplies |
|---|---:|---:|---:|
| Pad reads the pulse | .9405 | .0095 | 0 |
| Thermometer includes the second chamber | 0 | .9500 | 0 |
| Battery pays | .9405 | .9500 | .9405 |

[These are constructed averages](pad-impostors.csv), in independently calibrated energy units per launch. All three balance. In real detectors heat can escape too. In a [published comparison of two sensors](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32737#page=4), the authors inferred 83% and 47% energy collection from pulses in two mounting arrangements. Those percentages concern a different instrument and give no guarantee for each launch.

## A test if we can trust the boundary

Switch randomly between the [two-screen field measurement](../Absorption/unit.md) and the two lamps on fresh launches. The first experiment tells us how often one excitation is available. The second asks how often exactly one lamp lights and **its own** thermometer reads at least .95. Include silent trials and double reports in the denominator. Check the thermometer independently. Even with a flag on, a pad holding less than .90 must have at most a 1% chance of passing. The gap between .90 and .95 allows for error.

In a [simulated block](pad-sample.csv) 7,593 of 8,192 launches pass, above the planned cutoff of 7,373. If both tests pass, the preparations match within tolerance and the isolated receiver starts empty, the following two conditions hold together on **over 41.7%** of receiver launches in the model.

* The complete receiver, including every escaping wave, carries the energy of a single excitation.
* Exactly one flag is set and its own pad holds at least .90 reference units.

The amount of one step is still uncertain. It could be as large as 1.25, so the guaranteed share on those launches is at least 72%. Up to .35 reference units could remain elsewhere. The result concerns a probability in the state just before readout. A noisy thermometer cannot identify the particular launches that meet both conditions.

![Left, two levels of assurance for the same instrument test. Right, the three boxes with identical readings.](pad.png)

## Why are there two curves?

With an ordinary noisy energy reading, a false signal and a true signal contribute probabilities. That gives the upper blue guarantee of **49.0%**. A device with a phase reference might instead add wave amplitudes before reporting. A little false response can then reinforce a real one. Drawing the angle between those waves gives the more cautious green guarantee. [The technical argument](pad-proof.md) uses a known geometric uncertainty inequality.

The hardest condition is checking the false response. A hundred weakly detected waves can add up to one perfectly detected combination. Testing each separately would miss the error. A meter known to depend only on pad energy, with a response that increases with energy, makes the calibration much simpler.

**Decision.** The extra measurement can certify substantial retention under explicit assumptions. It still allows a split and does not explain why one quantum exists. A randomly routed classical carrier can reproduce the flag and thermometer statistics. Geometry helps identify the cost of an untrusted phase response. It supplies neither an isolated device nor the quantum laws used to interpret the field.

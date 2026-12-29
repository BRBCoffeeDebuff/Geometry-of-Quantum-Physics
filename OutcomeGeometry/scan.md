# 35D · A practical phase ruler made of two energy readings

[Sources and comparison](scan-protocol.md) · [Derivation and precision](scan-proof.md) · [Why one energy reading fails](span.md)

**Split a wave in half. Delay one half. Reunite the halves.** Measure how much more energy leaves one port than the other. Move the delay from zero to the desired shift, measuring a fresh wave each time. Draw the energy difference against delay. Count area below zero as negative.

For coherent light the signed area, divided by the action unit, gives the phase for comparing the original wave with its translated copy. The units already suggest why this can work. Energy times time is action. Each tone contributes energy times a cosine. Integrating along the delay divides by the angular frequency and gives the signed sine that a distance misses.

The [minimum sheet](../RayGeometry/route.md) gives the size of the overlap. The energy scan gives its direction. Together they predict the interference result without measuring any larger delays. Ordinary Fourier spectroscopy and the conventional coherent-state overlap lead to the same simple calculation.

![Two different energy scans recover the missing phases of the periodic waves. In a second experiment three preparations with identical mean scans give different controlled-delay interference curves.](scan.png)

## Try it on the difficult examples

For [the two clocks](delays.md) with the same six distances, the signed areas are .21651 and zero in action units. The associated plus fractions are 57.38% and 50%. For the [complete interval of matching distances](span.md) even the *total* energies agree. The two energy **curves** differ, yielding phases .24877 and .25305 at the chosen delay.

There are two qualifications. Repeated measurements here use freshly prepared, identical inputs in a calibrated apparatus. Also, a coarse set of delays can be fooled. A fast tone making a whole turn between samples can make every reading a maximum even when the true area is zero. Random delays give an unbiased average. Measurement noise still matters.

## Break the rule on purpose

Set one frequency. Compare three preparations with an average of one excitation each. The **mean** two-port energy difference is the same cosine in every case. For a separate experiment prepare a balanced control qubit. Its second alternative advances the light's phase by a quarter turn. Measure the plus output of the control with a quarter-turn phase reference.

| Preparation | Prediction if the coherent formula is imposed | Actual quantum prediction |
|---|---:|---:|
| Coherent, mean one | 65.48% | 65.48% |
| Exactly one excitation | 65.48% | 100% |
| Half zero, half two | 65.48% | 50% |

A single excitation always makes the same turn. For zero or two the two possible turns are zero and half a cycle, and their contributions cancel. The coherent source mixes many possible numbers in precisely the Poisson proportions. Randomizing its overall phase leaves those proportions and this experiment unchanged.

**The energy scan determines an average wave quantity.** To predict this controlled test we need a reason for the relevant energy statistics. Coherent preparation is one such reason. The stronger claim that the rule follows for any input with the same mean is false.

## A smaller test with a harder instrument

Use an oscillator with a calibrated conditional phase gate, for example a cavity dispersively coupled to a two-level control. A passive wave splitter alone cannot supply this conditional operation on an unknown quantum state. Calibrate the gate phase per excitation, residual vacuum phase, number preparation, oscillator loss, measurement error and control coherence on separate shots. Check the ordinary two-port mean scans with a calibrated empty auxiliary mode. Randomize which state is used. Keep all trials, including preparation and readout failures.

The primary comparison is a definite excitation minus the coherent source. The predicted gap is .34522. With total absolute difference bias at most .01, [175 independent attempts per source](scan-test.csv) suffice for the specified bound. Reject equality if the smallest possible difference exceeds .17261, or the specified gap if the largest falls below it, using the unrounded threshold. Unresolved readings can take either binary value. The directional risk is .01 per law. The other preparations are controls. These are proposed counts, with no collection of laboratory data. The test can reject a universal inference from mean scans. It offers no deviation from ordinary quantum mechanics.

# 32E · Turn the analyzer, keep the meters

[Running record](README.md) · [Earlier results and fixed test](axes-protocol.md) · [Proof and instrument](axes-proof.md)

In [the previous comparison](budget.md) we asked one instrument how much energy arrived, then asked another how much a pad gained. What if the first instrument could also move energy around? Use the **same pair of pads** every time and turn only the optics in front of them.

Take two paths and choose at random which comparison to send to the pads.

1. Measure the paths separately.
2. Add and subtract the two waves.
3. Turn the second wave through a quarter cycle before adding and subtracting.

The choice is made after preparation. For now all the incoming energy stays somewhere in the two pads. It can move from one to the other, even under a rule that sees the whole experiment.

## One wave cannot point in three directions

Describe an ordinary pulse by three numbers. Each is the energy difference between the two outputs, as a fraction of the total, for one of the three settings **before** any redistribution. These numbers form an arrow of length at most one. A wave giving everything to one side in the first setting gives equal amounts to the two sides in both other settings.

To favor one side as much as possible on average, point the arrow along a cube diagonal. Its three coordinates have magnitudes $1/\sqrt3$. In each setting the stronger output receives 78.87% of the energy. If all the energy ends at one pad, the missing **21.13% must move**. No different wave or mixture of waves reduces the average.

![One-sided pulses and the sharp cost for two units](axes.png)

This is the familiar geometry of polarization, applied to two paths. It works with many unresolved modes if the optics treats them all alike. The three directions describe alternative measurements in state space. They do not point along three directions in physical time.

## The cheapest transfer does not choose the winner

There are eight cube diagonals with exactly the same cost. Choose their signs before the setting is announced. Each sign says which pad gets everything in its setting. We can load the signs to make the first pad win half the time, always, or at **any three prescribed rates**. The cost stays exactly the same.

This is a direct failure of one candidate explanation. Minimizing transferred energy tells us the size of a shortfall. It leaves the probabilities of the outcomes undetermined. Even weighting all directions of the analyzer equally would still allow different winning statistics.

## A double arrival tests a shortcut

For two units there can be two in one pad or one in each. In the reference preparation, averaged over the three settings, two thirds of the pairs end up together. A calculation using only mean imbalance demands at least .0893 units of transfer per pair. The complete distribution requires **.1953**. The difference comes from respecting which patterns the wave could supply on the same preparation. The [proof](axes-proof.md) gives a model attaining the larger number.

## What we could measure

A source with 2% empty launches, 97% single photons and 1% pairs feeds an analyzer after 90% transmission. In the quantum prediction the surviving energy is absorbed in the two pads. A continuous wave model matching every output distribution with complete capture needs on average **.18645 reference units per launch** moved between the pads. The value differs from the previous .44137 because we now permit redistribution in every setting and have changed the experiment.

A separate, less demanding analysis keeps energy readings noisy and caps the weight of bright pulses. In 8,192 simulated launches it gives a one-sided 99% lower limit of .1463 units, conditional on the assumed bias and loss limits. The apparatus needs calibrated energy measurements at a defined boundary. A click alone cannot make this test.

A simple failure is to start with more energy than the pads report and throw away the weaker share. Then one pad can have the full recorded amount with no transfer at all. Neither average calibration nor identical meters establishes that the energy stayed inside. Another failure is to tell the source the setting in advance.

Standard quantum mechanics uses the chosen rotation followed by energy measurement. It does not assign all three simultaneous pre-existing energy divisions to the photon. The lower bound is a cost of the specified classical account. No actual hidden transfer has been detected, and the scale of one unit remains supplied.

[Exact laws](axes-data.csv) · [Models](axes-model.csv) · [Independent optimization](axes-lp.csv) · [Simulated readings](axes-trials.csv) · [Controls](axes-test.csv) · [Reproduce](axes.py)

# Does it matter when the waves mix?

[One pulse](../ONE_PULSE.md) · [Why phase matters](why-the-phase-matters.md) · [Calculations and replay](README.md#replay) · [Research plan](../RESEARCH_PLAN.md)

Imagine two circuits on the same bench. Each has two identical devices and a mixer. The mixer sends the sum of its inputs one way and their difference the other way, with the amplitudes scaled to conserve energy.

* In the first circuit, mix two waves and send each output through a device.
* In the other, send each wave through a device, then mix the outputs.
* Compare corresponding outputs of the two circuits. If they are alike, their differences vanish.

Ordinary fixed linear optics gives the same answer either way. For example, adding two arrows and then rotating the sum gives exactly the same arrow as rotating both and adding them. A rotation that depends on the length of each arrow can spoil the agreement.

![Two independent inputs reveal behavior hidden by a blank input. The difference energy also depends on the preparation and the physical model.](changeorder.png)

## How one test can mislead us

Leave one input blank. Suppose the device adds a phase shift that repeats every time the input intensity doubles. The mixer halves the intensity in each output. The phase shift is unchanged. Both circuits agree perfectly for every brightness even though the device can have a strongly nonlinear response.

Now use two independent random pulses, prepared identically for the two circuits. The same hidden phase shift sends about **21% of the energy** to the difference ports in our simulation. [The classical calculation](changeorder.md) goes further. Under its assumptions, if nearly all the energy avoids the difference ports, a single linear transformation describes the device well on average. We never had to guess the shape of its nonlinear interaction.

## Why the source changes the answer

Choose a device in which light can change its own phase. The following are [calculated fractions](changeorder-kerr.csv) at one specified strength. The first two rows use the same random amplitude labels. The third changes the source.

| Preparation and interaction | Mean fraction in the difference ports |
|---|---:|
| Continuous waves with an intensity-dependent phase | 5.25% |
| Coherent pulses in a quantum Kerr medium | 11.63% |
| Just one excitation through the same quantum circuit | 0% |

A Kerr interaction in this comparison acts on pairs of photons. A single excitation never provides a pair. A coherent pulse sometimes does, even when its mean occupation is small. The calibration between an engineering phase shift and a microscopic coupling matters. This table gives no departure from standard quantum theory.

## From one small signal to an entire device

[The quantum argument](unknownunitary.md) assumes identical lossless devices that conserve photon number. Use coherent pulses at half the preceding mean brightness. Monitor every difference port. In a proposed 20,000-launch test, at most six flagged trials would guarantee at least **92.38% fidelity** to some passive optical transformation under the stated statistical and instrument assumptions. This number compares two joint states of the device output and a reference. It includes information about relative phases between different photon numbers. This is a model calculation. The experiment has yet to be run.

There is a catch. A device that reverses the sign only on ten-photon states scores very well because the tested source so rarely occupies those states. A deliberately prepared superposition of vacuum and ten photons can see a complete reversal of its interference. That is why the source weighting must accompany the fidelity number.

## What is still missing from an end-to-end account?

Both descriptions use the same simple idea of comparing two ways to add waves. In the quantum proof we already used the spacing of photon numbers to turn a small difference signal into a guarantee. Using the guarantee to explain the spacing would be circular.

The next useful connection is to [the clock experiment](onefrequency.md), which inferred equal steps and the relative coupling strengths under ideal assumptions. [The independent energy check](onepush.md) shows why that by itself does not fix the energy delivered. A more complete argument would tie the clock, interference and deposited action to the same physical interaction. Neither a shortest travel time nor a representation of the wave by data on a boundary currently does that.

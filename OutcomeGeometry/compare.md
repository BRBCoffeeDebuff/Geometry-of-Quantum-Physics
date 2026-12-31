# 35T · Do the time drawing and the energy steps agree?

[Proof and test](compare-proof.md) · [Data](compare-data.csv) · [Research plan](../RESEARCH_PLAN.md)

Draw a pulse and a delayed copy. Subtract them, halve the result and stretch the [least-slope sheet](../ActionScale/boundary.md) from the running total of that difference. The energy in each color divided by its angular frequency gives that color's contribution to the minimum. Add them to obtain an action.

Now do the subtraction with two balanced optical splitters and a delay. Send a tiny fraction of the difference light to a monitor. Double that fraction. By how much does the probability of receiving any energy increase?

**When the energy steps have a common action, the initial slope equals the sheet minimum divided by that action.** Conversely, with enough independent delays, agreement forces this ratio at every calibrated color under the [measurement assumptions](compare-proof.md). The wave calculation and the energy calibration can be performed independently. This avoids comparing [very high multiples](order.md).

![The geometric minimum matches the initial rise at a weak tap. Larger taps distinguish four sources and a detector can mimic a change of energy step.](compare.png)

## One example, two ways it can mislead

Use angular frequencies one and two, with mean energies one and two in the same laboratory units. At a delay of $\pi/2$, half the first color and all the second reach the difference output. The minimum is $0.5/1+2/2=1.5$. At a reference action of one the positive probability therefore starts rising at 1.5 times the fraction tapped. At a 1% tap it starts near 1.5%.

* Give the second color twice the energy per step while keeping its mean fixed. The slope becomes 1. A detector missing half the second color gives exactly the same curve for coherent light. Independent calibration is crucial.
* Keep the ordinary steps and change the source. A single of each color and a source that sends both pairs together half the time have identical mean spectra. They agree on the whole slope scan. At full strength their positive probabilities are **100% and 50%** at this delay.

[The proposed test](compare-proof.md#preselected-two-color-example) uses 39,240 launches in total with two tap fractions, a separate limit on rare high readings and strict control of detector bias. Only mathematical and simulated results are reported.

This is a use of established optical spectroscopy. The sheet explains the frequency weighting. Ordinary quantum optics calculates the same slope from the mean number of photons. The measurement leaves the relative spectral phases, full distribution of records, and the cause of an individual outcome unresolved.

# 56J · Three readers and ten ways to divide the light

[Proof](threereaders-proof.md) · [Checks](threereaders-check.md) · [Literature and protocol](threereaders-protocol.md)

Can we check the input used in the [bypass experiment](freeclick.md) without using a second known photon to calibrate all the detectors?

Use a trusted optical mixer with one occupied input and three equivalent outputs. Pick a fresh, uniformly random complex direction for the outgoing wave on every launch. The three intensity fractions are then uniform over a triangle. Use identical, independently operating readers. They can have any probability of reporting for any local photon number, including zero. The setting of the mixer must reach them only through the light.

Count the number $C$ of reports. Give a score of zero for one report, one for silence or two, and four for three. **If the average score is 0.003, at least 97% of the input states had exactly one photon in a number measurement.** This is a population statement. A finite experiment needs a confidence allowance.

## Three photons try to pass

For three photons, averaging over the splitter makes the ten ways of assigning them to the three labeled outputs equally likely. Configure each reader to stay quiet unless at least two photons arrive together. Nine allocations make exactly one lamp light. When each gets one photon, every lamp stays dark. The average score is one tenth.

![Ten allocations of three photons. The most successful impostor score is one tenth, and only a single photon can achieve zero.](threereaders.png)

No other wrong photon number or common local response can drive the score lower, even if the readers have a strange response to strong signals. The [proof](threereaders-proof.md) counts pairs of positions in the triangle. The independent finite search confirms the first fourteen cases.

Two arms do not suffice. For every odd input number, a reader that lights on odd numbers makes exactly one lamp light. Three readers can also be fooled if they agree in advance which one will respond to any light. [55A](blindtriple.md) uses a larger bank of readers with a secret choice of sites to protect against that kind of coordination.

We have removed one-photon calibration **for a source test**. We still assume a quantum optical mode with a number distribution. A classical random allocation of independent indivisible objects has the same statistics here. This is evidence about the supplied source under those assumptions, with no explanation of why an elementary unit exists.

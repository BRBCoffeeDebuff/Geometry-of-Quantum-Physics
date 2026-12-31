# 47I · Can a single fringe rule out small groups?

[Plan](../RESEARCH_PLAN.md) · [Screen](thinfringe-protocol.md) · [Proof](thinfringe-proof.md) · [Checks](thinfringe-check.md)

Imagine 64 listening stations. Each receives the same small shift when the source changes paths. We know how noisy each station is before the shift. Now recombine the source paths and look at one dark output.

If no more than eight receivers share entanglement in any group, the contrast cannot exceed **10.77%** under the stated calibration. The [collective design](onenote.md) predicts **13.53%**. Shared random fluctuations are allowed in the bound. This gives a way to test group size without assuming that all the noise together follows a bell curve. One setting requires many repetitions and independent calibration.

![Contrast decay under variance and thermal assumptions, with the right panel using negative log contrast](thinfringe.png)

Why did we need another bound after the [noise test](depth.md)? Rare events. A shared random switch can occasionally choose a state spread so widely that every receiver barely notices the shift. This can keep more contrast than a Gaussian joint model permits.

* With only local noise power known, a separable array can keep contrast of order one divided by the number of receivers.
* If each individual oscillator is exactly thermal, such broad states are much rarer. For the largest separable contrast, **minus its logarithm** grows as the square root of the number of receivers. The green curve on the right constructs an example. The blue curve is a restriction on how much better any example could do.
* Assuming the whole preparation is jointly Gaussian gives a faster decay, with minus log contrast at least proportional to the number of receivers. That extra assumption can change the answer qualitatively.

These statements use known displacements and quantum uncertainty. A single source fringe without a calibrated coupling or a noise limit cannot count entangled receivers.

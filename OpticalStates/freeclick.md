# 56I · Calibrate the counters using just vacuum and one photon

[Proof](freeclick-proof.md) · [Checks](freeclick-check.md) · [Literature and protocol](freeclick-protocol.md)

In the [split-photon test](splitbit.md) we used a formula for how a counter reacts when many photons arrive together. Can we throw it away entirely?

**Yes, for two matched readers with a fixed response to the local photon count.** Each reader is quiet on vacuum and clicks with probability $\eta$ on one photon. It may always click on two photons, never click on three, or follow any other rule at higher numbers. A random exchange of the two physical readers, chosen independently after the signal leaves the device, can enforce equal response in the pooled marginals.

If the dark counter is completely quiet, a channel with zero fidelity to perfect transfer can still get **half** the ideal bright rate. It can never do better. For instance, start with a device that adds three photons, with a phase reversal on one alternative. At the final mixer a certain way of putting just one photon into the dark port cancels. A detector responding only to one photon misses the rest.

![Four total photons can achieve half the ideal bright rate at a silent dark port. Mismatched readers can mimic good transfer on bright pulses.](freeclick.png)

A measured zero always has sampling uncertainty. With at least 80% single-photon efficiency we proved a conservative rule for finite errors. Subtract 256 times the dark rate from the bright rate. Divide by the single-photon efficiency, double and subtract one. The result is a lower bound on the fidelity of the transmitted entangled pair. The large penalty reflects how little we presume about untested occupations.

This is a mathematical guarantee using the ordinary quantum laws for the two paths. It still needs a calibrated one-photon input and a trusted bypass. A counter shared with a hidden controller that knows the path can fake the observation.

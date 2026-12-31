# 64S · Can one time window test joint time and color without reconstructing a detector?

31 December 2026 UTC · [Source a265e798](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a265e798edbcba340b7bd8d5f38ec738541c8138) · [Plan](../RESEARCH_PLAN.md)

## Aim and screen

Drop [64P's full functional identities](fourphases.md) after [64R's stability failure](tinyripple.md). Compare the total number of reports in a dim clock window from two open arms with two **partial** reports at the minus exit after closing the interferometer. Align one color, then the other, to give each partial report a different pure band. Take a lower bound by positivity. Test whether the sharp two-color quantum limit reappears under the further assumption of a sinusoidal clock. Also check if a direct comparison can dispense with sinusoid, efficiency, and calibration of the phase response.

* [Liu et al., Theorem 1 and Eq. (14)](https://arxiv.org/pdf/0712.3653#page=3), [Physical Review A](https://doi.org/10.1103/PhysRevA.79.052108), give compatibility of two imperfect observables in a Mach–Zehnder experiment. [Kiukas et al., Proposition 1](https://arxiv.org/pdf/2011.07239#page=2), [Physical Review A](https://doi.org/10.1103/PhysRevA.105.012205), give the target numerical bound as in [64O](beatlabel-protocol.md). [McNulty et al., Theorem 2](https://arxiv.org/abs/2607.21169), preprint, treat matrix decompositions. [Theorem 3.1 in this three-path comparison](https://arxiv.org/pdf/2605.14395#page=5), [Proceedings A](https://doi.org/10.1098/rspa.2026.0596), concerns three pure detector states and preparation contextuality. Treat these as different assumptions.
* The issue here is a directly readable inequality at three settings under two **local** balance premises. Search included path and phase, asymmetric devices, erasure and later compatibility tests, with accessible texts and partial index coverage. No priority inferred.

## Primary design

Equal initial amplitudes, red and blue with frequency separation one, midpoint phase zero in the open comparison, dark gate $|\theta-\pi|\le \pi/3$ per beat. Relative arm phase $2\arccos(.4)$ between carriers. Randomize any global phase uniformly. Use the two operations of [64O](beatlabel.md) with symmetric 1% color error. Compare genuine joint filtering to separate time and color draws. Simulate 100,000 independent single-excitation launches at each of three settings with seed 64019. Keep every trial, including zero, count ambiguous or missing positive events as zero and include bias in the error budget. Reject the stipulated balances when the two closed partial frequencies summed minus the open frequency exceeds .025, allowing .006 absolute adverse bias. Check exact two-mode probability by complex propagation and midpoint integration to $10^{-8}$. Include timing jitter, finite width and plain color guessing as held-out controls. Keep assumptions for the numerical visibility inference separate from those for the actual rejection test.

## Search log

~~~text
site:arxiv.org minimum dark port probability lower bound distinguishability visibility complementary which path interferometer photon phase measurement energy time gates joint measurability
site:arxiv.org "joint measurement" Liu mach zehnder asymmetric beam splitter which path interference fringe visibility joint POVM exact inequality
site:arxiv.org distinguishability interferometer dark counts phase interval imperfect visibility unambiguous paths erasure lower probability probe complementarity
site:arxiv.org time-resolved single photon frequency detection which color distinguishability visibility two phase filters coherence joint measurements 2026
site:arxiv.org "Hellinger" "joint measurability" Kiukas complementarity visibility diffraction phase resolution noise 2026
site:arxiv.org generalized noncontextuality preparation equivalence lower bound detector probability interference unambiguous discrimination path predictability visibility complementarity operational inequalities
~~~

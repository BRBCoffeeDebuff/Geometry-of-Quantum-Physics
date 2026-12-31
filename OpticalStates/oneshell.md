# Can one brightness reveal the whole state?

[Plan](../RESEARCH_PLAN.md) · [Literature and decisions](oneshell-protocol.md) · [Proof and precision limit](oneshell-proof.md) · [Numerical checks](oneshell-check.md)

Give a laboratory a reference laser of fixed brightness. It can divide that light between paths and turn each phase dial. At each setting the laboratory records just one bit, whether **all** detectors stayed quiet. Can it predict the chance of quiet at every other brightness?

**Yes for exact data, a pure state and at least two paths.** A circle in one complex plane has too little information. A sphere in two complex planes has extra directions along its surface. For a single complex amplitude of the kind recovered in [46E](jointscan.md), the magnitude and phase variations fit together so tightly that these extra directions fix the missing phase up to an irrelevant common constant. The reference must be locked to the preparation. Varying the common reference phase is part of the measurement.

Try a blank and a single excitation in the first path. Send the entire reference down that path at unit squared amplitude. Both sources give the same quiet probability, about 37%, for **every** phase. Move the entire reference to the empty second path. The blank still gives 37%. The single excitation now forbids joint silence. This is the simplest way an extra direction helps.

![Mixtures coincide on one shell and separate on another. The required number of binary trials can grow rapidly even when brightness can be tuned.](oneshell.png)

**Where the idea fails.** On the left two different random mixtures agree at all settings of unit strength. At 1.6 their curves part. On the right two pure states differ by a sign between the blank and a component containing many excitations. Only a very small part of a reference wave overlaps both components. At 32 excitations any sequence of these ideal binary tests needs at least **579,134 launches** for 1% error in each direction, even allowing feedback. A single optimized setting repeated **825,975 times** suffices. With strength stuck at one, the lower bound is about $10^{36}$ launches. A measurement projecting directly onto the two states would distinguish them in one ideal shot. That projection is outside this apparatus.

## What kind of holography is this?

A surrounding set of measurements determines information away from that set. The surface lives in **reference settings**, with $2d-1$ real parameters for $d$ modes. Each setting still needs many launches. No detector measured a spacetime interior here. A minimum for comparing ordinary histories can supply a useful notion of brightness. The rigidity comes from a further fact, the complex amplitude form of the joint probabilities. This analysis separates exact reconstruction from usable information.

All numbers are calculations within ordinary optics. The proof addresses a promised class of preparations. [The next result](dimsphere.md) shows when quantum positivity and normalization let a dim surface distinguish that pure state even from mixtures.

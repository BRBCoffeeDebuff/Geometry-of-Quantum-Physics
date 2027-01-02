# 62T · Can the detector tell us its gap while the line stays connected?

31 December 2026 UTC · [Source 67fe8a46](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/67fe8a4698ddf5521f7291e31dcb363b87c5654f) · [Plan](../RESEARCH_PLAN.md)

## Literature and design

In [62S](offset.md), prepare the ready pulse and apply one local quarter-turn mixing the two bit levels after a delay. Keep the original hopping throughout. Can unperturbed occupations on the two sites beside the link bound the error of the subsequent Ramsey reading? Require a finite inequality and a separate limiting statement. Remove the unbounded line and give a finite reflection control.

* [Coupled spin Ramsey spectroscopy, Fig. 1 and Eqs. 2–6](https://arxiv.org/pdf/1512.05316#page=2) uses a local pulse and free evolution under the coupled Hamiltonian. [62K](marker-protocol.md) discusses timing, storage space and reversal. [62J](release.md) and [62S](offset.md) use vector Duhamel estimates. [Nachtergaele, Sims and Young, Theorem 3.4 and Eqs. 3.68–69](https://arxiv.org/pdf/1810.02428#page=27) bound the effect of changed interactions on local dynamics. The comparison here uses the actual launched state and contact occupations on copies without the rotation. These methods and spectroscopy are prior. Selected open versions only, no claim of priority.

## Predeclared tests

Take the same two gaps 0.25 and 1.25 at step 0.5 in hopping units. Read after a further $\pi$ units with the reference from 62S. Compare time 20 to times through 50, a 12-site reflector, and the larger combined step 1.5 that traps a component. Check the full pulse evolution and unpulsed probabilities independently in two bases, refine the wall and integration, require $10^{-8}$ agreement on final grids. Test whether zero source occupation at just one time suffices.

Plan three binary groups on each gap with 100,000 fresh launches per group. Use the final unpulsed source probability, unpulsed contact probability at a uniform time after 20 within the extra interval, and the pulsed reference probability. Allow 0.001 total systematic probability error and 0.008 sampling tolerance per mean. Propagate errors before deciding whether the two gaps can be separated without interrupting hopping. Contrast with a direct freely precessing bit.

## Search log

~~~text
site:arxiv.org Ramsey spectroscopy residual coupling interaction errors spin qubit local probe decoupling detector scattering departing wave time delay
site:arxiv.org bounds local quantum observable error Duhamel state dependent commutator interaction occupancy Lieb Robinson simulation truncation projector boundary
site:arxiv.org quantum walk spin clock Feynman measurement readout after completion uncomputation local register interaction Ramsey energy
site:arxiv.org asymptotic scattering decoupling departing particle returns energy spectroscopy two level system after emission Ramsey residual coupling spin excitation time delay
site:arxiv.org simulation error quantum dynamics Duhamel state dependent norm local perturbations probability boundary truncation 2026
~~~

# 67W · Can a partial heat record do better than a full run?

31 December 2026 UTC · [Source 42512232](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4251223296d59320ab6afeb6d63fa47aa1bf7dce) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim

Use exactly [67V's two lamps](twolamps.md), eight phases, twelve launches per block, .95 absorption. A full run is rare. Try a score proportional to the amount by which the hotter lamp exceeds a chosen total. Can we upper bound its entire convex payoff for an adaptive wave using an explicit distribution from the regular polygon? Compare costs fairly against the registered full run, reoptimizing its sample size by the same method. Improving the statistical bound without changing what must be measured still counts as an improvement in design.

* [Massri et al., Lemma 2.2, Eqs. (5)–(6)](https://arxiv.org/pdf/2001.08766#page=5), [J. Phys. A](https://doi.org/10.1088/1751-8121/ab8674), describe the least majorizing vector via maximal partial sums and the concave envelope. [Friedland et al.](https://doi.org/10.1103/PhysRevLett.111.230401) apply vector majorization to measurement uncertainty. [Bennet et al., Eqs. (3)–(4)](https://arxiv.org/pdf/1111.0739#page=4), [PRX](https://doi.org/10.1103/PhysRevX.2.031003), optimize a subset of settings in lossy steering. [Uola et al., Proposition 1 and Eq. (15)](https://arxiv.org/pdf/1604.08724#page=7), [PRA](https://doi.org/10.1103/PhysRevA.94.022109), treat planar qubit directions. Give these convex and polygon methods full credit.
* [67U](metered-protocol.md) covers conditional exponential bounds. [67V](twolamps-protocol.md) covers the steering threshold and the different heat interpretation. The narrow target is an explicit comparison distribution valid over successive independent rotations and inputs adapted to earlier settings, and a cost comparison for thresholded **amounts** rather than flags. Searches covered stop-loss comparisons, convex order, polygon projections and steering. No priority claim.

## Design fixed before analysis

Use $n=12$, $K=1$, $A=1.002$ and $h=.998$. Give zero credit on failed audits, including all blocks with irregular occupation in the conservative photon bound. Use probabilities .001, .998 and .001 of 0, 1, 2 and the same absorbed heat model as 67V. For $z=6,6.25,\ldots,10.75$ score $(\max H_i-K-Az)_+/A$ per block. Use a fixed rejection threshold on the mean chosen only from analytical distributions. The full-run comparator uses the same 67V exponential upper probability. For each method minimize sufficient blocks for false risk .001 and miss .05 by the same exponential method. Keep the best analytical choice for each, report all failures and the first tilt or threshold used. No selection from trial simulations. Check a factor of two improvement, otherwise report the ratio. Require success probability contributions from at least one partial run to call it a partial design.

Verify the optical partial sums by enumeration, phase grid refinement and a possibly unattainable maximizing direction. Check the proposed dominating distribution by direct small convolutions and recursive aggregation. Test $m=4,6$ as controls, $m=8$ primary, include a change of phase on the basis of previous results. Deterministic tolerance $10^{-8}$, five standard errors for simulated means, seed 67023. Report the bias, confidence and finite reserve premises retained.

## Search log

~~~text
site:arxiv.org martingale convex ordering stop loss call payoff sum adaptive bounded random variables convex function Hoeffding Bentkus extremal comparison
site:arxiv.org quantum steering probability inequality binomial heat functional low efficiency many copies independent unbiased measurement incompatibility guessing game partial records threshold
site:arxiv.org optimal comparison martingale sums convex order excess loss independent increments increasing convex functions Hoeffding convex concentration Pinelis
site:arxiv.org approximating continuous circle by regular polygon Jensen quadrature convex domination projected distribution cosine Hermite Hadamard disk
site:arxiv.org calorimetric energy single photon shot noise variance martingale model finite storage cumulative interferometer high occupancy click witness
site:arxiv.org convex order distribution of projection uniform random angle polygon approximation trigonometric integration convex functions quadrature bounds
site:arxiv.org universal uncertainty relation majorization least upper bound probability vector partial sum measurements direct sum state independent distributions Lorenz
site:arxiv.org "convex order" "supremum" lattice stop-loss transform martingale laws families mean upper bound
site:arxiv.org projection of regular polygon partial sum largest vertex cosine majorization uncertainty planar steering equatorial qubit optimal loss
site:arxiv.org steering inequalities equally spaced qubit equatorial planar detection efficiency exact bound arbitrary loss steering configurations sum largest dot products geometric
site:arxiv.org loss steering "equatorial" detection efficiency exact planar measurements equally spaced n settings sine bound steering inequality
site:arxiv.org "loss-tolerant" steering "Bennett" optimal cheating strategy deterministic m measurements steering 2012
site:arxiv.org "planar" steering inequality exact bound lossy n angles joint measurability qubits eta cos optimal 2026
site:arxiv.org "Arbitrarily loss-tolerant Einstein-Podolsky-Rosen steering" Bennett
site:arxiv.org "majorization lattice" "supremum" uncertainty vector upper bound concave partial sums least upper
site:arxiv.org "steering" "equatorial" "routed" sin detection probability optimal inequality quantum certification lossy circular measurements
~~~

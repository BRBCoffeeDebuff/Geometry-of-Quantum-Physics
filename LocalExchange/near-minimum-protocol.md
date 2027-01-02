# 61X · How close to the minimum must a receiver be to reveal its payment gap?

31 December 2026 UTC · [Source 9e5d2899](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9e5d28997b219a473842cc49cfaef1ede08f128d) · [Plan](../RESEARCH_PLAN.md)

## Claim and overlap

Keep [61W](two-minima.md), but replace the exact equalities by a known upper bound on integrated crossing angle, a lower acceptance probability on every incident wave, and an upper bound on the range of the conditional mean. Bound the difference between highest and lowest accepted energies. Use the finite angular cost rather than assuming a particular preparation rank. The result must remain informative in at least one regime where [61T](range.md) permits any gap. Test a deliberately incomplete boundary.

* [61U](capacity.md) constrains the maximum conditional weight of extreme directions, and [61V](one-link-protocol.md) records Neretin's theorem. [Albeverio and Motovilov, J. Phys. A 55 (2022), Theorem 3.6, Eq. 3.16](https://arxiv.org/pdf/2111.05677), [DOI](https://doi.org/10.1088/1751-8121/ac6bcf), bound the **maximum** subspace angle. [O'Connor, Guarnieri and Campbell, PRA 103 (2021), Eq. 3](https://arxiv.org/pdf/2011.05232#page=2), [DOI](https://doi.org/10.1103/PhysRevA.103.022210), compare path length to distance in a family of state metrics. The crossing angle sum used here excludes internal controls.
* [Bluhm, Rauber and Wolf, Ann. Henri Poincaré 19 (2018), Theorems 6.1 and 7.1](https://arxiv.org/pdf/1708.04898), [DOI](https://doi.org/10.1007/s00023-018-0660-z), study the dimension needed for exact simulation of observables, with classical storage. Here every dynamical output lying inside a marked sector counts. The result uses ordinary Cauchy–Schwarz, Jensen, principal angles and elementary maximization, treated as prior. Searched stability, projection costs, pairwise angle allocation, compression and quantum measurement with selected citation checks. No priority inference.

## Prospective test

Try two separate estimates. Use the largest possible sum of squared sines at fixed total angle. Check whether this suffices to recover the exact limit in general. Try trace and smallest singular value bounds as a second check. Compare exact-angle and noisy examples with direct optimization over allocation of angles. Verify general admissible contacts for 2, 3 and 4 accepted directions with a range of input and mixed-state ranks. Include low probability and near perfect transfer. Tolerance $10^{-8}$ for identities. Preserve every weak estimate.

Re-use the 16-probe measurement and error design of [61T](range-protocol.md) with fresh launches. Change the nominal input-wide acceptance to $1/8$, the common conditional mean to 2, and the target gap to 2 units. Assume a separate deterministic calibration of total crossing angle at most 1.65, and an upper dimension of two. Keep 0.002 indicator and 0.004 signed score allowances. Reject the combined hypotheses allowing a gap at least two only if the worst-case bound excludes it. Compare feasible angle slack and laboratory cost to direct receipts. Include the fixed-mixture split from 61S and an extra uncounted link or state.

## Search log

~~~text
maximum sum sin squared angles given sum nonnegative angles fixed sin^2 π/2 equal angles extrema proof
site:arxiv.org quantum speed limit maximum transition probability sum squared sine angles total angle unitarily invariant optimal spectrum rank
site:arxiv.org quantum speed limits quantum search optimal subspace angle Grover restart tan x = 2x optimal probability
site:arxiv.org Jensen stability strict convexity trace singular values near optimum matrix Schatten norm Holder trace near equality Cauchy Schwarz
site:arxiv.org principal angles subspace near minimal coupling time quantum speed limits majorization norm near-optimal measurement unsharpness 2026
site:arxiv.org quantum measurement quantitative rigidity dimension spectral gap near contraction auxiliary systems sharpness approximate scalar compression correctable
site:arxiv.org optimal speed transfer angle sum principal subspaces mixed states integrated strength time minimum coupling interaction Hamiltonian subspace 2025 2026
site:arxiv.org von Neumann trace inequality Ky fan singular values finite dimension dual norms matrices 2025
~~~

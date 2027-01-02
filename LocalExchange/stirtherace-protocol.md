# 86W · Can repeated pair mixing explain the original residual shares, and how soon does the minimum rule see them?

2 January 2027 UTC · [Source 5f11ca88](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5f11ca88b27b9e87b658097d1b95f16546a11ba5) · [Plan](../RESEARCH_PLAN.md)

## What is already known

Assume the independently driven fixed-norm pair process in [86V](mixpairs.md). Start at an arbitrary deterministic vector. Test stationarity, weak convergence and a finite-step error bound on the **specified** original minimum decision, uniform over fixed gain vectors independent of the drive. Compare with unrestricted local receivers on the same finite-step law.

* Credit [Kadri §II and supplement S1](https://arxiv.org/abs/2612.10051), preprint, and [Oliynyk Eq. (4.10)](https://arxiv.org/pdf/0908.2836) for the established selection geometry. See the [prior comparison](../RELATED_WORK.md). Do not revalidate the stationary selector. The question is the cost and effect of preparing its ensemble.
* [Itô–Kawada in Theorem 15](https://arxiv.org/pdf/2310.17105#page=4), manuscript, gives classical stationary weak convergence conditions on compact groups. [Borda, Theorem 1](https://arxiv.org/pdf/2004.14089#page=3), manuscript, treats quantitative Wasserstein smoothing on compact groups. [Parzanchevski & Sarnak, Proposition 3.1](https://arxiv.org/pdf/1704.02106#page=10), [Advances in Mathematics](https://doi.org/10.1016/j.aim.2017.06.022), connect covering and averaging. Use standard smoothing and the [86V](mixpairs-protocol.md) gap. The specific missing step is a projective neighborhood estimate for these minimum cells even when some gains approach zero.
* [Stochastic walks on a photonic chip](https://arxiv.org/abs/2112.06549), [PRL](https://doi.org/10.1103/PhysRevLett.128.050503), abstract, report convergence of the **mean** profile. This need not imply the share distribution. Search included published implementations, later walks, discrepancy and cap estimates. Limited text access. No priority claim.

## Predeclared tests

Start from one occupied coordinate, a balanced tie and a generic fixed wave. Use two through four complex components and hold out an asymmetric split with minimum weight .0001. Test after a short sequence, at intermediate lengths and at the predicted sufficient step count for .02 absolute label error. Retain finite ties including the unmixed state. Independent checks by exact word enumeration in the smallest case, direct complex propagation, a permutation-only control and a receiver that recognizes finite support. Use seed 8623, algebra tolerance $10^{-9}$, simultaneous sampling allowance across all checked label frequencies. Compare to a direct categorical draw with the same gains. Include an all-trigger test with stated power for programming the selector. No identification of number of mixing operations with sweep duration or physical detection time.

## Search log

~~~text
site:arxiv.org "spectral gap" compact group isometries discrepancy sets neighborhood Haar measure ball uniform distribution smoothing discrepancy sphere rotations LPS cap
site:arxiv.org "spectral gap" equidistribution compact groups random walk Dirichlet simplex discrepancy piecewise boundaries sphere Markov operator smoothing spectral gap Hecke
site:arxiv.org Haar stationarity random unitary products compact group Haar measure convergence Kawada Ito random walks on homogeneous spaces
site:arxiv.org Riesz boundary discrepancy spectral radius birth random walks approximate Haar distribution cap discrepancy universal quantum gates uniform box
site:arxiv.org Born rule simplex hidden selector threshold minimum Haar rotation thermalization unitary stationary amplitudes Kadri Oliynyk
site:arxiv.org "Born rule" uniform unitary "Dirichlet" distribution mixing simplex surface hidden variable measurement dynamical random walk
site:arxiv.org Haar quantum random walks Kac mixing pure states uniform convergence ideal distributions Born probabilities cap discrepancy
"random walk" "sphere" Haar "discrepancy" spectral gap rotations Lipschitz rate compact group Wasserstein Borda
"Distributing points" "sphere" rotations spectral bound cap discrepancy LPS Sarnak theorem Hecke smoothing
site:arxiv.org "quantum" Haar convergence normalized complex vector pair random mixing optics Borel continuity set stationary walk finite gates
"Generating Haar-uniform Randomness" t-design photonic chip measured moments 2022 single photon interference
"equidistribution" "random walk" spectral gap rotations compact groups Wasserstein spectral norm Borda proof discrepancy theorem
"discrepancy" "compact" spectral gap isometries random walk smoothing balls sets sphere LPS equidistribution
site:arxiv.org "Kawada" "Ito" weak convergence random walk compact subgroup Haar probability ergodic adapted measures
site:arxiv.org Haar distribution "Born" "Oliynyk" selection Kadri hidden variable measurement projective minimum response geometric
site:arxiv.org "unitary" spectral gap discrepancy cap measure projective space quantum gate approximation points spectral norm convolution smoothing theorem
site:arxiv.org approximate quantum designs Haar generating random measurement statistics uniform convergence full support hidden states Born
site:arxiv.org "Dirichlet" ordering pair shares minimum spatial perturbation projective simplex quantum mechanical probabilities Haar uniforms pair gap
~~~

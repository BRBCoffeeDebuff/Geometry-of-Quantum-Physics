# 60M · How many optical settings suffice when there are more than two modes?

31 December 2026 UTC · [Source c24dfda8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c24dfda8f747eec36fcf9a7cbc717185415fd5d3) · [Plan](../RESEARCH_PLAN.md)

## Question

In the thermal product model of [60L](prism.md) keep all passive interferometers on $m\ge2$ modes. Seek the best possible forecast gap for any mixture of them, and for a limited number of choices. Is a union of equally weighted mutually unbiased bases the relevant geometry? Can a low-order calibration suffice for infinitely many occupations? Compare a fixed number of settings, unequal setting probabilities and different physical mode counts.

## What belongs to prior work

- [Roy and Scott, Theorems 2.3 and 3.3](https://arxiv.org/pdf/quant-ph/0703025#page=7), [J. Math. Phys. 48, 072110](https://doi.org/10.1063/1.2748617), give the weighted frame-potential bound and the minimal number of bases for a weighted projective 2-design. At $m+1$ they require equal weights and mutual unbiasedness. [Klappenecker and Rötteler, Theorem 3](https://arxiv.org/pdf/quant-ph/0502031#page=4), ISIT 2005, and their [earlier Theorem 2](https://arxiv.org/pdf/quant-ph/0309120#page=3), Fq7 proceedings, cover complete unbiased sets and the prime-power construction. Credit these results. No assumption that every dimension has a complete set.
- [Banchi, Kolthammer and Kim, Theorem 1](https://arxiv.org/pdf/1806.02436#page=2), [PRL 121, 250402](https://doi.org/10.1103/PhysRevLett.121.250402), treat arbitrary state tomography at fixed photon number. [Grinshtein et al.](https://arxiv.org/abs/2610.12646), preprint, use optical unitary designs and frame potentials. Here the unknowns are local stationary meter laws. The task is a lower bound on forecast loss, not reconstruction of the incident state. Check the implication for the full loss including independent nonlinear local directions and the converse. No priority claim.

## Predeclared comparisons

Two modes as a regression, three and five as primary, seven held out. Compute the matrix loss, tensor frame potential, pointwise basis overlaps and higher-degree modes independently. Check small finite Fock sectors against direct many-boson propagation. Reject on discrepancy exceeding $10^{-8}$ after thermal tail control. Break equality with unequal weights, repeated bases and a misset phase. Separate the number of settings from the number of output channels.

## Search log

~~~text
site:arxiv.org projective 2 design weighted unions orthonormal bases Roy Scott mutually unbiased Welch bound operator space theorem number of bases
site:arxiv.org optical Fock state linear optics designs state two design bases quantum tomography frame potential randomized passive interferometer unitary 2-design photon number
site:arxiv.org bosonic passive linear optics thermal occupation additive correlations operator gap Welch bound frame potentials photon intensity fluctuations unitary design MUB
site:arxiv.org symmetries generalized frame potential Welch bound average purity projective designs bases quantum optical interferometry minimum number measurements tight frames
site:arxiv.org nonlinear photon number observables passive fermion boson Hong Ou Mandel variance covariance maximally mixed frame potential unitary randomness orthonormal bases tomography
site:arxiv.org mutually unbiased bases limited number bases frame potential collision probability Welch bound union bases complex projective designs Roy Scott second moment average IPR
site:arxiv.org quantum optimal measurements weighted family mutually unbiased bases variance calibration Fisher information Roy Scott design conservation energy measurement number
site:arxiv.org complete mutually unbiased bases prime odd quadratic phases Fourier Wootters Fields Gauss sum two-design Klappenecker Rotteler
~~~

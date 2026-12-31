# 51Q · Can a periodic question select a ladder without a periodic Hamiltonian?

30 December 2026 UTC · [Source 1f8ac0a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f8ac0addc55fcfe812732f94364da2d15c34dd8) · [Plan](../RESEARCH_PLAN.md)

## Remove one physical premise

Use a fixed self-adjoint $G\ge0$ in units of the question frequency. Include continuous and mixed spectra. Choose time uniformly over $K$ full periods. Hide the cycle index, expose only the angle modulo $2\pi/m$ after the fixed classical record, and ask which of the $m$ angles was used. All launches count. Ask whether the infinite-window optimum is still [51P](clockarc-proof.md), whether one can simulate the full averaged measurements by a ladder, and whether optimality constrains the real spectrum. Do not assume the clock state returns each period. Compare a single known cycle and a measurement with an extra timestamp.

## Closest literature

* [Hall, Eqs. 15–16](https://arxiv.org/pdf/0803.3721#page=6), [J. Phys. A](https://doi.org/10.1088/1751-8113/41/25/255301), uses almost-periodic expectations for discrete spectra. [Hall, Eq. 71](https://arxiv.org/pdf/2210.14613#page=14), [Entropy](https://doi.org/10.3390/e24111679), maps a periodic quantum system to integer phase orders. Here the **question** has a period. An arbitrary prepared spectrum is allowed.
* [Górecki et al., Eq. 5 and following amplitude construction](https://arxiv.org/pdf/1907.05428#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.124.030501), multiply a measurement amplitude by a finite-bandwidth prior factor in a mean-square problem. [Hall et al.](https://doi.org/10.1088/1367-2630/14/3/033040) give prior-sensitive shift bounds. [Janzing, §6](https://doi.org/10.1063/1.2142839) decomposes covariant channels into energy shifts. Use the established prior trick and ordinary Fourier decomposition into frequency classes modulo one. Check exactly which comparison is obtained for **any** measured record, keeping the mean cost of the extra window. Search limited to accessible papers, no priority conclusion.

## Predeclared checks

Test an integer spectrum, a displaced ladder, a two-line incommensurate spectrum, a narrow detuning near one, and a continuous exponential spectrum. Compare windowed line probabilities with periodized frequencies independently, check normalization and cost including the fractional part. Use a zero-width formal window and premature rounding of the true energy as failure controls. Test $K=1,4,64,1024$ and independent $K=17$. Require agreement at $10^{-8}$ on refined dimensionless reference values. Derive bounds that are uniform in the detector and separate limits for a fixed input from clocks changing with $K$.

## Queries

~~~text
1 quantum clocks almost periodic time observables continuous spectrum modulo time period phase estimation Holevo Hall canonical POVM general Hamiltonian uncertainty periodic time real spectra energy Heisenberg
2 site:arxiv.org periodic time observable continuous energy quantum phase clock period modulo real Hamiltonian commensurate frequencies Holevo covariant optimal phase
3 site:arxiv.org estimation unknown phase quotient periodic parameter group noncompact clock time discrete continuous energies covariant average error invariant mean Holevo minimax
4 site:arxiv.org quantum time modulo measurement period time of arrival energy lattice integer equally spaced spectra signal states phase density extremal estimation
5 site:arxiv.org timing phase energy uncertainty periodic clock time observable mixed spectrum time periodic comb mean absolute energy covariant prior estimation noncompact real line
6 site:arxiv.org prior with finite bandwidth phase estimation sine sinc fourth resource shift Fourier mean energy Heisenberg limit Górecki Demkowicz sine wave prior shift bandwidth phase estimation Bayesian
7 site:arxiv.org Bayesian quantum phase estimation prior square modulus bandlimited effective resources energy auxiliary probe compactly supported bandwidth state prior clock Heisenberg limit
8 site:arxiv.org quantum parameter estimation prior bandwidth shift Heisenberg limit rectangular prior Fourier transform square amplitude ancillary reference quasi continuous spectrum photon number 2026
9 site:arxiv.org modular time observable periodic decomposition energy ladder continuous spectrum quantum clock energy modular variables direct integral discrete lattice unitary shift
~~~

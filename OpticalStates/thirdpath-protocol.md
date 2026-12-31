# 44I · Can one three-way division remove the assumption about the mean?

30 December 2026 UTC · [Source 56cd2d0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/56cd2d0bd6bd3b1d1be69cc1617d19587385df17) · [Plan](../RESEARCH_PLAN.md)

## Starting point and prior work

Keep [44H](sameblank-proof.md) through the first conclusion, without its mean assumption. Test **one** additional splitter with three strictly positive fractions. For fixed total and common increasing response, compare the joint histogram's phase return with the same probability of all action back in one output, for every pair of relative phases. Ask whether the actual amounts must lie on a common lattice and whether separate one-port marginals suffice.

* [Fannjiang, Theorem 1](https://arxiv.org/pdf/1110.5097#page=4), [Inverse Problems](https://doi.org/10.1088/0266-5611/28/7/075008), gives the multidimensional spectral factor ambiguity. The factor choices and unique factorization are prior work. The extra constraints here involve total amount, positivity, occupied extreme levels, and the common measured phase response.
* [The quantum multinomial distribution, p. 3, single populated port](https://arxiv.org/pdf/2602.09894#page=3), 2026 preprint, gives the ordinary forward result including the single-port reduction. Compare [Spagnolo et al., Theorem 2](https://doi.org/10.1103/PhysRevLett.111.130503). Those calculations use photon occupation states. Compare [43T](threearm-proof.md) for a different three-path argument assuming a vector preparation.
* [Wright and Weigert, §3 and Theorem 2](https://arxiv.org/pdf/1905.12751#page=5), [Foundations of Physics](https://doi.org/10.1007/s10701-019-00275-x), discuss Gleason-type arguments via additivity. Single-coordinate mean additivity with a continuum of partitions is familiar. The question is whether one three-path geometry with continuously adjustable phases and no assumed mean rule suffices. Compare [35M](../OutcomeGeometry/local-proof.md) on the limits of separate statistics.
* Searched optical phase reconstruction, generalized coherent states, marginal consistency and recent multiphoton work. Some articles available as extracts or manuscripts. No priority claim. The target is the conditional reverse implication and the premises still needed.

## Checks fixed in advance

1. Use the exact response to independent phase rotations including common rotations. Determine the label support without assuming the labels add. Try a nonlinear assignment, failed injectivity and a joint redistribution with unchanged one-port marginals. Keep binary and three-arm assumptions distinct. Assess whether a larger passive network follows for a single populated input.
2. Independently propagate a finite sector of passive optics. Compare with Fourier coefficients, exact probability polynomials and a deliberately broken joint table. Use a symmetric splitter and hold out 60/30/10 and an unequal four-port case. Check total, positivity, scaling and phase resolution. Target $10^{-8}$ deterministic accuracy on resolved cases.
3. At total three reference units in the equal splitter, perturb the six permutations of $(2,1,0)$ with alternating signs as far as positivity allows. Compare the predicted return at phases $0,2\pi/3,4\pi/3$. Budget .02 absolute probability bias, .01 size and miss for one predeclared test. Other variants exploratory. Treat a mathematical counterexample separately from a physical device.

## Queries

~~~text
1 site:arxiv.org derivation Born rule from three outcomes additivity frame functions Gleason probability dependence on overlap Cauchy Deutsch Wallace
2 site:arxiv.org phase retrieval multivariate polynomial irreducible nonnegative coefficients autocorrelation affine simple support convolution uniqueness trinomial simplex multinomial factors
3 site:arxiv.org bosonic multinomial distribution beam splitter splitting single input tritter three path interferometer Fock states zero probability all photons one port
4 site:arxiv.org reconstruct number distribution single mode three arms phase generating function overlap full return photon counting multinomial characteristic function phase shifts
5 site:arxiv.org interference quantization three arms reciprocity beam splitter return full bunching autocorrelation probabilities derivation number photons from consistency
6 site:arxiv.org characterizing multinomial by merging cells binomial margins three categories Cauchy expectation exchangeability joint distribution identification
7 site:arxiv.org inverse problem degree n veronese sphere coherent states transition overlap modulus fixed SU(3) coherent states multinomial statistics
8 site:arxiv.org positive definite zonal functions projective space Schoenberg characterization transition probability Gleason multinomial 2025 2026
9 site:arxiv.org reconstruction from third order correlations phase retrieval simplex shifts polynomial spectral factor Fourier autocorrelation extreme coefficients
10 site:arxiv.org lossless multiport optical network single populated input multinomial coherent states SU(3) boson interferometer photons three paths all outcomes
11 site:arxiv.org multivariate phase retrieval polynomial irreducible conjugate inverse factorization Hayes Bruck Sodin unique multidimensional Fourier magnitude support
12 site:arxiv.org multinomial states coherent SU(r) multinomial distribution Fu Sasaki binomial probability optics Fock passive splitters
13 site:arxiv.org three outcome interference Born derivation photonic multiport passive splitter reciprocity probability functional equation phase
14 site:arxiv.org 2026 phase retrieval multivariate irreducible polynomial reciprocal ambiguity theorem multidimensional nonnegative signals
~~~

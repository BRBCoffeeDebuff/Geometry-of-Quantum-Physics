# 63S · Can moving one spectral pattern between sources replace a universal sum meter?

31 December 2026 UTC · [Source 5e687a37](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5e687a37dfe8d6b723bb755b0a01791fc2b94ac6) · [Plan](../RESEARCH_PLAN.md)

## Screen

The open cost of [63R](balancebias.md) is a universal instrument law for a single pulse and a pair total. Instead let two independent pulses go to different frequency meters. On the first specify a support-preserving stable response on densities. Leave the second arbitrary with a fixed nonzero response to one reference shape, possibly with missed readings. Compare the complete sums from two procedures that apply a comb of frequency shifts to one source or the other. The initial **power** sum profile agrees by associativity in both procedures. The recorded sum need not agree. Determine whether agreement for every comb and first source already fixes the form of the first response.

* [Sandomirskiy and Tamuz, Theorem 1 and Corollary 1.1](https://arxiv.org/pdf/2307.11372#page=3), [published](https://doi.org/10.1007/s00208-025-03263-x), classify a single convolution homomorphism. Use that theorem and [63R's continuity argument](balancebias.md). [Sandomirskiy et al., Theorem 1, version 4](https://arxiv.org/pdf/2312.04827#page=14), May 2026 preprint version on stochastic choice, study consistency across composite menus under monotonicity, continuity and independence of irrelevant decisions. Different outcomes, axioms and data.
* Allowing unequal maps in a product identity is the familiar Pexider equation strategy. [Reem, Theorem 9.1](https://arxiv.org/pdf/1002.3721#page=14), [Aequationes Mathematicae](https://doi.org/10.1007/s00010-016-0463-6), illustrates it for real functions on semigroups with zero. A continuous pulse spectrum cannot act as the identity. No new claim about the scalar equation, convolution cancellation or Fourier masking. The additional question is whether a single nonideal reference suffices without continuity or support constraints on its response.
* Prior searches in [63R](balancebias-protocol.md) also apply. Indexed results and citation trails are selective. No inference of priority.

## Prospective experiment

Use independent channels. An engineered pulse with spectrum the weighted sum of shifted **powers** is a new preparation, not a classical random choice of shots. Freeze reference density uniform on width $1/16$ starting at frequency 2, and another triangular spectral density of width $1/8$ starting at 1. Put a 70/30 doublet separated by one frequency unit on one or the other. Reference meter acceptance 0.8, plus independent frequency error uniform on $[-1/32,1/32]$. Compare no tilt, common $\log2$ tilt, that tilt in only one meter, frequency-dependent reference loss, and a completely silent reference. Record all missing events. Try a three-peak comb with overlap as a held-out case. Check direct sum-bin accumulation against convolution to $10^{-8}$ with independent mesh refinement.

Two assignments, 20,000 independent pairs per assignment. Score a valid sum below 3.5 and an invalid sum separately. Reject equality if either absolute difference exceeds 0.05 with combined bias at most 0.015 per difference. Check which biases cancel. Use no fitted slope, no sum instrument and no conditioning on success.

## Search log

~~~text
site:arxiv.org Sandomirskiy Tamuz independence Boltzmann theorem product weak independence aggregate probability independent system same energy distribution convolution
site:arxiv.org convolution homomorphisms additive utility independence sums lotteries same distribution factorization equal products Pexider semigroup additive equation
site:arxiv.org direction Pexider functional equation commutative cancellative semigroup restricted domain convolution equality of sums Freiman homomorphism
site:arxiv.org Leaky choice stochastic separability decisions distributional choice logit Boltzmann different agents same outcome sums independence Omer Tamuz
site:arxiv.org "Boltzmann" "Sandomirskiy" "independence" continuity probability distributions aggregate weights coarse graining equal outcomes product quantum 2026
site:arxiv.org Born rule product independent outcomes global unitary within energy shells probability weights entangling energy-preserving unitaries thermal derivation
site:arxiv.org battery translation invariant energy reference superselection probability assignment independence factorization entropy product measure equilibrium
"Boltzmann" "support-preserving" Sandomirskiy same energy distribution two systems "independence" generalization sums convolution homomorphism 2026
"Pexider equation" "semigroup" multiplicative commutative Cauchy homomorphism Thielman Vincze factorization
"Convolution" Pexider "semigroup" homomorphism product map f(xy) = g(x)h(y) measure convolution
site:arxiv.org Sandomirskiy Tamuz "Decomposable Stochastic Choice" additive payoffs composition neutrality calibration separability
site:arxiv.org decomposable stochastic choice Boltzmann approximate independence stability stochastic error products 2026
"Decomposable Stochastic Choice" Sandomirskiy Tamuz DOI published
~~~

# 35R · Divide one output again

29 December 2026 UTC · [Source 8bb7350](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8bb73506c6a2f6f07ad24cdb31e11920ad2dce6e)

[35Q](quiet.md) leaves the division of a pulse undetermined when both outputs receive something. Keep its blank response. Test **one** additional subdivision compared with sending the same fraction directly into a quiet monitor. Does the calibrated response to the incident energy still hold when that energy comes from one side of a previous split? Can we deduce the missing allocation for arbitrary preparations and for finitely many settings?

## Prior result and boundary

* Albeverio, Gottschalk and Wu, [Partly Divisible Probability Distributions, §4.1 Eq. 9 and the paragraph following](https://arxiv.org/pdf/math/0501183#page=8). For an unequal Bernoulli distribution the only positive convolution exponents giving a probability law are integers. Negative binomial coefficients are the obstruction. Treat this as prior mathematics. [Ben Salah and Masmoudi](https://arxiv.org/pdf/0909.4669#page=3) analyze the effect of a gamma component. Preprint versions consulted. [Krühner and Larsson, Theorem 2.3](https://arxiv.org/pdf/1706.07579#page=3), [Electron. J. Probab. 23 (2018)](https://doi.org/10.1214/18-EJP156), find grid restrictions on jumps for compact affine processes. Their process assumptions and our fixed comparison differ.
* [35I](divide-protocol.md) gives the Kallenberg representation and Baslingker–Dan obstruction based on occupied sets from many simultaneous outputs, with no information about the energy of each. [Zambra et al. Eq. 1](https://arxiv.org/pdf/quant-ph/0502060#page=1) and [Phys. Rev. A 74, 063830, Eqs. 1–2](https://doi.org/10.1103/PhysRevA.74.063830) use existing integer statistics for reconstruction. [35Q](quiet-protocol.md) covers optical prior work on a quiet reflected arm.
* Also searched moment tests, Krawtchouk and positivity, discrete recovery and optical click moments, later partial divisibility and splitter work. Several journals accessible only via extracts, abstracts or preprints. No claim of priority for the transform, the moment method or the physical device. Look for a finite certificate with a measured error and characterize which conditional assumptions are needed. Compare physical resource counts.

## Fixed tests

1. One monochromatic preparation, calibrated positive action $a$ and frequency $\omega$. Use energies in units $a\omega$. For total $x$ let the first port of power fraction $p$ receive $Y$ in $[0,x]$. Compare silence of a monitor tapping fraction $1-s$ from that port to a direct tap of fraction $p(1-s)$. Test $\mathbb E[s^Y\mid x]=(1-p+ps)^x$ using 35Q. State where the identity is assumed and where it follows. Separate known totals, a random total observed on the same launch, and equality only after averaging over totals. Check a hidden loss, vacuum, zero coupling, a meter with memory, equal links and the status of phase and energy gains.
2. Try to replace a continuous scan with a finite geometric sequence $s=q^j$. Use positivity on the energy interval and roots at the candidate integer readings. Seek a bound for bounded total and any real output. Include a minimal comparison for the fixed single and a few low totals. Test $x=1,2,3,4$ and fractional $.5,1.5,2.4,3.75$, held out $4.125$, at $p=1/2, .3$ and held-out $.17$, $\ q=1/4$ or stricter if necessary. Compare a direct optical recurrence, the analytic transform, independent positive-measure feasibility on refined grids and a deliberately faulty transfer. Use high precision for cancellations. Require absolute error $10^{-9}$ for analytic comparisons and show deterioration under finite resolution.
3. For a nominal three-unit preparation, balanced split and $s=1/4$ test the ordinary allocation against [35Q's altered allocation](quiet-proof.md) assuming calibrated downstream silence. Report a single-launch score with a midpoint decision, total adverse bias .003 per model, .01 directional risk and a precision requirement if infeasible. Retain all events. Other settings are exploratory. No laboratory data.


## Search ledger

~~~text
n8336  binomial thinning characterisation random variables real valued unbounded Laplace transform (1-p+p exp(-s))^r noninteger binomial partly divisible probability
n8337  generalized binomial distribution powers divisibility Bernoulli Laplace transform integer parameter fractional convolution probability t-dilatability
n8338  beam splitter integer number photons quantization derivation independent beam splitting conditional conservation energies no counts photon number variable efficiency threshold detectors
n8339  binomial thinning semigroup Markov process real parameter binomial decay real state space characterization binomial distribution on integers constant variance quadratic
n8340  quantum optics cascading beam splitters no click deriving photon indivisibility generating function vacuum attenuation identities
n8341  partial divisibility Bernoulli probability measures admissible divisibility set natural numbers binomial probability power Albeverio Gottschalk Wu example
n8342  binomial characteristic function fractional Bernoulli power noninteger raising probability measure divisibility Albeverio Bernoulli distribution
n8343  generating function beam splitter no clicks variable efficiency Bernoulli thinning Zambra reconstruct photon number splitting detectors
n8344  deriving quantization light photon indivisibility beam splitter re-splitting probability conservation intensity attenuation no counts power law
n8345  affine Markov process compact state space binomial finite state death process affine transform Laplace characterization jump size positive
n8346  truncated moment problem fractional binomial distribution Hankel determinants Krawtchouk polynomials noninteger binomial weights positivity falling factorial analytic continuation
n8347  Krawtchouk polynomials orthogonality finite distribution non-integer parameter n norm identity positivity Hankel determinant binomial distributions
n8348  Chebyshev systems moments uniqueness discrete distribution nonnegative polynomials n point 2n samples Laplace transform generalized moment curve
n8349  quantum optics click counting binomial matrix moments nonclassicality on-off detector Hankel matrices multiplexed covariance coherent moments
n8350  "Partly Divisible Probability Distributions" Albeverio Gottschalk Wu publication journal Bernoulli
n8351  "Partly divisible probability distributions" Bernoulli real powers positive Laplace integer citations 2025 divisibility set
n8352  finite moments Hausdorff moment discrete distribution uniquely 2n moments positive polynomial support moment matrix flat extension positive one variable proof polynomial interpolation
~~~

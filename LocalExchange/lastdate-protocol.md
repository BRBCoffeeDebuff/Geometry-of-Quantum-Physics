# 64Z · Do two overlapping date tests force the missing interference?

31 December 2026 UTC · [Source 50a04307](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/50a0430770aeffae8b313957c8d062373f0155ca) · [Plan](../RESEARCH_PLAN.md)

## Smallest target and related work

Use the same receiver with a date guess modulo $n$ and the same phase conversion in [64Y](datepairs.md). Score the two windows $0,\ldots,n-1$ and $1,\ldots,n$ on separately randomized inputs. Does equality, or a near equality, constrain the interference of dates $0,n$ held out from both windows? Look for a dimension-dependent error bound, equality mechanism and counterexamples if the measurement may be switched. Avoid assuming the apparatus itself is unique.

* [Carmeli, Heinosaari and Toigo, Proposition 9](https://arxiv.org/pdf/1111.3509#page=23), [PRA](https://doi.org/10.1103/PhysRevA.85.012109), prove uniqueness for fixed minimally noisy Fourier marginals and a parity condition on informational completeness. [Carmeli, Cassinelli and Toigo, Theorem 2](https://arxiv.org/pdf/1904.09451#page=9), [Foundations of Physics](https://doi.org/10.1007/s10701-019-00274-y), treat extremality of the compatible pair. We have two scalar score sums with a common identification of the endpoint date, no fixed marginal matrices and arbitrary recorded phases.
* [64Y's screen](datepairs-protocol.md) covers single-window tradeoffs. Compare also [McNulty et al., Theorem 2](https://arxiv.org/pdf/2607.21169#page=7), preprint, on decomposition of a coherence matrix, and [Yang and Xie, Theorem 1](https://arxiv.org/pdf/1605.02431#page=4), arXiv version, on finite Toeplitz moment representation. A general Gram completion argument may overlook the shared measurement. Searches included rigidity, cyclic times, optimal decoding, overlapping windows and later citations. Partial coverage, no priority assertion.

## Prospective tests

Choose four consecutive dates in each window, five in all, with flat spectrum on $[1,2]$ and spacing $2\pi$. The phase estimator is $2\cos(\phi+4\theta)$ on the new pair, with the same uniform quadratures and phase rule as in 64Y. Try an optimal receiver extended by a continuous phase or more phase outputs. Check a regular four-output Fourier phase grid and a perturbed device. An apparatus with an extra input announcing which test is used may fake the result. Validate orthogonality and all scores by explicit propagation of the input pairs and a separate matrix method to $10^{-9}$. Include other sizes. Use 100,000 independent launches per each of the four original families and the held-out pair, seed 64026. Test a single inequality linear in the sum of the two score deficits and the held-out contrast loss, in units of the summed deficits. Reject for an excess of .035 given adverse bias at most .005 and calculate the resulting sampling risk.

## Search log

~~~text
site:arxiv.org uniqueness joint measurement mutually unbiased bases finite Fourier conjugate observables Carmeli Heinosaari Toigo rank one boundary extreme even dimension
site:arxiv.org rigidity optimal quantum random access codes self testing mutually unbiased bases 2 d dit robustness extremal measurements
site:arxiv.org state discrimination with postmeasurement information two mutually unbiased bases unique optimal measurement extremal saturation even odd dimension
site:arxiv.org Carmeli extremality joint observables incompatibility boundary two Fourier conjugate bases even dimensions phase space uniqueness 2025 2026
site:arxiv.org approximate uniqueness stability informationally complete covariant phase space measurement joint unbiased bases optimal robust rigidity witness gap
site:arxiv.org "mutually unbiased bases" "postmeasurement information" optimal measurements uniqueness d dit compatible PRL 2025 2026
site:arxiv.org phase time joint measurements unsharp number phase observable joint marginal phase matrix equal off-diagonal kernel Fourier POVM
site:arxiv.org extremal compatibility joint measurement continuous phase discrete number POVM optimal covariant phase margin finite Fourier outcome noisy digits
site:arxiv.org finite time phase phase space optimization mutually unbiased noisy time observable continuous phase discrete eigenstates uniqueness measurement Fourier coefficient
site:arxiv.org phase observable "incompatibility" maximally coherent phase number white noise joint measurability joint phase measurement covariance optimal joint POVM
site:arxiv.org Fourier trigonometric moments Toeplitz positive continuum representing measure multipliers wrapped phase covariance order N Caratheodory density maximum entropy
site:arxiv.org time frequency joint measurement phase calibration clock complementarity joint measurability discrete time optimal energy resolution frequency bins 2026
site:arxiv.org truncated trigonometric moment problem next Fourier coefficient extension disk positive definite Toeplitz Caratheodory Fejer theorem maximum entropy covariance extension Schur
site:arxiv.org Vandermonde decomposition "Toeplitz" positive semidefinite trigonometric moment Yang Xie theorem first N
site:arxiv.org Burg autoregressive positive Toeplitz extension next moment covariance disk reflection coefficients sharp partial autocorrelation matrix circle center radius
site:arxiv.org "incompatibility witnesses" optimal rigidity even dimensions noise pair mutually unbiased bases phase space optimal 2026
site:arxiv.org "clock" time bin overlap successive shifted blocks uncertainty relations discrete time entropic measurement shift recurrence calibration delay complementarity
site:arxiv.org phase delay unwrapping time frequency interferometer saturation duality relation "which way" successive windows path coherence
site:arxiv.org rigidity overlapping mutually unbiased bases Fourier games saturation measurements overlapping coherent states "self-testing" trigonometric polynomial overlap
~~~

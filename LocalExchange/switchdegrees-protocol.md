# 79L · Are the two matched laws unique once their edge powers are known?

1 January 2027 UTC · [Source f9d411e5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f9d411e5c0f42693e1cd9e54e95328ef689bcbfa) · [Plan](../RESEARCH_PLAN.md)

## Question and closest results

In the regular class of [79K](tiltedge.md), one factor in the angular law must cancel all sufficiently high odd-index Jacobi moments and the other all sufficiently high positive even-index ones. Can lower moments change sides? Classify the possible **axial** and threshold laws, disregarding extra variables invisible under azimuthal averaging. Derive a necessary restriction on the measurable mean polarization. Seek a counterexample to uniqueness by exchanging two degrees. The physical densities must be nonnegative after every transform.

* [79J](oneknob.md) uses ordinary beta integration on Jacobi polynomials and [79K](tiltedge-protocol.md) screened the high-degree issue. Cf. the standard fractional integral [DLMF 18.17.9](https://dlmf.nist.gov/18.17.E9), [Gegenbauer equation, Table 18.8.1](https://dlmf.nist.gov/18.8.T1), [normalizations, Table 18.3.1](https://dlmf.nist.gov/18.3.T1), [18.14.4](https://dlmf.nist.gov/18.14.E4) for the endpoint supremum and [18.9.19](https://dlmf.nist.gov/18.9.E19) for differentiation. These identities, beta moments, orthogonal expansions and the integration by parts used below are prior mathematics.
* [Xu, Thm. 2.1](https://arxiv.org/pdf/1701.00787#page=3), preprint version of 3 August 2017, studies positivity of particular integrals of Jacobi polynomials in connection with positive definite functions. Positivity needed here is of **two distributions**, with angular coefficients whose products vanish. The earlier [symmetry and optical model searches](oneknob-protocol.md) cover the qubit comparison.
* Searches covered half-interval expansions, complementary spectra, inverse beta integrals, factorization of measures, finite zero replacements and positivity, including subsequent work. No equivalent classification found in accessible results. Unrelated tiling and additive convolution results are not evidence of originality.

## Registered reasoning and checks

Attempt to invert the beta moments by a single derivative of a positive average. Keep boundary masses and check whether a derivative of a delta mass can occur. Use parity and the Jacobi differential equation on half the interval. Test if finite extra odd moments pair one-to-one with missing even cancellations, and whether each assignment fixes all remaining moments. Evaluate the normalization for physical inputs by substituting the same smooth function into both linear forms. If the resulting class is countable, check whether it is finite or admits accumulating solutions. A one-degree exchange may fail positivity at low order. For adjacent high degrees, try a norm argument using the smoothing on the meter side. Keep signed intermediate expressions separate from the final probability distributions.

Compare the two optical calibrations of 79J, the squared projection law and the measured transfer of 79I. Before testing, scan one odd index and its positive adjacent even neighbors at least through index 21, keep all variants, test an impossible exchange and seek a positive pair. Use rational Bernstein bounds or a rigorous alternative to certify any exhibited physical pair. Compare the changed harmonic coefficients with direct integration and the predicted mean alignment to $10^{-7}$ for a certified example, check at least three unrelated orientations by direct sampling with seed 79012, at least 200,000 draws per tested pair and .006 tolerance, and break one side deliberately. Discretized positivity is not a proof. No fitted parameters.

## Search log

~~~text
site:arxiv.org orthogonal polynomials Jacobi completeness even odd degrees half interval compact support harmonic analysis beta transform signed measures zero subsets
site:arxiv.org Jacobi polynomials support half interval completeness restricted Müntz orthogonal expansion finite omissions Paley Wiener Carlson
site:arxiv.org Sonine integral Jacobi functions transmutation Riemann Liouville inverse distributions angular support fractional integration orthogonality Jacobi
site:arxiv.org Gegenbauer orthogonal polynomials even odd on half interval finite swaps Cauchy matrix scalar products derivative Sturm Liouville eigenvalue
site:arxiv.org convolution factorization positive compact measures on sphere complementary spectra Jacobi functions nonnegative inverse beta kernel partial fraction
"Jacobi polynomials" "disjoint spectra" convolution integral crisscross half intervals Gegenbauer weighted orthogonality Sonine formula
site:arxiv.org symmetric random variables characteristic function beta factorization indecomposability zeros uniform distribution convolution substitution zeros
site:arxiv.org factorization uniform measure convolution tiling entire functions complementary spectra divided zeros finite modification spectral sets
site:arxiv.org spherical caps disjoint coefficient spectra Legendre orthogonal polynomials vanishing moments nonnegative threshold detector qubit rotational hidden variable model
site:dlmf.nist.gov Jacobi polynomials fractional integrals raising parameters 18.17.9 orthogonality symmetry Rodrigues formula
site:arxiv.org Jacobi fractional integrals opposite parity expansion even odd Gegenbauer Sonine kernel beta lifting positive definite functions support transformation
site:arxiv.org Gegenbauer transform Sonine formula Andrews Askey orthogonal polynomials fractional integrals Jacobi parameters Bateman
site:arxiv.org "Gegenbauer" "fractional integrals" positive definite one step recurrence dimensional walks spherical functions
site:arxiv.org disjoint spectra sphere convolution probability measures factorization uniform distribution Paley Wiener Titchmarsh Gegenbauer
site:arxiv.org factorization "uniform distribution" convolution complementary pairs spectral sets probability measures compact interval indecomposable measures tiling
site:arxiv.org finite modification zeros characteristic function preserves positivity positive definite compactly supported measures factorization
site:arxiv.org "Jacobi polynomials" "Gegenbauer" uniform sharp Bernstein inequality interior Szego Haagerup Schlichtkrull bounds
site:dlmf.nist.gov 18.14 Jacobi Gegenbauer upper bounds sharp weighted 18.14.7
site:dlmf.nist.gov Jacobi equation 18.8.1 Gegenbauer orthogonality Sturm Liouville formula
site:arxiv.org polarization response qubit calibration inverse problem spherical harmonic functions Legendre hidden variable analytic qubit variable tilt pure detector angular law uniqueness
~~~

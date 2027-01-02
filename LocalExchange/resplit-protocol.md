# 89K · Can a random split test a common energy scale without ordered energies?

2 January 2027 UTC · [Source d1a55f7a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d1a55f7a116cdb0ea3d3799a9ebfe78309e41a85) · [Plan](../RESEARCH_PLAN.md)

## Question

Two independent uniform frequency choices on equal-width bands, one in each family, are followed by a fresh independent uniform split conditional on the same total. Compare the two sums of **independently measured** energies. For square integrable, possibly unordered responses, does mean squared imbalance control the sum of the mean squared residuals from the best common slope with separate offsets? Seek sharp constants in both directions, for a continuum and for equal finite grids. Make the comparison without fixed price standards for individual frequency shifts. Determine what a finite noisy experiment can constrain.

## Nearest results and scope

* The zero-imbalance equation is the additive Cauchy–Pexider equation. See [Charalambides, opening and Theorem 1.1](https://arxiv.org/pdf/1203.5370#page=1), [Aequationes Math.](https://doi.org/10.1007/s00010-012-0173-7), for the classical context and the different problem on hypersurfaces. [Spohn, proposition](https://arxiv.org/pdf/math-ph/0605069#page=2), [J. Stat. Phys.](https://doi.org/10.1007/s10955-006-9180-1), treats phonon collisions with momentum and dispersion constraints. [89J](twoshifts.md) tests sparse prescribed shifts with order. A free choice of split is a separate assumption about access.
* Closest general tool is [Johnson, Definitions 2.2 and 2.4, Eq. (10), Remark 2.7 and Examples 3.1–3.2](https://arxiv.org/pdf/1905.11913#page=5), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/TIT.2020.2985957). The squared conditional expectation operator for a sum, the Dembo–Kagan–Shepp first nonconstant mode and the need for the next eigenvalue are established. The examples compute Gaussian and gamma cases. Here the second nonconstant mode for a bounded uniform law and the antisymmetric response across families matter.
* The underlying spectra are classical. Compare [Serdyukova, §3.4](https://arxiv.org/pdf/math/0701058#page=15), [Theory Probab. Appl.](https://doi.org/10.1137/S0040585X97984139), citing Anderson and Darling for the normalized bridge, and [NIST DLMF 18.22.9–11](https://dlmf.nist.gov/18.22.E10) on the Hahn difference equation. Check the identification with the actual exchange operator. [Diaconis, Khare and Saloff-Coste, Proposition 1.1](https://arxiv.org/pdf/0808.3852#page=3), [Statist. Sci.](https://doi.org/10.1214/07-STS252), diagonalize a different joint law with uniform marginal. Compare the collision projection method in [Carlen, Carvalho and Loss, Eqs. (2.15–16), Theorem 2.1](https://arxiv.org/pdf/math-ph/0109003#page=13), public manuscript on Kac systems.
* Searches followed maximal correlation, later references to Johnson, earlier bridge and polynomial results, kinetic energy exchange, approximate additivity and inverse problems. Public versions and snippets only, uneven forward citation coverage. Treat all spectral ingredients and the exact affine principle as prior. No priority claim for their combination.

## Design before calculation

Use equal bands and stationary response functions. The conventional one-excitation energy is affine with common slope, as is a classical preparation at common fixed action. Neither predicts a residual. Include every randomly assigned comparison. Track work, unobserved degrees of freedom, missing splits and resetting independently. Do not use a measured energy or a proposed law to select a split. Test at least 3, 5, 17 and 65 grid points, a held-out grid size and independent uniform continuum draws. Build the complete quadratic form from the allowed redistributions independently of any proposed eigenfunctions. Require agreement on all extremal eigenvalues within $10^{-10}$. Compare direct continuum integration at two orders to $10^{-9}$ for smooth low-degree cases and Monte Carlo to five standard errors, refining sample counts separately. Include unequal slopes, equal curved responses, oscillatory responses and the affine null. Break the sampling rule, test a curve invisible at measured grid points and test a meter with and without independent replicate errors. Report a fixed precision budget and rejection rule, separate per-shot balances from mean readings, and preserve failures.

## Search log

~~~text
site:arxiv.org uniform sum conditional expectation uniform random variables maximal correlation eigenvalues Legendre Oliver Johnson Fisher information CLT
site:arxiv.org conditional expectation given sum independent uniform distribution eigenfunctions squared maximal correlation uniform law order statistics Legendre
"maximal correlation" "uniform" sum independent variables eigenvalues 1/6 conditional expectation distribution Johnson Legendre polynomials uniform triangular
site:arxiv.org Kac collision uniform redistribution sum energy finite capacity uniform split spectral gap linearized Boltzmann uniform distribution bounded box particles
site:arxiv.org uniform random collision invariant stability L2 restricted Cauchy Pexider equation variance condition on sum pair uniform
site:arxiv.org L2 stability additive functions linearity testing real interval convolution uniform functions restricted sum Cauchy Pexider variance
site:arxiv.org eigenfunctions Gibbs sampling conditional two uniform discrete sum uniform Hahn polynomials diagonalization Markov chains
site:arxiv.org discrete uniform random variables sum conditional expectation maximal correlation Johnson Fisher information Hahn polynomials
site:arxiv.org Boltzmann collision invariants resonant quartets frequency kinetic equation spectral gap compact interval energy transport affine
site:arxiv.org stability approximate Freiman homomorphism on interval random additive quadruples variance L2 linearity testing
"sum" "uniform distribution" "maximal correlation" Legendre conditional variance triangular law eigenvalue 1/6 first non-linear degree polynomials
site:arxiv.org "restricted maximal correlation" conditional expectation sum eigenvalues linear term Fisher Johnson variance stability)
"Maximal correlation and the rate" uniform distribution second-largest eigenvalue random variable example Legendre sum
"maximal correlation" "sum" "uniform" Johnson Fisher information second eigenvalue 1/6 spectral gap conditional expectation operator cite
site:arxiv.org "Maximal correlation and the rate" Johnson eigenvalue gap uniform random sum probability information
"eigenvalues" "maximal correlation" uniform triangular sum "Legendre" conditional expectation operator sum of two uniforms 1/(n(n+1))
"uniform distribution" independent sums "Pexider" L2 stability affine functional equation approximate conditional variance
site:arxiv.org stability probability additive Pexider approximation affine functions Michael Christ Young uniform Cauchy inverse
site:arxiv.org "spectral gap" "uniform redistribution" KMP bounded capacity kinetic exchange exclusion energy process discrete uniform occupancy
site:arxiv.org uniform redistribution generalized exclusion finite capacity mean field spectral gap additive function collision Laplacian heat bath zero range process
site:arxiv.org "maximal correlation" "Hahn" conditional expectation independent discrete uniform variables order statistics polynomial Legendre
site:arxiv.org "sumset" "conditional expectation" degree maximal correlation discrete uniform sum convolution sharp contraction bounded uniform law
"maximal correlation and the rate of Fisher information convergence" journal Oliver Johnson DOI spectral gap eigenvalues higher
site:arxiv.org Johnson eigenvalues "Dembo" Kagan Shepp 2026 Fisher operator entropy correlated sums maximal correlation gap additive noise
site:arxiv.org uniform distribution maximal correlation eigenvalues spectral gap "sum" data processing variance projection operator 2025 2026
"sum of two uniform" conditional expectation "eigenvalues" Legendre polynomial operator given sum 1/n(n+1) convolution
"Legendre" "Dembo" Johnson conditional expectation spectral gap sum uniform maximal correlation information eigenvalue "uniform distribution"
site:arxiv.org A characterization of affine functions Cauchy-Pexider approximate Michael Christ near-extremizers Young equation measurable affine Jensen
site:arxiv.org spectral gap kinetic exchange capped wealth uniformly distributed energy Boltzmann linearization uniform redistribution reversible energy classes bounded asset
site:arxiv.org Carlen Carvalho Loss Kac conditional expectation energy kinetic spectral gap redistribution pair collision differences orthogonal polynomials
site:arxiv.org energy redistribution model uniform collision conditional expectation spectral gap Hahn KMP capacity bounded structure Legendre polynomials
site:arxiv.org "Anderson-Darling" eigenvalues Legendre shifted logarithmic kernel Green function 1/k(k+1) eigenfunctions
site:arxiv.org discrete Anderson Darling statistic Hahn polynomials "eigenvalues" Legendre finite sample quadratic uniform
"Hahn" "Anderson-Darling" discrete uniform interval eigenvalues test statistic n(n+1) polynomials
site:arxiv.org "conditional expectation" "Anderson-Darling" sum uniform maximal correlation Johnson spectral gap random variable eigenvalues
"Maximal correlation and the rate of Fisher" 2026 2025 "Johnson" "eigenvalue" sum conditional gap entropy power inequality second singular value
site:arxiv.org second eigenvalue "maximal correlation" "Johnson" convolution Fisher information CLT 2025 2026 Fortini
site:arxiv.org "uniform" "sum" conditional expectation operator Legendre convolution uniform distribution singular value decomposition entropy data processing squared
site:arxiv.org "uniform" sum dilation larger spectral gap second maximal correlation strongly log concave entropy stability jump Johnson Poincare CLT
site:arxiv.org collision-invariant stability approximate additive variance quadrupole energy restricted affine Pexider Young almost extremal Michael Christ near
~~~

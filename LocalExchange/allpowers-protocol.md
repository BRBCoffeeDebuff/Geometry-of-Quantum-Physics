# 72L · Can arbitrarily many gain powers make the return contrast large?

1 January 2027 UTC · [Source be4f420c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/be4f420c1ebab5ddcd6e0ef829b42962e8b9b872) · [Plan](../RESEARCH_PLAN.md)

## Target and screen

The 72K binary difference is almost twelve per million. Keep the same meter, lognormal and equal gain densities. Permit any number of normalized gain polynomials on the vacuum. Ask for a uniform upper limit on contrast, and if justified extend it to the completion. Test against finite restrictions and give explicit estimates for the discarded tails. The goals are a bound below 25 per million and a quantitative appraisal of how close the three-input experiment comes. Retain a weaker bound if necessary.

* [Andruchow et al., Thm. 1](https://iam.conicet.gov.ar/wp-content/uploads/sites/222/2025/06/437.pdf#page=1), [LAA](https://doi.org/10.1016/j.laa.2011.08.042), treat quotient norm modulo real diagonals. [Orthogonality to matrix subspaces, Thm. 1](https://arxiv.org/pdf/1705.07288#page=2), [LAA](https://doi.org/10.1016/j.laa.2013.11.040), covers arbitrary matrix subspaces. Use the familiar operator/trace norm duality. The observables invisible to matched intensity differences here are weighted Hankel forms. They need not form an algebra. No novelty claim about that optimization.
* [72K's literature screen](matchedgain-protocol.md) includes the finite Gram problem. [Berg et al., Thm. 1.1](https://arxiv.org/pdf/math/9907110#page=2), arXiv version consulted, tests determinacy via small eigenvalues of **unnormalized** moment matrices. See also [Berg's lognormal example](https://www.london-analysis-seminar.org.uk/Hankel2017/Berg.pdf#page=12) and [72C](largerscale.md). Here normalized monomials have a well-conditioned Toeplitz Gram matrix even though the unnormalized problem is indeterminate.
* [Trefethen and Weideman, SIAM Review, Thm. 5.1](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf#page=16), [DOI](https://doi.org/10.1137/130932132), gives an exponential error estimate for trapezoidal integration on a strip. Use this for the finite part only. Other searches covered nearest structured matrices, operator systems, related approximation work and Hermite bounds. No full forward citation census. The possible contribution here is the evaluation and proof of a ceiling for the specific field test.

## Register the checks

No new physical trial or fitted parameter. Use [72K's](matchedgain.md) amplitudes and fixed measurement, keeping mixed and complex inputs. Compare the explicit lower pair to a degree-independent upper bound. Ordinary independent-fiber response gives zero for every pair. A programmed quantum projection gives the real quadratic form. Vary polynomial, projection and packet cutoffs separately, compare to Gaussian integration and one manual low-degree identity, and include an artificial meter that can distinguish matching inputs or a case where a naive bound fails. Check the finite coefficients against a different integration routine to $10^{-9}$. Retain integration, projection and high-degree uncertainty separately. Use a verifiable positive matrix bound on the finite part and estimate all infinite tails explicitly. Check if the result depends on finite polynomial support. Seed 72012 for any randomized controls only. If simulated frequencies are shown they must use the original rule for the tested pair. The optimization is over true probabilities, with independent calibration as in 72K. It is no multiple-testing license for a scan of data.

## Search log

~~~text
operator norm distance Hankel subspace selfadjoint weighted Hankel operators trace duality Nehari theorem lognormal moment matrix best Hankel approximation spectral norm
best approximation of matrix by Hankel matrix spectral norm linear matrix inequalities structured perturbations trace dual distance numerical analysis
distance observable to subalgebra quotient norm zero indistinguishability functionals operator system quantum states completely positive Hahn Banach interferometry
uniform bound Hermite functions Cramer inequality Hermite normalized Gaussian probabilists Hermite polynomials derivatives Fourier bound
Gram matrix normalized lognormal polynomials frame Riesz basis indeterminate index of determinacy lognormal Hankel eigenvalues lower estimates
lognormal indeterminate moments Chihara Krein space polynomials Fock Toeplitz positive lower bound normalized monomials
quantum channel distinguishability inputs restricted same marginals trace norm states geometry occupation probabilities equality reduced state
Hermitian matrix best distance diagonal algebra minimal hermitian matrices density matrices same diagonal spectral diameter Andruchow theorem
followup minimal Hermitian matrices equal diagonal density approximants 2025 2026 operator norm minimality eigenspaces trace
unbounded degree semidefinite dual sum squares polynomials Gram spectrahedra Hankel functional approximation operator norm positive
analytic certification Gauss Legendre Gaussian quadrature error real bounded analytic horizontal strip Clenshaw Trefethen theorem analytic ellipse
matrix completion minimum operator norm extensions Hermitian quotient Hankel functional norm moment problem
"A characterization of minimal Hermitian matrices" site:arxiv.org Theorem quotient
"distance" subspace Birkhoff James matrix Hermitian Bhatia Grover Singla trace annihilating orthogonality distance A matrix subspace
"best approximation" subspace positive linear functional operator norm residual dual Singer Hermitian 2026
"moment" lognormal normalized monomials Riesz basis Toeplitz theta functions Gram operator Berg weighted Hankel
Riesz sequences operator norms Gramian projection oblique dual basis biorthogonal exact norm frame estimate abstract sampling
exponentially convergent trapezoidal rule real line theorem 5.1 Trefethen Weideman strip integral bound
rigorous interval calculation resolvent residual Gram matrices Neumann series approximate inverse posteriori verified weighted infinite systems
Hankel operators moment dual operator system noncommutative graph distance trace optimization quotient norm preannihilator weighted hankel matrices
~~~

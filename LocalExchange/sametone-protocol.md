# 89O · Can the same tones on both sides fix the energy origin stably?

2 January 2027 UTC · [Source 0305004a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0305004a45a4013d37b5392b916d41e6111376c3) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis and domain

Use the same calibrated family at harmonics $1,\ldots,d$. Allow every ordered pair $i,j>0$ with $i+j\le d$ and use the previously calibrated member at $i+j$ as the reference. Can the mean squared energy-addition error control the mean squared distance from a line **through the origin**, with a constant independent of the number of tones? Look for the sharp large-band constant, including a continuum limit. Count all balanced comparisons with their assigned weights. No observation at zero frequency. Distinguish second moments of measured energies from those of conditional means.

## Prior work and what to test

* [26M §2](../Fields/energy-proof.md) and [Harper, Bustamante and Nazarenko, Theorem 1 and Eq. 2.4](https://arxiv.org/pdf/1212.3156#page=4), [J. Phys. A](https://doi.org/10.1088/1751-8113/46/24/245501), identify exact additive constraints and their null space. [89K](resplit.md) compares two different placements of a sum with both frequencies uniform before the resplit. [89N](joinpair.md) tests two families and an independently specified target. The common family assumption here joins inputs to outputs at the same physical harmonic.
* For restricted additivity compare [Stability of the Cauchy equation on a restricted domain, Corollary 2](https://doi.org/10.5486/PMD.1996.1684), Publ. Math. Debrecen, with pointwise tolerances, and [integer self-testing, Theorem 3.1](https://arxiv.org/pdf/1412.5484#page=3), public manuscript using random splits and probability of an incorrect answer. Neither metric directly bounds an RMS energy discrepancy on a truncated positive interval.
* The collision form is related to finite coagulation and fragmentation. [Cañizo, Theorem 1.1](https://arxiv.org/abs/math-ph/0702090), [J. Stat. Phys.](https://doi.org/10.1007/s10955-007-9373-2), studies relaxation in a discrete system with detailed balance. [Cañizo, Mischler and Mouhot, Lemma 2.2 and Proposition 2.6](https://arxiv.org/pdf/0811.1169#page=11), [SIAM J. Math. Anal.](https://doi.org/10.1137/08074091X), use the linearized Aizenman–Bak inequality on the positive half-line with exponential weights. Compare also [anti-regular interlacing, Theorem 4.1](https://arxiv.org/pdf/1908.03954#page=7), [Linear Algebra Appl.](https://doi.org/10.1016/j.laa.2019.12.005), for threshold graph spectra. Here use uniform pair weights on a finite triangle, retaining the diagonal terms and fitting the slope freely.
* Search covered stability of Cauchy and Pexider equations, testing by random splitting, reaction dynamics, graph spectra, linearized collision operators and references from earlier wave results. Public versions and excerpts only, no priority claim.

## Before the computation

Both a single quantum and a common classical action predict zero addition error at every allowed pair. A constant energy offset appears once in each difference. Compare all pairs with only one repeated increment, with the upper reference independently adjustable, and with isolated failures. First construct the entire addition matrix directly for small sizes. Verify the spectrum by another representation to $10^{-9}$ through at least 65 harmonics including held-out 37, and refine a matrix-free large-band calculation. Check examples at the weakest direction and on smooth polynomial data, examine missed modes, and distinguish the continuum limit from finite sampling. Include a precision estimate and an explicit test conditional on the energy and preparation assumptions.

## Search log

~~~text
site:arxiv.org additive functions stability Cauchy equation interval triangle L2 error additive linear approximation L2 optimal constant Pexider
"Cauchy equation" L2 stability bounded interval triangle squared difference affine best constant additive functions
site:arxiv.org phonon three wave linearized collision operator coagulation fragmentation additivity Poincare spectral gap f(x+y)-f(x)-f(y) bounded interval uniform
site:arxiv.org spectral gap uniform coagulation fragmentation discrete detailed balance linearization f_i+j f_i f_j variance weighted L2 inequality
site:arxiv.org "coagulation-fragmentation" constant kernel uniform detailed balance spectral gap explicit Poincare linearized operator inequality functional equation
site:arxiv.org spectral gap additive Cauchy L2 stability restricted domain sum on interval triangle random testing homomorphism
site:arxiv.org "additive" "triangle" stability function Pexider inverse Cauchy random variable interval linearity testing norms
"stability" additive function "bounded interval" Cauchy restricted domain additive equation triangle sharp Hyers Ulam L2
site:arxiv.org "coagulation" uniform fragmentation constant kernels equilibrium spectral analysis explicit solvable linearization integral operator cut-off
site:arxiv.org sum-frequency interactions Manley Rowe triadic grid stability uniform modes harmonics additive collisions spectral gap
site:arxiv.org weighted Poincare inequality second eigenvalue integral Hankel kernel x+y>1 Sturm Liouville sum threshold graph Laplacian
site:arxiv.org sum graph Laplacian eigenvalues adjacency i+j>=n triangular Hankel degree weighted threshold graph antiregular graph
"Cauchy functional equation" "L2" stability average bounded interval linear approximation measurable
"stability of the Cauchy equation" L^p norm restricted domain interval bounded approximate additive Lp integral
"stability" "Cauchy" "Lp-norm" equation interval function average additive norm triangular simplex
site:arxiv.org "linearity testing" interval reals distribution free approximate linearity real functions addition
site:arxiv.org measurable approximate Cauchy equation bounded interval affine functions near extremizers young Christ stability Lp
site:arxiv.org spectral gap additive balance coagulation fragmentation operator constant rates compact interval reversible spectral gap explicit stationary law finite mass
site:arxiv.org threshold graph generalized eigenvalue diagonal triangular Hankel spectral antiregular weighted min degree
site:arxiv.org degenerate quantum sum frequency coherent phase matching weighted low-dimensional matrix cluster Manley Rowe finite harmonics quadratic invariants
site:arxiv.org "coagulation" "spectral gap" uniform measure bounded interval constant fragmentation kernel detailed balance 2026 reaction network Poincare
site:arxiv.org spectral gap functional inequality fragmentation coagulation entropy dissipation f(x+y) uniform kernel constant rates explicit Poincare estimate
site:arxiv.org "overlapping" "Cauchy" stability testing homomorphism intervals additive semigroup Kac
site:arxiv.org "Cauchy-Pexider" additive equation "almost" Christ Young approximation linear functions restricted
~~~

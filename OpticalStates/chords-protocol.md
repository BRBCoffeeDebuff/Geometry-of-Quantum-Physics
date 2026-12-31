# 42P · Can a boundary field evade the surface selection rule?

29 December 2026 UTC · [Source 158bda0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/158bda0b392ed458d20caa9b8437ac9917a713a0) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42O](raretails-proof.md) explicitly assumes independent local slope noise in the filling. Drop that premise and retain the same boundary covariance, full Möbius invariance, clustering and positive derivative reflection. Ask whether the *stochastic boundary law* must be Gaussian. Distinguish equality of all separated current correlations from equality of all smeared readings and from a local quantum measurement rule.

* [Liouville measure on oriented geodesics, p. 5, displayed integral and cross-ratio identity](https://arxiv.org/pdf/2404.19736#page=5) gives the invariant intensity on pairs of boundary points. The same squared difference kernel gives [33G](../ActionScale/boundary-proof.md). [The AES model, Eq. (24)](https://arxiv.org/pdf/0905.2688#page=4) is a close exact antecedent for the compact phase functional. Subtract a constant and take the long-period limit of its dissipative term. This is a physical tunnel junction action containing a reciprocal-square kernel times one minus a cosine difference. Its role as an effective action for a fluctuating phase differs from a characteristic exponent evaluated on externally chosen tests. Treat the functional itself as known.
* [42M](reflection-protocol.md) gives the earlier search on reflection, Gaussian fields and scale mixtures. [CFT reconstruction, discussion on p. 11](https://arxiv.org/pdf/2104.02090#page=11) distinguishes Euclidean data away from collisions. Check exactly what survives away from partial diagonals. No general Euclidean reconstruction theorem at nonstandard regularity will be presumed.
* For local chiral fields compare [the one-generator Heisenberg example, p. 4](https://arxiv.org/pdf/1201.0161#page=4), the [weight-one commutator on p. 16 in a 2026 preprint](https://arxiv.org/pdf/2609.22780#page=16) and [Theorem 3.12 of the unitary vertex algebra comparison](https://arxiv.org/pdf/2203.10795#page=24). These have stronger hypotheses than symmetry of real stochastic readings.
* Searched indexed texts and related work on random intervals, Poisson geodesics, electron counting and tunnel actions, positive long-range spin kernels, contact terms and current algebras. Indexed access to monographs and subsequent citations incomplete. Make no priority claim for a Poisson realization, a kernel identity or the familiar current algebra.

## Fixed comparison

1. Put Poisson events on pairs of boundary points with invariant intensity and opposite signed contributions at their endpoints. Use unit event size as the primary example. Normalize to the exact minimum covariance. Check existence without an ultraviolet cutoff, symmetry, mixing, bounded reflection positivity on the whole positive-time sigma algebra, all distinct-time moments and the distinction from [42O](raretails.md). Identify which Hilbert space is spanned by the reflected exponentials versus separated insertions. Examine the ordinary local current comparator and zero-size limit.
2. Use a unit triangular gate centered at time two, then change height, center and width. Compare the logarithm of the characteristic function by endpoint quadrature and compact phase energy or direct segment integration. Seek absolute error below $10^{-6}$ at the finest resolution. Include the wrong reflection, the Gaussian control and the held-out nonunit pulse. Check ordinary sampling with seed 4211 if a sampler is available. Keep truncation effects separate.
3. Use a single gate standardized by an independent root mean square. Test the cosine at frequency two with .005 allowance on its mean and one-sided .01 error against the Gaussian. Record which auxiliary statistic could be measured if it were an actual wave, and whether a local field theory really predicts the same outcome. Do not identify an endpoint step with a photon.

## Queries

~~~text
1 site:arxiv.org Poisson geodesic process hyperbolic plane boundary random measure random intervals log correlated stationary conformal fields endpoints differences chord measure Levy Brownian
1 site:arxiv.org scale invariant Poisson covering intervals endpoints 1/(x-y)^2 field conformally invariant hyperbolic Poisson geodesics log correlated boundary stochastic process
2 site:arxiv.org Poisson dipole gas reflection positivity random charges Levy field difference pairs Euclidean logarithmic interaction Schoenberg increments characteristic functional conformal
2 site:arxiv.org reflection positivity stochastic fields dipoles charge pairs Poisson increments distance fractional gradient random distribution
3 site:arxiv.org Levitov Lesovik current fluctuations schottky shot noise poisson unidirectional electron hole pairs tunnel junction zero temperature full counting statistics phase difference action Ambegaokar Eckern Schon sin squared ohmic kernel
3 site:arxiv.org Ambegaokar Eckern Schön phase action Ohmic cosine nonlocal dissipation quantum rotor compact dissipative particle inverse square xy model reflection positivity
4 site:arxiv.org non-Gaussian conformally invariant chiral current n-point bosonic currents dimension 1 Wightman locality vacuum U(1) current uniqueness Gaussian reconstruction
4 site:arxiv.org vertex algebra weight one currents commutator chiral CFT weight one heisenberg current algebra abelian single weight 1 generated subalgebra
5 site:arxiv.org quantum field reconstruction reflection positive stochastic field contact terms same Schwinger functions gaussian except contact terms null fields white noise smearing exponentials Osterwalder Schrader
5 site:arxiv.org generalized fields Schwinger functions contact terms Wightman reconstruction coinciding times Schwinger functional non uniqueness
6 site:arxiv.org one dimensional CFT Möbius invariant fields non Gaussian 1-dimensional generalized free correlation bootstrap crossing local chiral current locality conformal weight one
6 site:arxiv.org current algebra boundary free field Osterwalder Schrader reconstruction Schwinger functional nonlinear contact terms Gaussian stochastic positivity
7 site:arxiv.org AES action single electron transistor dissipative term phase sin squared pi T imaginary time difference cosine bosonic dissipative action tunneling Korshunov instantons phase
8 site:arxiv.org Poisson process geodesics hyperbolic plane invariant measure random endpoints Liouville current conformal invariance random measure angles geodesic currents disk
8 site:arxiv.org Poisson line process hyperbolic plane endpoints invariant density geodesic current absolute value
9 site:arxiv.org Ising inverse square interactions reflection positivity long range spin functions Dyson Frohlich Simon Spencer infrared bounds 1/r2 reflection positive cosine XY nonlinear sigma
9 site:arxiv.org 1D XY model reflection positivity long range kernel power law O(2)
10 site:arxiv.org non gaussian Osterwalder Schrader reconstruction non-unique 'coinciding' Schwinger functions contact terms distributions supported on diagonal time-ordered Wightman OS axioms null contact terms
10 site:arxiv.org Osterwalder Schrader reconstruction vanishing near diagonals distributions equivalence Schwinger functions contact terms quantum white noise
11 site:arxiv.org random balls Poisson field H=0 critical scale log-correlated generalized random fields test functions zero integral fractional Poisson fields Kaj Breton Bierme critical beta=d
11 site:arxiv.org scale invariant random intervals poisson sums log correlated endpoint pairs poisson soup test functions logarithmic stationary
12 site:arxiv.org euclidean reconstruction Schwinger functions partial diagonals test functions vanish at coinciding arguments zeroth order distributions Osterwalder Schrader 1973 equation
12 site:arxiv.org Schwinger functions vanish on the diagonals Osterwalder Schrader axioms coinciding points test function space diagonal
13 site:arxiv.org Poisson pairs current generating functional tunneling charge kernel cosine phase imaginary time correlation exponent electric current current cumulants Levitov electron-hole creation pairs
13 site:arxiv.org random intervals poisson field boundary charge discrete increments infinitely divisible geodesic endpoints Cauchy processes current fluctuations conformal
14 site:arxiv.org chiral vertex operator algebra weight 1 elements lie algebra affine Heisenberg modes commutation [u(m),v(n)] strongly regular vertex operator algebra abelian
15 "Schwinger functions" "coincident" diagonal Osterwalder Schrader contact terms reconstruction supported distribution test functions vanish arguments axioms 1973 theorem
15 site:arxiv.org euclidean correlation functions defined away diagonals coincide points OS Euclidean Wightman reconstruction distribution Schwartz zero diagonal
16 "Poisson" "geodesics" random measure conformal hyperbolic plane process geodesic chords Liouville endpoints poisson lines group invariance
16 site:arxiv.org invariant random point process geodesics hyperbolic plane Poisson line process limit arcs boundary process
~~~

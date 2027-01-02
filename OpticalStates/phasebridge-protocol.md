# 56O · Does knowing the minimum on every joined strip also specify its fluctuations?

31 December 2026 UTC · [Source d46a993](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d46a993ec0c1d8f53c519276f71d4eba8f65b3cc) · [Plan](../RESEARCH_PLAN.md)

## Claim and exclusions

A single pair of sine and cosine coefficients of angular frequency $k>0$ specifies the outer edges of a strip in [33G's auxiliary sheet](../ActionScale/boundary-proof.md). Test the extra premise that the conditional mean at an interior section, given the two endpoint values, equals the minimizer. Require a homogeneous Markov transition along depth, reflection symmetry and stationary initial data. Compare an ordinary Gaussian oscillator with a rotation-invariant phase of fixed modulus and the same two-point covariance. Does the mean rule force a Gaussian or an action unit? Within the circle model ask which transition laws survive one fixed midpoint test on all endpoint pairs. State exactly which assumption rules out frequencies folded back on themselves.

[37S §2](seam-proof.md) already proves that the full Gaussian weight for a quadratic strip composes at every positive action scale. [42M](reflection-proof.md) selects a Gaussian using equal laws at equal cost plus clustering. [42P](chords-proof.md) supplies a non-Gaussian counterexample for other boundary assumptions. Here impose the conditional mean of the minimizing extension; do not assume equality of all the noise laws or an exponential of the action. A join along depth must be distinguished from a physical temporal cut. Restrict any circle claim to the amplitudes actually allowed there.

## Literature screened first

* [Reshetikhin and Vertman, Theorem 1.1](https://doi.org/10.1007/s11005-015-0744-3) and the [37S search](seam-protocol.md) cover determinant gluing. [Berestycki, Powell and Ray, Theorem 1.6](https://arxiv.org/pdf/1802.01195#page=4) ([published](https://doi.org/10.1007/s00440-019-00939-9)) and [Aru and Powell, Theorem 3](https://arxiv.org/pdf/2103.07273#page=2) (arXiv version) characterize fields with stronger domain consistency and independence assumptions. A conditional average on a single Fourier pair need not imply those hypotheses.
* A process with both endpoints predicting its interior linearly is related to a **harness**. [Szabłowski, Theorem 2 and Eq. (4.2)](https://arxiv.org/pdf/1312.4887#page=18) ([published work](https://doi.org/10.1080/07362994.2017.1333006)) is the closest scalar result for regular stationary Markov processes with polynomial regressions. It already relates adjacent relaxation rates through the two-sided mean. See also [the q-process, Remark 12](https://arxiv.org/pdf/math/0507303#page=14) ([published](https://doi.org/10.1137/S0040585X97985674)). Do not claim a new way of recognizing Gaussian noise from two-sided means. In the circle calculation keep both signs of a rate difference until justified and use only one spacing if possible. A cosine projection loses the orientation of the endpoints.
* [Frank and Ivanisvili §1.1](https://arxiv.org/pdf/2101.06209) and [Orsingher and Toaldo, pp. 5–6](https://arxiv.org/pdf/1212.5786#page=6) (arXiv versions) give familiar Poisson semigroups and circular kernels. Searches also covered cyclic spectra, conditional negative definiteness, OU bridges, and subsequent references to polynomial processes. Selective public access, no priority claim.

## Checks and comparison

For the ordinary Euclidean oscillator with action scale $a$ the strip mean is harmonic, the noise Gaussian and its variance proportional to $a$. A stationary classical Gaussian Markov process has the same auxiliary data. Compare the fixed-radius alternative, ordinary angular Brownian motion, a nonmixing subgroup and the zero-frequency limit. Try to match both the covariance and mean, then look for a bounded higher-order diagnostic. Verify with Fourier coefficients, numerical integration of the unconditioned kernels, independent samples and a held-out asymmetric join. Use $10^{-8}$ deterministic tolerance after refinement. State what a programmable emulator could falsify at finite precision. Neither an emulator nor a formal Wick rotation is a vacuum experiment.

## Queries

~~~text
1 characterization stationary reversible Markov harness linear conditional expectations Gaussian Ornstein Uhlenbeck q OU process bridges quadratic regressions Bryc conditional mean neighboring points
2 site:arxiv.org harness stationary Gaussian Markov Ornstein Uhlenbeck characterization conditional expectation interpolation Markov processes linear regression two sided conditional correlations-only counterexample q Gaussian
3 site:arxiv.org Gaussian free field characterization domain Markov property harmonic conditional expectation Gaussian only domain Markov orthogonality characterization 2026
4 site:arxiv.org harness condition Gaussian Markov bridge linear regression q-Ornstein-Uhlenbeck processes bridges non gaussian conditional expectation matrix oscillator path integral
5 site:arxiv.org stationary Markov processes harmonic oscillator bridge leave one out linear interpolation conditional independence Gaussian GFF harmonic crystals no conformal invariance
6 site:arxiv.org probability path integral quantum harmonic oscillator transition amplitudes semigroup gluing uniquely determines Planck constant OU diffusion normalization covariance field
7 site:arxiv.org stationary harness Markov process unit sphere Poisson kernel spherical harmonics conditional expectation regression Jacobi Chebyshev Fourier Poisson circle processes harnesses
8 Markov bridge 'Poisson kernel' circle sphere conditional expectation conditional means linear harness sphere harmonic measure process spherical Cauchy reversible Ornstein Uhlenbeck
9 site:arxiv.org harnesses Jacobi polynomials Chebyshev Markov processes conditional expectation linear regression Poisson Mehler Bryc q-OU harness Szablowski
10 site:arxiv.org characterisation harnesses continuous paths Hammersley Gaussian process conditional linear Brownian motion Ornstein Uhlenbeck harness path continuity theorem Williams
11 site:arxiv.org Gaussian harnesses one dimensional harness Brownian motion quadratic variation continuous bridges linear regression conditional expectations characterization Lévy process Jamison
12 site:arxiv.org 2025 2026 characterization of Gaussian free field harmonic averages scaling domain markov property deterministic conditional means gaussian free field Markov Wang
13 site:arxiv.org harmonic analysis integer valued conditionally negative definite functions circle successive difference plus minus one Fourier Stieltjes Cohen idempotent theorem periodic geodesic cyclic group
14 site:arxiv.org 'harness' process circle harmonic kernel Poisson semigroup Cauchy process bridges spherical Markov harness conditional regressions adjacent eigenvalues Szablowski
15 site:arxiv.org stationary processes linear regressions past and future conditional means characterization Meixner Markov q-Ornstein Uhlenbeck Williams harness 2025 2026
16 site:arxiv.org wrapped Cauchy circular Markov process conditional expectation interpolating von Mises distribution samuel spherical Brownian Poisson circle Lévy semigroup
17 site:arxiv.org shift invariant conditionally negative definite on integers discrete groups distance cyclic group negative type isometric embeddings periodic recurrence increments spectral gap floor
18 site:arxiv.org Brownian motion continuous harness finite variance Gaussian harness characterization theorem J Williams continuous trajectories Markov processes conditional linear expectation
19 On stationary markov processes with polynomial conditional moments Szablowski journal 1312.4887 harness theorem erratum counterexamples harness regression only
20 'On stationary Markov processes with polynomial conditional moments' harness counterexamples hypergroup Jacobi polynomials Lancaster eigenvalues q-Gaussian Szabłowski harness characterization Chebyshev circle
21 'harmonic' 'bridge' 'wrapped Cauchy' conditional expectation circular Lévy Cauchy interpolation harmonic process cosine harness
22 site:arxiv.org representing Markovian semigroups Ornstein Uhlenbeck Gauss Markov transition kernel conditional expectation OU bridge sinh hyperbolic Mehler process
23 site:arxiv.org Euclidean path integral gluing Gaussian free field harmonic action quantum field theory Dirichlet to Neumann gluing Segal composition theorem Gaussian 2026
24 site:arxiv.org stationary Markov process symmetric Sturm Liouville linear bridge harness Jacobi process Markov spectral eigenvalue condition Szablowski Chebyshev Arcsine 2026
25 site:arxiv.org 'Poisson kernel' circle 'Markov' wrapped Cauchy processes harmonic measure on the circle Poisson semigroup generator 1-stable Trigonometric eigenvalues wrapped
26 site:arxiv.org 'Cauchy semigroup' circle harmonic functions Poisson kernels wrapped Brownian motion circle Fourier coefficients process stochastic higher order equations
27 Poisson semigroup unit circle Cauchy process harmonic measure T Fourier multiplier e^{-|n|t} Markov semigroup Cauchy rotation arxiv wrapped Poisson kernel Orsingher
28 'wrapped Cauchy' 'Poisson kernel' stochastic processes harmonic circle hitting time Orsingher circular telegraph Cauchy density Fourier
29 site:arxiv.org 'Poisson semigroup' circle Fourier basis Lp multipliers exp -t|n| circle group hypercontractivity
~~~

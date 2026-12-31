# 56P · How much of the average surface selects Gaussian noise on several modes?

31 December 2026 UTC · [Source d587b89](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d587b8940c7a9913671ca51678718e821b4287d4) · [Plan](../RESEARCH_PLAN.md)

## Fixed question

Place a finite set of real wave coefficients on the auxiliary depth line. Each has a specified nonzero frequency, allowing repetitions. Suppose a stationary ergodic process has continuous paths and finite second moments. Do the harmonic conditional means of [56O](phasebridge-proof.md) force independent Gaussian oscillator processes across distinct frequencies? Start with the conditional midpoint given the full exterior, then try only testing its residual against past data and against past data times a single coordinate at the right endpoint. Ask if a sequence of vanishing spacings suffices. Do not assume Markov dynamics, a prescribed variance, reversibility or an independent noise law unless required. Identify which relative and absolute noise scales remain.

## Literature

* [Berestycki, Powell and Ray, p. 6 after Theorem 1.9](https://arxiv.org/pdf/1802.01195#page=6) ([published](https://doi.org/10.1007/s00440-019-00939-9)) credit Williams with the characterization of a continuous scalar harness on a half-line as Brownian motion up to scale and drift. [Mansuy and Yor, p. 673](https://ems.press/content/serial-article-files/40862#page=5) mention that unpublished manuscript. See [Burdzy and Pal, Eq. (5.1) and Lemma 5.2](https://arxiv.org/pdf/0912.0328#page=23) ([published](https://doi.org/10.1214/10-AOP583)). A scalar harmonic regression at rate $k$ becomes ordinary interpolation after $Y(u)=\sqrt u\,X(\log(u)/(2k))$. [Szabłowski, Eq. (2.14)](https://arxiv.org/pdf/1312.4887#page=10) already uses this change. Count scalar Gaussian selection by continuous full harnesses as prior. A single change does not flatten several unequal frequencies.
* [Bryc and Wesołowski, §1, Eq. (1.10)](https://arxiv.org/pdf/1411.6268#page=5) ([published](https://doi.org/10.4064/sm8330-12-2015)) and [later extensions](https://arxiv.org/abs/2305.00198) use polynomial processes and algebraic identities. [Conforti and von Renesse §1.5](https://arxiv.org/pdf/1612.08546#page=7) (arXiv version) study reciprocal classes of Langevin diffusions. Martingale characterization by deterministic quadratic covariation is standard. Seek a direct argument that obtains that covariation from weaker midpoint tests without prescribing a diffusion. Searches covered subsequent citations, the Gaussian free field, reciprocal processes and generators. The unpublished proof and a complete citation index were unavailable. No priority inference.

## Held-out checks and controls

Use ordinary independent Euclidean oscillators and a classical process with the same covariance as comparators. Compare different stationary powers at two unequal frequencies and correlated coordinates at a common frequency. Try correlated driving across unequal frequencies, an unknown common random scale, discontinuous paths and a fixed-spacing alias. Test conditional identities by covariance algebra and direct stochastic evolution. Keep one asymmetric or noncommensurate case, inspect short spacings, and separate errors in the population equations from independent sample uncertainties. Deterministic tolerance $10^{-8}$. Give one bounded diagnostic and a prospective decision. Distinguish a failure of the sheet model from a claim about real optical time.

## Queries

~~~text
1 continuous time Markov processes with harness property continuous paths characterization Brownian motion martingale Hammersley Williams harnesses Brownian bridge uniqueness
2 site:arxiv.org continuous path harnesses Brownian motion characterized by two-sided regression Hammersley Williams Mansuy Yor continuous harness Lévy process bridge finite quadratic variation
3 site:arxiv.org Markov linear conditional expectation given past future Brownian bridge Ornstein Uhlenbeck diffusion conditional expectation affine reciprocal process quadratic mean acceleration harmonic reciprocal characteristics OU
4 site:arxiv.org reciprocal characteristics diffusion bridge expected path acceleration stochastic Newton equation harmonic oscillator Ornstein Uhlenbeck bridge characterization drift Langevin gradient reciprocal class
5 site:arxiv.org Markov semigroup linear regression both past future commutator [L,[L,X]] harmonic oscillator ladder operators continuous diffusion affine bridges polynomial process harness
6 site:arxiv.org characterization of diffusion from mean bridges diffusion matrix conditional mean bridge second derivative reciprocal invariant Conforti integration by parts harmonic potentials vector Brownian
7 'continuous harness' Brownian motion Williams Hammersley bounded intervals theorem harnesses characterize harness semimartingale BBC Bryc
8 Brownian motion 'harness' trajectories continuous Hammersley theorem Gaussian harness conditional mean David Williams one dimensional process
9 site:arxiv.org 'continuous harnesses' Brownian motion Williams stochastic continuous harnesses Brownian motion 2026 regression characterization process continuous trajectories
10 site:arxiv.org Bryc Wesołowski generator commutation relation quadratic harnesses infinitesimal generator algebras martingale harness commutator identity generator q-Meixner
11 site:arxiv.org repeated commutator coordinate multiplication generator Markov harness bridge conditional mean operator double commutator oscillator quantum ladder spectrum characterization harmonic potential
12 site:arxiv.org diffusion bridges Ornstein Uhlenbeck process conditional linear regression Williams continuous harness characterization Gaussian field 2026 per coordinate dimension reciprocal processes
13 David Williams 1973 Hammersley's harnesses conditional linear expectation Brownian motion harness theorem 2 time reverse pdf harness a characterization mixing scale
14 site:arxiv.org Williams Brownian motion harness continuous 'harnesses' condition regularity tail past future continuity Williams 1973 reversed filtration standard Brownian
15 site:arxiv.org linear bridge Gaussian harness stationarity continuum stochastic process reciprocal class Gaussian Markov semigroup linear interpolation matrix harmonic oscillator characterization operators
16 site:arxiv.org projection continuous harnesses Williams theorem 1.1 'random multiple' continuous harness Brownian motion continuous martingale Markov straight line 2026
17 stationary reversible Markov Ornstein Uhlenbeck characterization harmonic oscillator linear bridge conditional mean one time kernel regression double commutator harness continuous paths
18 'harnesses' 'Williams' Kingman continuous paths theorem conditional mean characterization random drift Brownian Hammersley renewal pdf
19 site:arxiv.org 'harnesses' 'continuous trajectories' theorem Williams Wesolowski Markov Gaussian conditional variance martingale two sided linear regressions Gaussian process
20 site:arxiv.org multivariate conditional expectations linear regressions covariance process stationary Gaussian stochastic process past future harness Williams Hammersley spatial Fourier OU eigenvalues Gaussian ergodicity
21 'continuous' 'harnesses' characterization multivariate harnesses vector Brownian motion Hammersley second moments continuous processes bridge gaussian regression Wesołowski Kingman theorem
22 site:arxiv.org 'harness' 'midpoint' dyadic process Brownian bridge linear regression Gaussian characterization continuous fields conditional averages harmonic
23 site:arxiv.org conditional expectation 'harness' regression linear test conditional covariances one sided martingale stationary conditional mean past times future products covariance coefficient Williams Brownian process characterization martingale
24 site:arxiv.org continuous martingales characterization Brownian motion conditional variance deterministic increments normal processes multiple stochastic integration stationary observable generator covariance multiplication conditional polynomials
25 site:arxiv.org Gaussian characterization first two conditional moments continuous time diffusion conditional heteroscedastic martingale deterministic bracket Levy linear regression normal harness characterization time change finite intervals
26 site:arxiv.org Gaussian free field weak characterization conditional first second moments martingale Bai domain conditions 2025 2026 Berestycki Aru conditional mean expectation covariance
27 site:arxiv.org Gaussian field Gaussian process characterization Ornstein Uhlenbeck stationary martingale quadratic variation Nelson linear forward and backward drifts time reversible SDE equilibrium reciprocal variance Brownian
~~~

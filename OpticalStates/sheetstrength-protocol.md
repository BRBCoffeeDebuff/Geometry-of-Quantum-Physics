# 56Q · Does locality along the time coordinate force one fluctuation scale?

31 December 2026 UTC · [Source 77257d4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/77257d4c505a64a8db926cf6f1247f75d7b24b23) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Use [56P's finite-family conclusion](localblank-proof.md) on the nonconstant Fourier coefficients of a periodic scalar sheet, stationary also under shifts in the original time coordinate. The midpoint law fixes decay along depth but leaves one noise strength per frequency. Impose only a zero instantaneous covariance between depth changes integrated against disjoint, mean-zero time windows. Determine the surviving strengths on a cycle of time samples and on a continuum circle. In the continuum check whether one finite-variance average with a sharp time edge changes the conclusion. Compare the derivative of the resulting section with [33G](../ActionScale/boundary-proof.md) and [42M](reflection-proof.md). Keep track of all factors and the constant mode.

## Earlier results

* [Aru and Woessner, Theorem 1.4](https://arxiv.org/pdf/2407.16261#page=3) (arXiv version) give a martingale-type characterization with local decompositions, moment bounds and zero boundary data. [Gu and Mourrat, Theorem 2.1](https://arxiv.org/pdf/1601.06408#page=3) (arXiv version) characterize the Markov property within a class of generalized Gaussian free fields. See [56O](phasebridge-protocol.md) for other domain Markov characterizations. Treat Gaussian free field reconstruction up to scale as established. Here the wave modes already satisfy 56P and the remaining question concerns the strength visible to particular time windows and a weaker covariance condition.
* [Dyatlov, Theorem 4.19](https://math.mit.edu/~dyatlov/18.155/155-notes.pdf#page=53) (lecture notes) gives the point-support theorem for distributions. Expect polynomial contact terms. [37T §4](turning-proof.md) already warns that disjoint probes can miss such terms in real time. [Bailleul et al., §3](https://arxiv.org/pdf/2312.15511) (arXiv version) explain another problem with a spectral cutoff. A frequency cutoff and a genuine spatial lattice are different operations. The search covered stationary random distributions, disjoint white noise, harmonic crystals, reflection and recent field characterizations. Selective public sources only. No priority claim.

## Checks

Compare the ordinary free field restricted to nonconstant modes with independent classical Gaussian oscillators and with colored driving. Try a local derivative perturbation, a nonlocal low harmonic defect and a missing zero-mode correction. Test sharp and smooth time gates as resolution improves. Compare direct cycle matrices with a frequency calculation, use a held-out lattice size and independent stochastic realizations. Deterministic tolerance $10^{-8}$ after accounting for discretization. Give one bounded prospective rejection test. No assumption that auxiliary layers are measurable in a light pulse.

## Queries

~~~text
1 Gaussian free field characterization harmonic conditional mean uncorrelated disjoint Laplacian tests boundary Markov covariance regularity locality stationary Fourier cylinder constant field scale
2 site:arxiv.org Gaussian free field martingale characterization covariance weak harmonic mean conditional expectation disjoint supports Dirichlet Markov 2026 Aru Berestycki Powell
3 site:arxiv.org discrete Gaussian free field characterization linear local conditional means graph Laplacian Finite graph second moment harness coupling harmonic crystals anisotropic conditional covariance
4 site:arxiv.org Markov Gaussian random fields spectral density rational covariance reciprocal polynomial locality Rozanov differential operator contact term distribution point-supported Gaussian free field reflection positivity
5 site:arxiv.org Gaussian Markov random fields partial differential SPDE time OU modes cylinder white noise scaling anisotropic harmonic autocorrelation field covariance consistency domain Markov locality Berestycki
6 site:arxiv.org Euclidean field Gaussian reflection positivity contact terms derivative field anisotropic higher derivatives covariance two directions positive spectral density circle finite regularity
7 site:arxiv.org 2026 martingale characterisation Gaussian free field Aru Woessner property weak conditional covariance continuum local Dirichlet test domains GFF
8 site:arxiv.org harmonic crystal Gaussian field Ornstein Uhlenbeck cylinder local quadratic variation independent noise modes periodic covariance frequency white noise spatial boundary massless free field Fourier
9 site:arxiv.org distribution point support only origin polynomial Fourier transform Schwartz distribution periodic local covariance white noise stationary generalized process derivative
10 site:arxiv.org positive definite locally supported covariance white noise generalized random functions independent on disjoint supports derivatives orthogonal random measure distribution periodic Gaussian field
11 site:arxiv.org Gaussian free fields restrictions arcs measures finite energy circle average construction conformal Markov Gaussian Dirichlet free field Fourier expansion curvature noise Brownian at times
12 site:arxiv.org random distribution Poisson covariance fractional Brownian Markov property characterizations Gaussian free field independent increments disjoint supports Laplacian action one scale Fourier coefficients 2025
13 lecture notes distribution supported at a point delta derivatives theorem pdf MIT melrose point support Theorem 1 Schwartz distributions
14 site:arxiv.org structural theorem distributions supported at a point Theorem 2.3.4 Hörmander Dirac masses derivatives
15 site:arxiv.org Gaussian free field cylinder Fourier modes Ornstein Uhlenbeck Liouville conformal dynamical field centered zero mode free field covariance nonzero modes formula
16 'A martingale-type' Gaussian free field fractional Gaussian free fields Aru Woessner publication doi 2026
17 'On generalized Gaussian free fields and stochastic homogenization' doi Gu Mourrat published
~~~

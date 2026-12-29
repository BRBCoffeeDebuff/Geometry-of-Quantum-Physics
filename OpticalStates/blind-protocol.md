# 41V · How much can two perfect histograms miss?

29 December 2026 UTC · [Source aa9f29e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa9f29e4ef7a7754e46f8561aa9e9e0ea7158ae3) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Question for the fixed-width, registered, first three Laguerre modes of [41U](twogates.md). Allow arbitrary density matrices. Determine the missing linear components of a spectrometer and Fourier timer. Test whether a small set of bins and a quarter-turn interference measurement suffice.

* [Evans and Lai, Theorems 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1709.08836#page=5), [Linear Algebra and its Applications](https://www.sciencedirect.com/science/article/pii/S0024379519304707), relate conjugate phase retrieval to real parts of outer products and give the six-real-vector result in dimension three. Attribute this reduction to them. Our bins are integrated effects. We ask which of these specific effects span the missing directions, including for mixtures.
* [Sych et al., Phys. Rev. A 86, 052123, Eq. (6)](https://doi.org/10.1103/PhysRevA.86.052123), [open version](https://arxiv.org/pdf/1211.4967#page=2), count $m(2d-m)$ independent operators at $m<d$ homodyne settings. In particular two settings give eight for $d=3$. We have a half-line spectrum and a Fourier time POVM rather than two rotated oscillator quadratures. The count needs its own proof here.
* [Shkarin, Corollary 1.5 and proof](https://arxiv.org/pdf/1209.1225#page=3) already constructs **orthogonal** Pauli partners using disjoint supports in a larger space. Test the possibility in this restricted analytic family and find the physical projection hidden from both traces. [Qin et al., Eqs. (2)–(5) and Fig. 1](https://arxiv.org/pdf/1405.6251#page=2) reconstruct complex single-photon temporal coherence by homodyne current correlations with local oscillator detuning. [Later spectral interferometry](https://pubmed.ncbi.nlm.nih.gov/32672211/) also uses phase information beyond intensities.
* Followed earlier constructions, later conjugate retrieval, temporal and spectral single-photon papers via indexed journal records, open manuscripts and search excerpts. No complete citation index or priority assertion. The specific residual question is linear rank, severity and repair for these two detectors and these three modes.

## Fixed comparison

1. Compare a normalized density matrix in a real orthonormal basis of three registered shapes to any matrix with the same spectral bins bounded by 0, 1, 2, 4, 7 and infinity and the same time bins bounded by minus infinity, −1/4, 0, 1/4 and infinity. Try replacing the time bins by just the central interval against the outside. Prove which real components it recovers, vary the width and test all possible deadlines as an upper bound. Check whether adding one projection with a relative phase gives full rank. Compare against the same analyzer with zero phase.
2. Search for the largest possible trace distance between exact lookalikes, using [41U's partners](twogates-proof.md) as a starting point. Test an equal mixture and a pure input separately. If orthogonal partners exist, take a matched projection onto the first as the primary comparison against the equal mixture. Independent launches, additive bias .02, midpoint classification and one-sided risk .01. All other cases are diagnostic. Include a phase error. The ordinary single-excitation Born law and classical mutual coherence give the same linear traces. No detector mechanism assumed.
3. Compare integrated effects from moment formulas with direct frequency quadrature and time propagation. Vary bandwidth and quadrature separately. Use a distinct full-rank random ensemble for inversion and seed 4129, synthetic counts 4130. Exact algebra first. Require final quadrature errors below $10^{-7}$, noise-free inversion below $10^{-9}$ and numerical rank threshold $10^{-10}$. Record conditioning and distinguish finite sampling errors from identifiability.

## Queries

~~~text
1 Pauli problem recovering density matrix Hermite Gaussian few modes rank tomography position momentum measurements mixed states real part polynomial reconstruction Laguerre functions
2 informational completeness homodyne tomography finite Fock basis truncated dimension d two quadrature projectors d^2 number of phases Sych Rehacek pattern functions
3 two intensity measurements pure state phase retrieval up to complex conjugation real frame phase retrieval stability real part uu* conjugate phase retrieval Evans Lai
4 intensity quantum tomography frequency time bin temporal mode density matrix polynomial Laguerre time mode pulse retrieval temporal gate measurement spectrum optimal sampling mixed state coefficients
5 phase retrieval autocorrelation polynomial conjugate retrieval stability real frames smallest singular value reconstruction quotient by global phase and conjugation spectral estimator
6 spectrum temporal intensity time reversal Cauchy wavelet quantum optical pulse tomography one photon mixed state complete characterization qudit phase retrieval finite Fock basis Laguerre
7 spectral temporal tomography time frequency Pauli partners finite Laguerre real part density matrix minimum bins recovery pulse intensity
8 Pauli problem pure state informational completeness quadrature Hermite symmetric real matrix finite dimensions Rehacek tomography
9 Evans Lai conjugate phase retrieval real frames Re Hermitian measurements later work citations minimum quadrature eigenfunctions
10 time frequency single photon full density matrix temporal tomography frequency bins reconstruct citing Qin temporal characterization spectral interferometry phase retrieval Pauli
11 Laguerre modes temporal Pauli problem energy distributions spectral time arrival phase retrieval moment matrix rank identification mixed states
12 informational completeness continuous variable measurements Sych 1211.4967 doi density quadrature rank
13 orthogonal Pauli partners wave functions position momentum identical distributions orthonormal time frequency pulses
14 orthogonal Pauli pairs partners maximal trace distance position momentum same densities infinite orthonormal Shkarin
15 orthogonal time frequency same intensity optical pulse Laguerre modes identical Fourier amplitude quantum tomographic Pauli partners
~~~

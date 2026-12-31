# 70E · Can one moving reference impose the same clock on every preparation?

31 December 2026 UTC · [Source 0b184782](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0b184782f9af85119b5729839b93ed1ccad97455) · [Plan](../RESEARCH_PLAN.md)

## Question

[70D](sharedtime.md) showed that all stationary pair comparisons can miss a loop. Add one assumption — the span of one reference trajectory contains every state under test. Assume only a finite-rank stationary pure reference, continuity and purity of the other histories, and exact cross-stationarity with the reference. Do not require the other histories to pass any self comparison. Seek a sufficient finite list of delays when the reference spectrum is calibrated, and a sensitivity bound for two modes. Compare data that establish a common law to data that reconstruct the unknown state.

## Screen

* [Merkel et al., pp. 4–5 on one-parameter records and pure states](https://arxiv.org/pdf/0912.2101#page=4), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.81.032126), discuss incompleteness of orbit measurements and generic pure-state recovery. [Peruzzo et al., introduction](https://arxiv.org/pdf/2509.24636), [published version](https://doi.org/10.1103/x88t-j8k9), review and extend dynamical tomography. [Beinert and Hasannasab, Theorem 6.1](https://arxiv.org/pdf/2103.10086#page=8), arXiv version, use collision constraints for an identification problem. Here the phases of repeated frequency gaps may coincide.
* [Discrete phase retrieval survey, pp. 2–3](https://arxiv.org/pdf/1605.08487#page=2), [IEEE Trans. Signal Process.](https://doi.org/10.1109/TSP.2016.2631455), describes the finite choice of reflected zeros on a fixed one-dimensional support. [Beinert, Theorem 2.2](https://arxiv.org/pdf/1605.05482#page=4), [Information and Inference](https://doi.org/10.1093/imaiai/iaw018), gives the related real case. The [60D example](angles.md) already uses nonuniqueness. Treat factorization as prior. Try replacing arbitrary real frequency gaps by integer labels preserving exactly their coincidences, then use continuity to rule out changes between distinct solutions.
* Checked accessible papers, older results and later indexed work in dynamical sampling, tomography, quantum clocks and phase retrieval. No priority claim. The question concerns whether a candidate must evolve with a given reference for every starting state despite ambiguity about which state it is.

## Tests

Compare two, three, repeated-gap, irrational and weakly populated spectra. Check recovery of gap sums from equally spaced delays and from dense scans. Test an aliased delay grid, a discontinuous reflected-zero switch, a smooth switch, a missing direction of the reference and a moving mixed state. Seed 70005, algebra tolerance $10^{-9}$, count mean tolerance five standard errors.

One stress test of the necessary stationarity condition — reference $(1,e^{-it})/\sqrt2$, candidate in the co-moving frame $(\cos\theta,\sin\theta)$, angle increasing from $\pi/4-\pi/6$ to $\pi/4+\pi/6$. Randomize between start and midpoint. Score a same-time match at the midpoint or any nonmatch at the start. Include all losses, .8 total efficiency, aggregate absolute probability bias .005. Reject constancy at 1,100 or more scores in 2,000 launches. Require both directional risks below .001. Endpoint-only and other variants diagnostic.

## Search log

~~~text
site:arxiv.org time evolution tomography "cyclic vector" stroboscopic quantum state tomography observability pure evolution phase retrieval single probe Hamiltonian nondegenerate gaps
site:arxiv.org dynamical sampling phase retrieval quantum systems single vector orbit time evolution Fourier magnitude nonzero cyclic generator
site:arxiv.org phase retrieval dynamical sampling Hamiltonian learning single orbit stationary overlaps calibration stability cyclic subspace complex phase retrieval
site:arxiv.org quantum process verification pure states "connected" spanning set nonorthogonal graph unitary dynamics certification stability unitarity
site:arxiv.org pure state transformation approximate unitary equivalence Gram matrices robust certification dimension tomographic completeness reference frame time generator Hamiltonian action on states
site:arxiv.org classical and quantum clocks autonomous environment exact quantum state tomography evolving reference single history time independent generator matching overlaps
site:arxiv.org projective design one parameter unitary orbit informationally complete POVM clock covariant phase incomplete diagonal effects measurement reconstruction
site:arxiv.org "observable" Hamiltonian "dynamical tomography" repeated observable single initial projective measurement rank one Fourier spectra unitary
site:arxiv.org finite spectrum approximate constant amplitude ultraflat polynomials inverse theorem convolution autocorrelation bounded below stability one Fourier coefficient
site:arxiv.org approximate Wigner theorem subsets stability approximate pure states projective measurement restricted set stationarity quantum orbit unitary estimation
phase retrieval finite ambiguities global phase finitely supported signals Hayes factorization one dimension zero flip autocorrelation classes finite solution set non-equidistant frequency Fourier
site:arxiv.org 1D phase retrieval Laurent polynomial zero flipping one dimensional finite number solutions modulus Laurent polynomial support autocorrelation factorization Hayes
site:arxiv.org proof univariate discrete Fourier phase retrieval ambiguous signals finite 2^(N-1) all solutions convolution Beinert
site:arxiv.org time evolution orbit single observable reconstruction pure state measurement incomplete gaps random unitary maps Deutsch Silberfarb weak tomography
site:arxiv.org phase retrieval exponential sums known frequencies collision free generic full spark determination continuous trajectory few measurements unitary evolution dynamical sampling 2026
"phase retrieval" "continuity" finite ambiguity determines time continuous path magnitude spectrum system identification dynamics shifts
site:arxiv.org covariant time POVM rank one phase distribution continuity fixed pure state clock time translation finite Fourier magnitudes information definition
site:arxiv.org orbit reconstruction pure state finite-dimensional "phase retrieval" autocorrelation nonuniform Fourier discrete dynamical sampling single observer continuous time
~~~

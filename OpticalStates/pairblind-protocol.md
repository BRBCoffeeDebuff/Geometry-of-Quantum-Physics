# 42A · Does a complete one-chamber number scan certify one excitation?

29 December 2026 UTC · [Source 2683c57](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2683c5764a634bd3d769f64e578b73191e9dab2e) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Change the [41W](polescan-proof.md) question from one-body tomography to **total occupation on each launch**. Use an ideal passive receiver with vacuum ancillary modes and perfect number resolution of just its stored mode at the common deadline. Allow every positive pitch and decay. Compare a one-photon mixed state with an equal mixture of vacuum and a symmetric two-photon pure state. Both have mean number one. A phase-insensitive one-mode number distribution is the complete record here.

* [Grangier, Roger and Aspect, Europhys. Lett. 1 (1986), Fig. 1 and the singles and coincidence probabilities on p. 174](https://www.cpt.univ-mrs.fr/~verga/pdfs/Grangier-1986.pdf#page=2) use both outputs of a splitter and a heralded coincidence gate. That established anticorrelation experiment measures a different observable from one stored mode. [Grünwald, Eq. (20) and Fig. 4](https://arxiv.org/pdf/1711.05897#page=9) addresses vacuum, single and multiphoton probabilities for a specified detection observable. A whole pulse may have additional modes.
* [Two-photon spectra of quantum emitters, Eq. (1)](https://arxiv.org/pdf/1211.5592#page=4) uses two sensors and independently selected center frequencies. See also [The colored Hanbury Brown–Twiss effect, Scientific Reports](https://doi.org/10.1038/srep37980). Distinguish the two-filter spectrum from its same-filter diagonal.
* [Probing few-particle Laughlin states of photons, Eq. (3)](https://arxiv.org/pdf/1311.7550#page=2) and [the later optical experiment](https://arxiv.org/abs/1907.05872) motivate the familiar squared difference giving a bosonic coincidence zero. Attribute that construction to prior work. The variables there concern transverse modes. Here the question is whether the coincidence node can persist after **every** projection onto the causal single-pole family, and what that says about the one-body rank.
* Searched single-photon certification, mode-selective counting, spectral correlations, optical boson states, diagonal projections, coincidence nodes and related observations via journal papers, manuscripts and excerpts. A focused search cannot establish priority. Conventional Fock statistics, coupling and projection are premises.

## Fixed comparison

1. Try a symmetric band wave proportional to $(x-y)^2 h(x)h(y)$ on $1\le x,y\le3$, $h(x)=P_2(x-2)$ with $P_2$ the Legendre polynomial. Derive all stored occupation probabilities against the one-photon state with the same first-order coherence. Try to break equality by varying pitch and decay, moving the common deadline, removing a moment cancellation or using two distinct filters. Find the minimum rank at which exact ambiguity can occur. Distinguish a rank-one coherence matrix from a general one-excitation state.
2. Compare polynomial division, direct two-frequency propagation, and an independent finite Fock calculation with a lossless completion. Refine quadrature and scan pitch separately. Require normalization and ideal scan agreement to $10^{-8}$, relative rank tolerance $10^{-10}$. Seed 4201. Keep misses. Compare ordinary classical continuous waves and state any extra classical counting assumption.
3. For the primary test use a balanced broadband splitter and two threshold detectors. Keep every trigger, use one registered time window per launch, efficiencies .70 and .60, independent dark probability .001 per detector per window. Include recovery and window losses explicitly or within a joint response bound. Allow .005 additive systematic error per coincidence probability including preparation contamination. Midpoint decision, one-sided risk .01. Estimate all four output probabilities. Compare a finite window model and detector failures. A secondary example with different cavities at pitches 1.5 and 2.5 and decay .2 is diagnostic. A positive coincidence does not by itself identify a particular two-photon wave.

## Queries

~~~text
1 photon number tomography same temporal mode photon bunching all filters two photon dark subspace identical single photon antibunching cavity frequency resolved coincidence
2 frequency resolved photon correlations two leapfrog photons Lorentzian filters identical zero diagonal G2 bunched antibunching Eberly time dependent physical spectrum sensors del Valle
3 two photon wavefunction same mode projection zero double detection Cauchy transform coincident photons analytic polynomial dark states all coherent modes Laughlin zero diagonal
4 single photon certification zero g(2) arbitrary mode multimode photon-number bounds vacuum single-photon purity effective second order correlation function Grunwald
5 bosonic quantum states vanishing two particle coincidences diagonal Laughlin zero contact projection symmetric polynomial Cauchy wavelets coherent state joint tomography kernel
6 single photon source multiphoton probability bounds autocorrelation threshold detection Grangier Roger Aspect experimental anticorrelation pair photon HBT efficiency
7 identical single-mode marginals distinguish vacuum two photon mixture from single photon reduced states pulse occupation temporal mode selective tomography spectral
8 single mode tomography photon statistics incomplete set optical modes orthogonal two photons same mode occupation zero all one-mode reductions photonic tomography polynomial
9 Cauchy transform two photon joint spectral amplitude state invisible identical filters zero two photon detection same filter distinct spectral photodetection cross-correlation
10 photon tomography multiphoton states via linear optics photon-number resolving detectors projectors symmetric product states identical mode coherent state Husimi complete
11 antibunching coincidence same frequency two photon spectra off diagonal diagonal suppression detecting number states identical filters photons scattering quantum pulses correlated spectrum Laughlin
12 Hong Ou Mandel photon number witness multiphoton bound autocorrelation model independent photons all modes threshold detector Sekatski single photon source benchmarking
13 two photon coherent-state diagonal tomography symmetric kernel vanishing photon added Laughlin angular momentum polynomial 2N-1 orbitals two body contact condition zero modes
14 nonclassical two photon bound second order intensity correlations filtering Cauchy wavelet analytic single mode detection G2 zero two photons mode rank Hilbert space
~~~

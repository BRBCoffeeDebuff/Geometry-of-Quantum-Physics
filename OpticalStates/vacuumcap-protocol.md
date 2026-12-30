# 54I · How often can a minimum-energy qubit export look empty?

30 December 2026 UTC · [Source 334fbd3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/334fbd3d50251a0c1f73e021a9f2bc9e58009213) · [Plan](../RESEARCH_PLAN.md)

## Finite resource comparison

Use [54H](quietqubit-proof.md) with $d=2$, at least two modes, a nondegenerate ladder from zero to $L$, a fixed pure initial store, exactly recoverable quantum data and mean optical number one. At the maximally mixed input maximize the probability of vacuum and the variance of measured photon number. First ask whether 25% from the two-level source is universal. Use positivity and the one-dimensional vacuum at each battery level to seek a bound as the source size grows. Check necessity of the maximizing source and the number histogram. Remove battery nondegeneracy as a separate test. A number measurement precludes using that same trial for the phase-sensitive recovery.

## Prior overlap

* [Michael et al., p. 3, discussion of equal mean number of codewords](https://arxiv.org/pdf/1602.00008#page=3), [published](https://doi.org/10.1103/PhysRevX.6.031006), already use optical codewords with equal means and different number distributions. [Two-mode metrology with fluctuations](https://arxiv.org/abs/1504.03562) is a neighboring question. Mean number alone need not regulate fluctuations. Here require an actual conserving encoder without other disposable ancillas.
* [Åberg, ladder reservoir and Appendix E](https://arxiv.org/pdf/1304.1060#page=2), [published](https://doi.org/10.1103/PhysRevLett.113.150402), uses uniform amplitudes across energy levels to supply phase. [Subsequent critique](https://arxiv.org/abs/1804.05154). No repeatability or catalysis is assumed here. The [preceding reversible-channel screen](quietqubit-protocol.md) covers the orthogonal-range and coupling ingredients. The target is a quantitative bound on number statistics conditional on minimum mean, exact recoverability and battery size. Searches of these and adjacent uses are selective.

## Before calculation

Test ladders with $L=2,3,4,8$ and hold out $5,13,32$. Compare a direct joint amplitude construction with the necessary conditions as a separate linear relaxation. Require recovered Bell overlap and complement errors within $10^{-9}$ and relaxation agreement within $10^{-8}$. Check both constant and fluctuating one-step means, correlations across the final battery states, dephasing, extra storage labels and a fixed port. Predeclare one illustrative number experiment with $L=8$ and calibrated missed events, with no fit across ladders.

## Queries

~~~text
1 quantum error correcting code vacuum projection bound maximum vacuum probability energy preserving optical transmission phase correlations error correction entanglement fidelity mean photon number
2 site:arxiv.org quantum code photon-number distribution vacuum component bound logical qubit energy equal mean Fock support binomial bosonic dual-rail correlations photon statistics
3 site:arxiv.org exact error correction bosonic number operator scalar expectation constraints minimal energies qubit subspace two-mode vacuum erasure random isometry Knill Laflamme
4 site:arxiv.org energy conserving quantum codes qubit reversible battery vacuum entanglement number distribution asymmetry quantum cloning approximate Eastin Knill battery correlations
5 site:arxiv.org energy-preserving quantum channel coding positive operator marginals stochastic dominance convex order occupation transport quantum missing diagonals
6 site:arxiv.org amplitude vector of matrix convex combinations equal marginals optical coding reversible channels energy conserving isometries compressed vacuum number variance code dimension
7 site:arxiv.org battery overlap shifted level distributions total variation shift reference states energy width qubit quantum coherence catalytic coherence bound
8 site:arxiv.org Bosonic number code vacuum component high Fock tail optimum mean photon number large fluctuations superposition vacuum and Fock phase estimation precision
9 site:arxiv.org reference frames superposition 1 to L equal amplitudes catalytic coherence shift Aberg energy changing gates repeated control lower bounds finite phase
10 site:arxiv.org reversible channel probabilistic quantum shift number light energy exact transfer uniform energy reservoir distribution energy coherence codes entanglement assistance
~~~

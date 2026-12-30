# 53Q · Which clock widths survive two gated readings?

30 December 2026 UTC · [Source 1377a62](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1377a6280e7445190b7b819c4832d971d20585db) · [Plan](../RESEARCH_PLAN.md)

## Question

Freeze the [53P integer spectrum](gateclock-target.csv), both gates $S_1,S_2$ and the same preparation and controls with arbitrary energy-dependent coupling. Determine the **minimum width of consecutive coherent driver energies** that permits the full path-resolved spectrum and both ideal gated totals. Distinguish a two-gate test from knowing each coherence separately. If there is a strict witness, seek a robust measured linear combination allowing bin errors. Try replacing both gates by a single shaped filter with the same discriminating power against narrower clocks.

## Prior overlap

* [Quantifying photonic high-dimensional entanglement, Fig. 1 and text before Eq. 1](https://arxiv.org/pdf/1701.03269#page=2), [published](https://doi.org/10.1103/PhysRevLett.118.110501) uses diagonal data and measured neighboring and next-neighboring temporal-mode coherences. They bound entanglement of formation from a pair of photons. We have sums across adjacent **frequencies**, a single light input, a separate clock and no individual coherence matrix elements.
* [Johnston et al., dual cone in the proof of Theorem 1](https://arxiv.org/pdf/1806.00653#page=3), [published](https://doi.org/10.1103/PhysRevA.98.022328), reduce coherence witnesses to positive principal submatrices. Here only consecutive windows occur. The energy-conserving realization and the restriction to windows were proved in [53P](gateclock-proof.md) using the [listed sources](gateclock-protocol.md). Also screened phase-estimation cost functions and [two-basis certification](https://arxiv.org/abs/1709.07344). [41U](twogates-protocol.md) concerns phase retrieval for three Laguerre shapes, a different task. Public manuscripts, incomplete coverage. The small instance and meter design are the remaining tasks.

## Comparisons and controls

Treat a numerical optimization as a search only. Check an exclusion witness by exact matrix tests and a positive result by explicit, exactly feasible ensembles. Try the previously failed three-level example, a coherent nine-tone wave and a diagonal mixture. Verify all moments by a direct finite phase transform, refine the grid separately and reach $10^{-10}$ absolute agreement. Hold out a third harmonic as a check on stronger claims. Account for reference drift, unused bins and finite counting precision in the proposed single primary witness. The ordinary quantum model and classical coherent propagation of each prepared part both predict the same records.

## Queries

~~~text
1 witness coherence dimension temporal pulses energy reference clock tridiagonal positivity visibility two harmonic time bins nearest neighbor Schmidt number additional Fourier constraints
2 site:arxiv.org tridiagonal overlap time bin energy entanglement dimension witness simultaneous coherence visibilities nearest neighbor high dimensional Franson correlations lower bound
3 site:arxiv.org chordal graph positive semidefinite dual banded local matrix certificate sparse decomposition quantum state witness nearest neighbour coherence
4 site:arxiv.org finite quantum clock modes consecutive gap resource theory energy width deterministic transformations mixed states support coherence number banded matrix energy
5 site:arxiv.org simultaneous nearest and next-nearest neighbor overlap fixed diagonal PSD phase estimation moment constraints Toeplitz cosine second reference state optimal sine
6 site:arxiv.org coherence number comparison matrix robustness k incoherent multilevel coherence witness SDP quantum states Ringbauer Johnston
7 site:arxiv.org certifying coherence in time bin states semidefinite programs conjugate observables time and frequency tomography spectrum intensity ambiguous optical pulse 2026
8 site:arxiv.org 'certifying multilevel coherence' Ringbauer hierarchy SDP witness principal submatrices
9 site:arxiv.org high dimensional entanglement witnesses incomplete measurements nearest neighbor visibility Bavaresco two bases temporal photonic matrix positive semidefinite 2026
10 site:arxiv.org maximum coherences fixed energy modes nearest neighbor overlap of phase random states thermodynamic stationary operations Fourier clock cost
11 site:arxiv.org constrained coherence k two diagonal distributions trigonometric moment uncertainty optical wave phases mixed state bandwidth
~~~

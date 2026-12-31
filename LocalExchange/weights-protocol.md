# 60R · What remains if each occupation has its own phase?

31 December 2026 UTC · [Source 22951275](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/229512752314d94c65080402970731da14c368da) · [Plan](../RESEARCH_PLAN.md)

## Candidate result

Use balanced mixers and one on/off counter per side. Assume only local number averaging and support on identical pairwise occupation labels before loss. Drop the squeezed-state probabilities and the phase-noise law. Seek the best universal multiplier for each harmonic of the joint silence in a lower bound on negativity, including a finite grid. Disprove exact recovery by cancellation if possible.

## Overlap

- [Khasin et al., Theorem 1](https://arxiv.org/pdf/quant-ph/0701005#page=2) and [60Q](fading.md) give the exact negativity given all matrix entries. [Gärttner et al., Eq. 1](https://arxiv.org/pdf/1706.01616#page=2), [PRL 120, 040402](https://doi.org/10.1103/PhysRevLett.120.040402) extract multiple-quantum coherence orders by rotating and measuring a state overlap. Their intensities are quadratic in the state.
- [Martin et al., Eq. 3, Fig. 2](https://arxiv.org/pdf/1701.03269#page=2), [PRL 118, 110501](https://doi.org/10.1103/PhysRevLett.118.110501) lower-bound entanglement of formation using time-bin matrix elements. [Bavaresco et al., Eqs. 20–21](https://arxiv.org/pdf/1709.07344#page=9), [Nature Physics 14, 1032](https://doi.org/10.1038/s41567-018-0203-z) bound unwanted coherences by population data. [Li, Huber and Friis, Theorem 1](https://arxiv.org/pdf/2406.04395#page=2), [npj QI 11, 50 (2025)](https://doi.org/10.1038/s41534-025-00990-6) handle arbitrary bases for a finite-dimensional Schmidt-number bound.
- Here the linear harmonic of two threshold readouts mixes **all** totals. Optimize the matrix element over unbounded photon number for these effects. Include common loss per local mode, arbitrary independent dark probabilities, and aliases on finite equally spaced scans. The general Fourier, coherent-state and correlated-state tools are prior work. Search limited to indexed material, no originality guarantee.

## Checks before use

Test maxima through harmonic 10 and totals 140. Check loss by direct rotations and binomial thinning independently. Use independent density matrices including nonuniform random blocks, selected extremizers, destructive interference and grids of both parities. Reject any bound violation above $10^{-9}$. Hold out a higher harmonic and asymmetric losses. Design one finite scan that would lower-bound negativity conditional on trusted matching.

## Search log

~~~text
site:arxiv.org negativity maximally correlated states measuring coherences witness bounds in terms of fringes visibility offdiagonals entanglement high dimensional multiphoton
site:arxiv.org high-dimensional entanglement certify negativity two basis interference visibility time bin entanglement off diagonal thresholds de Riedmatten Bavaresco
site:arxiv.org extracting multiple quantum coherences phase cycling harmonics entanglement bounds photon number Fourier interference density operator
site:arxiv.org spin coherent states Q function spherical harmonics off-diagonal matrix elements phase tomography multiphoton binomial visibility bound maximum angular separation Fock states cat
site:arxiv.org phase Fourier coefficients NOON state entanglement witness fidelity multi photon coincidences highest visibility two branches asymptotic binomial spin multiphoton balanced beamsplitter limit
site:arxiv.org extracting negativity Fourier harmonics off diagonal entanglement precession rotating spin measurements negativity Schmidt correlated phase
"Quantifying photonic high-dimensional entanglement" visibility interference lower bound witness negativity generalization 2025 coherence sum matched time bins
"Measurements in two bases" certifying high dimensional entanglement few settings improvements 2025 2026 witness randomized interference visibility negativity
phase harmonic of spin coherent state Q function bound binomial random walk fixed displacement sharp maximum n steps probability exactly k k squared
site:arxiv.org "High-dimensional entanglement witnessed by correlations in arbitrary bases" Theorem 1 2025
~~~

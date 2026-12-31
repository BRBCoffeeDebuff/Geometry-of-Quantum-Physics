# 46H · Can a few phases certify a single excitation?

30 December 2026 UTC · [Source 6ddaad1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6ddaad1792c8f7591f87eb4d0a0942ea5b444890) · [Plan](../RESEARCH_PLAN.md)

## Prior results

Use a reference in the target wave shape only. At fixed total strength average the probability of joint silence over its common phase. Test a single excitation in that mode with all orthogonal paths blank, against arbitrary positive states, with no excitation cutoff.

* [Allevi et al., Eqs. (1)–(3)](https://arxiv.org/pdf/1302.2011#page=3) ([JOSA B](https://doi.org/10.1364/JOSAB.30.002621)) give the number-diagonal Poisson weights for phase-averaged coherent states. [Monteiro et al., p. 2](https://arxiv.org/pdf/1502.02996#page=2) ([PRL](https://doi.org/10.1103/PhysRevLett.114.170504)) describe displacement and non-number-resolving tests for optical path entanglement. [Building trust for continuous variable quantum states, Theorem 1](https://arxiv.org/pdf/1905.12700#page=6) ([TQC](https://doi.org/10.4230/LIPIcs.TQC.2020.3)) uses heterodyne statistics and a support bound in that theorem.
* [Lee et al., §II Eqs. (1)–(2)](https://arxiv.org/pdf/2003.06302#page=2) ([JOSA B](https://doi.org/10.1364/JOSAB.393200)) resolve an equally spaced circle of coherent vectors into orthogonal excitation classes modulo the number of phases. [Sanders, review](https://doi.org/10.1088/1751-8113/45/24/244002) discusses circular representations. [Lower Bounds on Coherent State Rank](https://arxiv.org/abs/2604.00766) studies approximation complexity. Use the known decomposition and separate exact from approximate span.
* Screened phase-averaged tests, single-excitation fidelity witnesses, circular superpositions, related characterization work and later analysis. Some sources available as excerpts or abstracts. No priority claimed. Determine the exact worst compatible target population when every measured probability matches the target, and whether the average loses information for these data.

## Freeze before computing

1. Optimize the ideal continuous-phase gap for this target. Then restrict to equally spaced phases at squared strength $\sqrt2$. Examine 2 through 10 and hold out 12. Compare with complete loss of coherence and an ordinary coherent-wave mixture. Ask whether *any* finite set of exact quiet readings can identify this target without further promises.
2. Derive a population bound and construct the least favorable state. Independently form finite coherent projector matrices and check the bound against their spectrum and the fitted individual phase readings. Refine excitation cutoff independently. Require $10^{-9}$ absolute error for resolved rates and bounds. Use two and three phases as controls.
3. Only eight phases enter a finite decision. Compare the ideal target against target population at most .5 at the effective measurement plane. Use independently uniform random phase choices and all launch bits. Bound reference amplitude-vector error by .004 in optical norm and other absolute probability bias by .003, including dark events. Use a midpoint decision with one-sided .01 risk in either direction. If the intervals overlap the test fails. This is a conventional measurement, without a claim that an excitation was generated from geometry.

## Queries

~~~text
1 certification single photon fidelity witness phase randomized coherent reference displacement no click probability varying phase fixed amplitude detector tomography
2 single Fock state fidelity witness Husimi Q radial average phase randomized coherent state POVM displaced vacuum optical number bounds photon statistics
3 phase randomized weak coherent states discrete phases modulo photon number Poisson mixtures cat states tomography intensity Q photon state certification
4 site:arxiv.org optical photon number measurement phase averaged Husimi Q function photon number statistics coherent probe unbalanced homodyne no click phase averaged displacement
5 site:arxiv.org phase randomized coherent state diagonal Poisson distributions phase average decoy discrete randomization fidelity photon number cat states modulo
6 site:arxiv.org heterodyne certification single photon Fock state fidelity witness dimension independent no energy bound heterodyne estimators Chabaud
7 site:arxiv.org certifying single photon Fock state threshold detectors phase randomized displacements lower bound photon number coincidence Hanbury Brown measurement
8 site:arxiv.org coherent states circle evenly spaced photon number modulo superpositions coherent states circular states phase rotation cat Fock eigenvalues root of unity photon states
9 site:arxiv.org approximate Fock states by coherent states finite superposition rotated coherent states circular number states fidelity projection coherent rank
10 site:arxiv.org photon fidelity witness randomized global phase displacement on off detector single photon path entanglement vacuum coherence bound
11 site:arxiv.org coherent state projector photon fidelity radial phase tomography Poissonian probabilities photon dispersion pattern no-click homodyne
12 site:arxiv.org fidelity lower bound single photon unconditional measurement displaced vacuum heterodyne Chabaud stellar rank Fock verification 2025 2026
13 site:arxiv.org finite set coherent states span nonclassical rank Fock linear combination coherent states exact rank Waring photon number
~~~

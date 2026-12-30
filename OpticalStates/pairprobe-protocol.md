# 53C · Can a bounded return reading replace the assumed energy ceiling?

30 December 2026 UTC · [Source aa15710](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa15710a6dc3d72c7476d973a3a84d60344535ab) · [Plan](../RESEARCH_PLAN.md)

## Question and comparator

Keep signed arbitrary representations, the common input and path reader of [53A](softmark-proof.md). Drop the cost cap. Use the calibration error averaged over uniformly permuted paths and a **finite** set of relative phases. After a random orientation pick a uniform pair of arms, turn them by $\theta,-\theta$ with density $(1+\cos\theta)/(2\pi)$ on one cycle, and interfere this branch against bypass with the same orientation. Read one dark bit per launch. Seek a quantitative bound on the weight outside the fundamental and conjugate rotation types, including arbitrary common shifts. Compare Haar orientations with a small additional Fourier component on three paths. An untested high representation or a perfect path code that beats the bound is a failure.

The ordinary wave and its conjugate predict $1/(2m)$ dark. A classical interferometer gives that normalized intensity fraction. Standard quantum theory gives exactly the prescribed measurement law. Discrimination of absolute offsets by these relative operations is impossible. This is a test of a consequence of the geometric proposal using bounded readings, without assuming that the surface cost is measurable.

## Sources and differences

* [Particle number projection, Eq. 20](https://arxiv.org/pdf/2208.11567#page=8), [published review](https://doi.org/10.1140/epja/s10050-022-00911-7), and [Fejér spectral estimation §II](https://arxiv.org/pdf/2004.04889#page=3), [published](https://doi.org/10.1103/PhysRevA.102.022409), use established harmonic selection. The two-term Fejér density is elementary. [Symmetry tests](https://arxiv.org/abs/2305.14560) give related projection methods.
* [Linear optical certification preprint, Thm. 1](https://arxiv.org/pdf/2602.12269#page=7) includes reversal toward an assigned photon state. [Indistinguishability preprint, Thm. 1](https://arxiv.org/pdf/2609.37620#page=4) uses a cyclic symmetry on internal states of an assigned particle array. Here the sector label itself is unknown. [53B](phaseguard-protocol.md) covers what finite phases alone can and cannot erase. Citation checks were selective, with no priority claim.

## Checks and preselected comparison

Independently integrate the phase law and compare direct controlled amplitudes against the weight calculation. Include high rotations, the phase-insensitive opposing pair, a finite alias grid and calibration without center averaging. Tolerance $10^{-9}$ deterministic, seed 5303 for random orientations. Hold out seven paths and frequency 131. For $m=7$ test at least 10% unwanted rotation weight with 100,000 randomized path checks against an error ceiling .0001 and 200,000 independent return measurements. Require joint size .025 conditional and .025 calibration allowance, absolute dark bias .0002. Count path misses as wrong. Centered alternative is the ideal mark with actual path errors at most .000005 including misses. Power below .9 is a design failure.

## Queries

~~~text
1 random phase test certify single photon relative phase charge number eigenvalue path marking weight via Haar random interferometer finite resolution phase overlap absolute value cost
2 site:arxiv.org group character sampling randomized controlled interference quantum number verification projections Fourier projector relative rotation energy finite quantum angles Fejer kernel spectral estimation
3 site:arxiv.org Fejer kernel minimization phase estimation quantum triangular law finite Fourier coefficients absolute difference characteristic function verification number projection
4 site:arxiv.org unitary group representation SU(n) orbit quantum geometry normalized character fundamental representation gap maximal difference weights randomly conjugate diagonal U(1)
5 site:arxiv.org optical single photon certification absence of vacuum detect multi-photon number random phases controlled rotation ancilla without photon distinguishing energy 2026
6 site:arxiv.org symmetry restored operators group projectors quantum symmetry verification sampling non-Abelian state testing finite rotations lever coherent characterization
7 site:arxiv.org phase estimation Fejer kernel quantum estimation Fourier series triangular window time signal squared sine approximate projector frequency
8 site:arxiv.org quantum measurement random time Fourier spectral projection energy distribution estimator Hadamard test phase single qubit eigenvalue randomized time Fourier fejer
9 site:arxiv.org bosonic linear optics tomography single photon fidelity bounds passive U(m) irrep photon mode phase error dimension 2026
10 site:arxiv.org statistical witness single photon state certification optical Krawtchouk relative phase measurements photon randomness verification linear optics multiport
~~~

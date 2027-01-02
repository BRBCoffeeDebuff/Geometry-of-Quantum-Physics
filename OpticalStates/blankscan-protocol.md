# 52Q · Can a single random phase remove the need for an empty path?

30 December 2026 UTC · [Source d89102a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d89102a1d25458307fe57c10ed48796e1f24552b) · [Plan](../RESEARCH_PLAN.md)

## Observable

Drop the zero-arm assumption of [52P](signedbit.md). Retain genuine strongly continuous $U(2)$ controls and allow any signed order, spin, mixture and coherence. The quantity to bound is now the weight on **all three** conditions, first order two, second order zero and spin one. Randomize the second arm before and after the fixed operation, all inside the controlled branch. Compare a finite menu, two independent uniform angles, one uniform angle applied twice with the same sign, and the conjugating choice of opposite signs. The source is independent of the settings. Average the bright bit on every launch, including failures. Quantum optics predicts .875 for the ordinary pair. A normalized classical fundamental wave in the first path gives about .717 as an interference intensity fraction.

Seek a bound uniform over arbitrary states and dimensions. The more demanding target is to preserve the sharp alternative ceiling in 52P using one continuously sampled angle with two applications. Exact finite discrimination at unlimited precision would not solve the finite precision problem. Try common determinant shifts and coherent superpositions in each sign. For a prospective test use 150,000 independent launches and 52P's apparatus tolerances. Additionally require a common applied phase distribution within .0005 total variation of uniform, independent of the fixed splitter and phase errors. Use one-sided .025 and .025 for joint calibration. Power below .9 counts as a design failure.

## Prior art

* The particle-number Fourier projection in [Eq. 20](https://arxiv.org/pdf/2208.11567#page=8), [published review](https://doi.org/10.1140/epja/s10050-022-00911-7), gives the independent two-angle benchmark immediately. See also the [2026 preprint on symmetry-adapted state preparation](https://arxiv.org/abs/2601.08533). Physical projection and an average interference score use different resources.
* [Phase-incremented echo trains](https://doi.org/10.1016/j.jmr.2016.12.006), [§I](https://arxiv.org/pdf/1612.05661#page=2), and [optical cogwheel cycling, Eq. 4](https://arxiv.org/pdf/2412.07492#page=6), [published](https://doi.org/10.1063/5.0233694), use coordinated phase increments to select pathways. Harmonic selection is prior work. Here orders can be unbounded in both directions and unwanted coherent pathways need a uniform inequality even if they survive averaging.
* [52I](emptyarm-proof.md) documents the central shift. [52O](orderbit-proof.md) gives the finite-angle recurrence argument. [52P](signedbit-protocol.md) traces the needed spin estimates to Meckler. These searches are not a comprehensive priority check.

## Checks

Compare Fourier selection with direct matrix averaging and optimize the measured score over unwanted coherent vectors by eigenvalues. Check all twice-spins to 18 at several total shifts and hold out 35 and 52. Use a second method for the infinite tail, with rational finite checks where needed. Require absolute error below $10^{-9}$ on exact matrix identities. Include a finite cyclic grid as a deliberate alias and a one-sided rotation as a broken control. No source draw is fitted.

## Queries

~~~text
1 U(2) optical rotation determinant twist spin representation global phase energy empty mode ambiguity measurement controlled unitary finite sample aliases
2 site:arxiv.org distinguish irreducible representation compact group identification black box tomography global phase unknown charge integer phase aliasing group twirling central character
3 site:arxiv.org symmetries quantum interferometry unknown number projection random gauge angles controlled spin particle number restoration parity projection filter optical phase
4 site:arxiv.org ground state overlap estimation random controlled time evolution filter expectation projector arbitrary Hamiltonian qubit Fourier projection phase
5 site:arxiv.org measuring projector population charge sector symmetry restoration using hadamard test particle number projection randomized phase Fourier spin
6 site:arxiv.org quantum group representation projector twirling symmetry projection random phase filters controlled unitary symmetry verification spin measurement 2026
7 site:arxiv.org symmetry projection particle number operator Hadamard test linear combinations symmetry restoration ancilla Fourier integral Lacroix
8 site:arxiv.org symmetry restoration quantum computers particle number projection spin quantum circuits phase estimation use symmetries 2025
9 site:arxiv.org 'phase cycling' NMR coherence transfer pathway selection integer multiples pulses phases multiple quantum coherence transfer spectra
10 site:arxiv.org multiple quantum coherence orders phase cycling pathways Fourier leakage bounds tomography spin 2025 2026
11 site:arxiv.org ancilla controlled interference projectors postselection free Hadamard test symmetry projector filtered expectation values symmetry expansion
12 site:arxiv.org phase estimation bounds unbounded energy high frequencies aliasing irrational coherent unitary powers finite set times recurrence theorem
~~~

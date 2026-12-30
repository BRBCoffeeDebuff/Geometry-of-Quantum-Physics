# 48S · What can a coherent observer at one exit recover?

30 December 2026 UTC · [Source a3fff31](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a3fff31e7216459b697515a04d4e86a505854eb7) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Keep the [48R](fullclock.md) passive delay collector, vacuum ancillary inputs and unknown number distribution with arbitrary internal states. First fix one calibrated setting over all launches. Allow any coherent processing of all times at **one** exit and photon counting insensitive to internal labels. Compare to a second arm, to direct timestamps, and to a classical wave with Poisson counters. Test whether attenuation to the weakest transmitted direction determines the entire worst-case statistical experiment for estimating incident number probabilities. Include mode mixing, finite precision, unknown photon tails and a blind direction. Separate this from physically reversing the loss or predicting a number on a single trial.

## Screen

* [Miller, Optics Express, Eqs. (2)–(5)](https://doi.org/10.1364/OE.20.023985) gives the singular optical directions. [Classical simulation with nonuniform losses, Theorem 1 and Eq. (4)](https://doi.org/10.22331/q-2020-05-14-267) extracts a loss layer. [48K](collectone-proof.md) calculates the two spectral ends of this delay. Attenuating stronger modes down to the weakest and an ordinary binomial law at uniform loss are standard operations.
* [Inverse Bernoulli transform, Eqs. (4)–(6)](https://arxiv.org/pdf/2110.04918#page=5), preprint consulted, treats inversion and convergence. [Photonic error cancellation, Sec. III](https://doi.org/10.1103/PhysRevA.110.022622) considers an inverse map with other resources. [Population recovery, Theorem 4 and Eq. (12)](https://arxiv.org/pdf/1702.05574#page=7) treats estimation from random transformations. Its erasure channel observes survivors of zeros too. Here lost photons have no such flags. Credit statistical comparison by randomization to [Blackwell (1953)](https://doi.org/10.1214/aoms/1177729032).
* Remaining comparison concerns equality of worst decision risks over arbitrary multimode states for this single accessible channel, and the price paid by the specific full-clock examples. Searched optical equalization, statistical inversion, sensing and related work through available indexed texts, preprints and selected citations. No general priority claim.

## Predeclared checks

Use the three-time two-polarization mixtures from 48R, equal .90 detection efficiency and uniform inverse attenuation. Compare all registered numbers with binomial thinning, using direct bosonic propagation. Check rotated masks, two to eight times, normalization, vanishing coupling and loss of coherence. Require absolute discrepancies below $10^{-8}$. Bound sensitivity to a transfer calibration error before a finite sample decision. Use one test on the event of exactly one detected photon with .001 absolute residual uncertainty per source and worst risks .01. If impossible at that budget, retain the failure and report the ideal-bias cost. Higher rates available for special source families must not be interpreted as minimax improvements.

## Queries

~~~text
1 photon number distribution inverse loss tomography passive equalizing singular values mode-dependent loss universal mode independent loss optical quantum channel post-processing
2 site:arxiv.org passive mode dependent loss equalization optical network singular values filter probabilistic recovery quantum mode uniform attenuation smallest singular value
3 site:arxiv.org loss inversion photon statistics photon number distribution binomial thinning efficiency inverse bernoulli transform stable reconstruction single photon efficiency threshold
4 site:arxiv.org correlation tomography hidden mode distinguishability uniform loss multimode photon number counting arbitrary modes passive linear optical network
5 site:arxiv.org quantum state recovery probabilistic reversal measurement singular value bound procrustean optical filters quantum channels
6 site:arxiv.org inverse of passive linear optical network multimode lossy matrix optical decomposition mode-dependent losses uniform loss singular values
7 site:arxiv.org loss mitigation boson sampling photon number statistics inverse Bernoulli transformation noise photon loss tomography single photon weight threshold statistical efficiency
8 site:arxiv.org optical temporal modes passive unitary delay line arbitrary transformation time bins coherent recombination singular value losses one port time multiplexed
9 site:arxiv.org attenuation photon number statistics inverse loss map Bernoulli transform stable cutoff convergence inverse Bernoulli 0.5
10 site:arxiv.org lossy population recovery optimal sample complexity erasure single weight analytic continuation binomial thinning Polyanskiy
11 site:arxiv.org Blackwell comparison experiments sufficient statistic minimax risk binomial thinning poisson photon loss bosonic channels recovery
12 site:arxiv.org 'quantum measurement reversal' minimum singular value unlearning probabilities filtering linear optics
13 site:arxiv.org optical universal component loss singular modes attenuators linear transformations lossy network singular value decomposition Miller unitary optical SVD
14 "Existence criterion" inverse Bernoulli transform photocount doi statistics
15 Blackwell comparison experiments equivalence deficiency quantum statistical experiment theorem randomization condition Buscemi 2012 doi
16 site:arxiv.org random loss channels Fock distribution minimax quantum sensing single mode optimal lossy counting number diagonal signal states Nair
17 site:arxiv.org 2025 2026 nonuniform loss mitigation optical singular values attenuating channels temporal mode photon number reconstruction photocount statistics multimode inverse
~~~

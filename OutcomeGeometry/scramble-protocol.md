# 35V · Can forgetting a phase fix the missing joint probabilities?

29 December 2026 UTC · [Source 709456e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/709456eb1df29a4bedb83283ba1fa6b1457b4fa3)

In [35U](reverse-proof.md) the three-port ambiguity has one direction. Try a test using a single populated input, a known splitter tree and a random phase shift, followed by the mixer. Compare to a mixture of sharply occupied inputs with the same observed intermediate number law. Test the cost of requiring equivalence, including a missing phase and a hidden internal label. Is the earlier row and column symmetry still needed? Count the different intensity vectors separately from the relative phases.

## Prior results

* [New J. Phys. (2018), Eqs. 1 and 5](https://doi.org/10.1088/1367-2630/aab746), [preprint](https://arxiv.org/pdf/1710.08495#page=3) gives the known mixture equations using phase-randomized coherent inputs and practical detectors. [Later preprint, Eqs. 11–15](https://arxiv.org/pdf/2610.04581#page=6) contains the optical phase average and inference methods. Conditioning independent Poisson sources on a total gives a multinomial. Treat the broad reconstruction idea as prior.
* [Multiphoton Tomography with Linear Optics and Photon Counting, PRL 121, 250402 (2018), Theorem 1](https://arxiv.org/pdf/1806.02436#page=2) treats quantum-state tomography by mode mixing, a different unknown. [Projective toric designs, Definition 2.5](https://arxiv.org/pdf/2311.13479#page=4) gives finite phase quadrature. [Boson Sampling as Canonical Transformation, §5](https://arxiv.org/pdf/1502.07483#page=6) gives generating functions for transition amplitudes. [35U](reverse-protocol.md) covers the single-port formulas, reversal and prior probability reconstruction. The squared permanent is the standard comparator.
* Searched spin and bosonic coherent tomography, multinomial and Bernstein mixtures, phase averaging, torus designs, linear network reconstruction using coherent sources and subsequent work. Selected preprints, journal papers and indexed extracts. No exhaustive citation access or originality claim. The narrow issue is the missing joint information after deletion, including the minimum number of distinct intensity settings in the remaining linear problem.

## Preselected comparison

1. Take a known complex unitary mixing amplitudes, fixed total, and a single populated source. Use the one-input multinomial law for a complete optical path, including recombination. Require a separate equivalence after phase averaging to the classical mixture with those multinomial intermediate weights. Determine its implications and what is lost by assuming only the same intermediate histogram. Check whether a finite set of phases suffices, and distinguish preparation equivalence for a fixed detector from all possible measurements.
2. Focus on the two rival three-particle, three-mode tables of 35U. Optimize the absolute contrast in the preselected signed score of ordered output occupations over the entire input power simplex. Try equal intensities and all two-path mixtures. Compare continuous averaging with 1, 2, 3, 4 and 8 equally spaced phases on a two-path face, including a shifted grid. Include held-out $(.55,.30,.15)$. Try reconstruction with and without the earlier constraints, find a lower bound on the number of power settings and test leaving one input dark. Check three modes through four units, four modes through three units and binary two-particle interference. Independent verification by wave summation and occupation propagation to $10^{-9}$.
3. For the optimized three-mode power vector compare the phase-averaged ensemble and the matched mixture, using independent groups of equal size. Contrast the signed score on the mixture minus the score on the divided source. Choose the sign convention giving a positive difference for the 35U alternative. Midpoint decision, .002 adverse bias for each group's mean, .01 risk each way. Use all triggers. Report what failure rejects. Only this comparison receives a sample budget. No laboratory or randomized trial data.


## Search ledger

~~~text
n8430  SU(2) spin coherent states diagonal operator tomography Bernstein polynomials phase averaged binomial number states dephasing fixed particle number finite set
n8431  phase randomized spin coherent states binomial mixture fixed N photon number quantum tomography reconstruction binomial coefficients passive linear optical networks
n8432  classical derivation boson scattering probabilities phase averaging decomposition coherent state Fock input dephase random phases Bernstein occupation distribution
n8433  deriving permanent from phase average classical intensity moments coherent states boson sampling exact classical reconstruction scattering Tichy Chin
n8434  quantum linear optics tomography SU(d) coherent states multinomial fixed photon number passive linear optical networks phase-twirling Fock states diagonal measurements
n8435  classical wave intensities random phases multiphoton interference transition probability coherent states tomography matrix Fock states boson bunching phase randomizing passive linear network Q function
n8436  "binomial mixture" phase randomized spin coherent states fixed photon input number diagonal reconstruction moments Bernstein polynomials tomography
n8437  phase twirling number dephasing N+1 random phases diagonal N photons Fock occupation states channel discrete dephasing rank minimal unitary
n8438  "phase randomization" fixed photon number interference nth order coherence transition probabilities boson sampling Q function polynomial extraction laser light Fourier random discrete
n8439  phase randomizing channel Fock state mixture multinomial distribution passive splitter phase averaged coherent fixed occupation equivalence estimator generalized probability dephasing
n8440  projective toric designs dephasing finite phase sampling coherent states diagonal complex torus design measurement phases lower bound Iosue
n8441  recover matrix elements of linear optical networks coherent state tomography input amplitudes permanent transition probabilities quantum process tomography polynomial finite differences phase randomization
n8442  passive linear optics tomography fixed N bosons spin coherent states multinomial measurement Fock state SU(M) photon occupations Banchi tomography polynomial
n8443  boson sampling probability generating function permanent identity phase integration classical intensity formula Gurvits random roots polynomial monomials Fourier classical optical simulation
n8444  projective toric designs Iosue DOI 2311.13479 degree design definition theorem
n8445  "Multiphoton Tomography with Linear Optics" doi Banchi
n8446  "Characterizing multi-photon quantum interference" threshold detectors doi
n8447  random phases measure |permanent| squared laser coherent input occupation matrix probability product mixture classical optical fields exact tomography Fourier weak coherent 2026
~~~

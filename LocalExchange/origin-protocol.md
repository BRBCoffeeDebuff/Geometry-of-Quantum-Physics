# 63K · Can two returns tell the devices apart without a shared launch time?

31 December 2026 UTC · [Source 99e08700](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/99e087003072c8338d0a6f9c613b5b4f2562a4db) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Use [63G](scatter.md) at separation one. A common shift of all envelopes is unobservable to the receiver. Use effects commuting with this shift for every real translation. Do not assign a uniform probability density on the real line. Compare one return, two independent identical returns on distinct labeled channels sharing that shift, and independently unknown shifts. Can an experimentalist recover contrast with a fixed delay in one channel and two timestamps whose **difference** is saved? Can any finite number of copies suffice for certainty? Compare ordinary interference of envelopes with ideal independent excitation counting. Separate the general invariant quantum benchmark from the proposed passive device.

## Screen first

* [Hiai, Mosonyi and Hayashi, Example 6.5](https://arxiv.org/pdf/0904.0704#page=25), [JMP](https://doi.org/10.1063/1.3234186), decompose copies of two pure states into total-charge sectors for a circle group. Their two weights differ, while here the one-return spectra are identical. [Notes 53T](../OpticalStates/morepulses-proof.md) and [40P](../OpticalStates/pairtime-proof.md) already use sector discrimination with a finite clock and continuous total energy with relative arrival times, respectively. [Hypothesis testing between quantum ensembles, §II](https://arxiv.org/pdf/2608.21321) is a 2026 preprint on finite ensembles. [Smith, Piani and Mann, §II](https://arxiv.org/pdf/1602.07696#page=2), [PRA](https://doi.org/10.1103/PhysRevA.94.012333), discuss the divergent naive average for translations. Treat spectral decomposition and Helstrom discrimination as prior work.
* [Characterization of single photons, Eqs. 24 and 33](https://arxiv.org/pdf/quant-ph/0512023#page=7) studies joint detections with interference between two photons. Our channels are labeled and never interfere with each other. Each launch has a separate output, the delayed arm interferes only with its own undelayed copy. [Self-referenced hologram of a single photon beam, Fig. 2](https://arxiv.org/pdf/2006.02580#page=3), [Quantum](https://doi.org/10.22331/q-2021-08-03-516), uses a spatial reference made from the same beam. Our question is about recovering information from a boundary in time without an aligned time origin.
* These public papers, their references and selected later work cover component methods. No thorough forward citation index was accessible. No novelty inference from limited results. The comparison left here concerns the specific emptied pulse and a relative-time decision keeping every outcome.

## Comparison before the calculation

Use the [63J](fixed.md) balanced phase $\pi/2$, delay $T/3$ on channel A. Directly count B. Guess the low gap for first-port A if $t_A-t_B<\tau/2$ and for second-port A if the opposite. Include both tails and count failed pairs as random votes. Compare with a synchronized time origin, and with a bound from two shifted pure hypotheses for any invariant readout. Hold out delays $T/5,T/2,0.8T$. Break the relative timing by $0.2T$, set phase to zero, change common origin, and try 75% efficiency per independent channel. Check conditional-on-gap fractions by two methods, analytic reduction and integrating the joint densities to $10^{-8}$, and refine the timing discretization separately. Require invariance under changing common origin. No claim of optimizing this rule.

Predeclare 10,000 independent pair trials per gap, both the primary rule and the zero-phase control. Absolute bias at most 0.01 including broken pairs. Reject the specified comparison if any of four predicted success fractions misses by more than 0.035. One launch here needs two probes with known relative timing, or disjoint, calibrated launch slots and the restored device.

## Search log

~~~text
site:arxiv.org discrimination pure quantum states collective group symmetry reference frames invariant measurement multiple copies shift time translations quantum Chernoff no common time
site:arxiv.org distinguish two pulses spectral phase absolute time reference two copies total energy invariant measurements no external clock discrimination frequency photon
site:arxiv.org continuous noncompact group quantum reference frames twirling time translation decomposition invariant measurements
site:arxiv.org quantum time energy coherence single photons temporal wave function phase reconstruction without external clock two copies time delays
site:arxiv.org phase retrieval orbit recovery translation unknown two copies autocorrelation bispectrum equal spectra ambiguities moments power phase
site:arxiv.org time translation superselection rules asymptotic discrimination of quantum states optimal error rates covariant multi copies time parameter
site:arxiv.org group symmetric hypothesis testing pure states U(1) invariant copies error Chernoff quantum reference frame 2026
site:arxiv.org Hiai Mosonyi Hayashi "hypothesis testing with group symmetry" pure states Chernoff counterexamples symmetry 2025 2026
quantum state orbit reconstruction translation invariant pure n copies second moments abelian phase retrieval trispectrum compact support entire bispectrum
site:arxiv.org spectral phase reconstruction two copies photon interferometry self referencing time difference measurement arbitrary quantum state spectral shear
site:arxiv.org closure phase recovery fourth-order correlations translation invariant compact support autocorrelation uniqueness optical interferometry trispectrum
site:arxiv.org pulse reconstruction self referencing FROG compact signals interferometric autocorrelation uniqueness ambiguity SHG time delay carrier phase
site:arxiv.org Hiai symmetry quantum hypothesis testing invariant measurements group pure state asymmetry 2026 reference frames error exponent Chernoff
site:arxiv.org invariant distinguishing pure quantum states time translation clock coherence non compact total energy measurement distinguishability
site:arxiv.org time difference two photons without external clock spectral phase linear optics quantum interference distinguish phase retrieval chronocyclic
site:arxiv.org self referenced photon wavefunction tomography independent copies time resolved unbalanced interferometer temporal phase spectral amplitude single photon
~~~

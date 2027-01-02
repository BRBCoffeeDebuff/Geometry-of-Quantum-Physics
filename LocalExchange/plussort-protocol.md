# 92L · Can a filtered pulse take the place of a calibration photon?

2 January 2027 UTC · [Source 8a726072](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8a7260724a64250f69a052dfbe3a9c6be44b8117) · [Plan](../RESEARCH_PLAN.md)

## Filter first, choose a route last

Can an interferometer that passes only the plus output replace the calibrated single-photon supply of [92K](freshplus.md)? Keep every internal mode in the chosen subspace. Block the rest before choosing which of two output paths receives the transmitted field. Allow an arbitrary reader with prior quantum memory. Compare route accuracy to a separate, randomly interleaved attenuated click test of the entire input. Target the incoming probability $F$ of one photon in the accepted subspace and vacuum elsewhere. No upper number cutoff. Try no phase averaging, a random half turn or a finite uniform set of turns on the transmitted beam before routing.

## What already exists

* The equal-overlap geometry of pulse-position modulation is standard. See [Gaussian States and the Geometrically Uniform Symmetry, §F Eq. (48)](https://arxiv.org/pdf/1410.5282#page=17), [the earlier analysis](https://arxiv.org/abs/0911.2633) and [the square-root measurement](https://arxiv.org/abs/quant-ph/0005132). The binary optimum is ordinary Helstrom discrimination. Use existing results and distinguish position from [92F's relative sign](wholeturn.md).
* [Sekatski et al., Quantum 6, 875, §3.3](https://arxiv.org/pdf/2112.11370#page=5) and [92A](twocounters.md) screen the single sector with counters. [Verification of single-photon path entanglement, Fig. 6 and the visibility discussion](https://arxiv.org/pdf/2412.09190#page=5) treats interference and number contamination. Those are different observables from a guess of where a filtered field was sent. Related work on varying attenuation includes [arXiv:quant-ph/0607052](https://arxiv.org/abs/quant-ph/0607052).
* Search covered these accessible manuscripts and later optical discrimination, source estimation and channel position work. The open calculation here is the least whole-input monitor cost at fixed routed success and fixed desired single weight when the receiver can retain any memory. No precedence claim. A simpler comparison with a trusted bright-port counter should be retained.

## Comparison

Use the simulated source weights .005 vacuum, .994 one and .001 two with identical photons in one fixed wave. Real path contrast .94 gives .97 throughput in the plus projection. Give the routed reader .98 per-photon efficiency and both gates dark probability $10^{-5}$. Guess fairly on empty and double gates. Use total monitor efficiency .10 and the same dark probability on its one gate. Predict both rates by ordinary quantum optics. A noiseless reader of exact classical amplitudes can read the route of any nonzero field. Include laser pulses with ordinary Poisson counting separately.

Choose four secret uniform rotations for the primary test and compare other choices as sensitivity studies. Two million launches per arm, .001 adverse probability allowances and two exact .0025 binomial tails, all missed logs wrong or counted as monitor hits. Reject $F\le .75$ only if a lower bound exceeds .75 or the resulting minimum monitor cost for that null exceeds the upper click limit. Risk .005 conditional on independent records and calibrated actions. Explicitly break coverage, concealment and filter alignment. Check direct matrices, extremal states and a distinct scalar search to $10^{-8}$, seed 92012. Require the wrong port and vacuum to be accounted for.

## Search log

~~~text
single photon path coherence witness multiphoton contamination single photon entanglement visibility beamsplitter threshold detectors no postselection single photon quantum state witness
quantum coherence projection witness binary phase shift keying vacuum nonvacuum fidelity lower bound arbitrary multiphoton correlated memory one photon path blocked port
single photon path coherence estimation interferometer untrusted detection attenuated threshold monitor lower bound target mode single photon fidelity noise unfavorable
single photon fidelity lower bound wanted mode multiplexed binary detector target mode unwanted modes PBS beam splitter threshold single photon projection coherence witness quantum optics without postselection
vacuum probability constraint prepare and measure discrimination pulse binary phase flip self testing energy bound vacuum Van Himbeeck
quantum single photon probability lower bound two attenuation settings threshold detector Klyshko click attenuator detector decoy thresholds detector photons Sekatski multimode
single photon fraction multiple attenuations click probabilities photon number statistics lower bound Bernoulli on off reconstruction detector decoy Moroder active attenuation
untrusted click detector vacuum dark counts calibration photon probability coherence vacuum response measurement lower bound single photon occupation mode
nonparametric estimation probability one photon threshold detectors two attenuations observable lower bound click probabilities single photon source characterisation on off counter decoy state visibility
single photon source characterization click statistics threshold detector several efficiencies lower bounds single photons Sekatski arbitrary modes
pulse position modulation PPM quantum discrimination vacuum overlap single photon arbitrary superposition vacuum phase randomized minimum energy discrimination Yuen Nair
quantum pulse position reading position finding bosonic channels ideal identity vacuum replacer minimum error transmitter arbitrary photon state quantum pulse position modulation optimal states
quantum pulse position modulation minimum-error success probability GUS symmetric overlap formula ideal pure state PPM SRM square-root measurement Cariolaro Pierobon
binary pulse position modulation coherent state Helstrom bound formula pulse position modulation non coherent vacuum phase reference discrimination
~~~

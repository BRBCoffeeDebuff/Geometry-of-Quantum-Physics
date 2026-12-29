# 37I · Comparing the input, the labels and the pads with one clock probe

29 December 2026 UTC · [Source ccdef15](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ccdef15b7fa81abacb13f6c45863a842db10351b) · [The optical ambiguity](outgoing.md)

## Proposed claim

With a phase-randomized product pulse of full support, can a single binary interference test using independent local phase settings compare each reported occupation and each pad's energy with its own incident occupation? Use the ordinary characteristic-function circuit. Is a pre-existing optical label test necessary? Count setting dimension and control requirements. Allow continuous pad spectra. Challenge a simpler version with common clock settings, a finite mesh and a fake controlled phase. Compare with independent calorimetry.

## Closest results

* [Dorner et al., experimental extraction steps i–v](https://arxiv.org/pdf/1301.7021#page=2) and [Mazzola et al., ancilla work characteristic function](https://arxiv.org/pdf/1301.7030#page=1) use phase controls to measure the distribution of energy changes. [Goold et al., Eq. 6 and Fig. 1](https://arxiv.org/pdf/1401.4088#page=2) give the trace formula and circuit for heat exchange with a reservoir. This is the underlying method, including for an open subsystem. It does not require an inverse of the unknown process. [Later heat exchange calculation](https://arxiv.org/pdf/1909.09560#page=2) uses a joint initial state diagonal in energies.
* [Ozawa, perfect correlations and precise measurement, pp. 28–29](https://arxiv.org/pdf/quant-ph/0501081#page=28) relates accuracy on inputs to perfect correlations and distinguishes equality of marginal distributions on one state. [Rodeo algorithm, single-cycle squared cosine on p. 2](https://arxiv.org/pdf/2009.04092#page=2) uses random times to separate energy levels. [Quantum symmetry testing, acceptance probability p. 7](https://arxiv.org/pdf/2105.12758#page=7) uses controlled group operations. Characteristic functions, their uniform averages, nonnegative loss and the full-support argument are prior tools.
* The narrower combination to check uses a **classical report** as a phase correction in the same shot, independent controls for the pad and input, a single faithful diagonal probe, and a tolerance statement for the actual joint pad and label effects on superpositions. Searches across fluctuation relations, measurement precision, symmetry verification, randomized energy filtering and feedback found the components. This does not establish priority. Locations refer to preprints. Some related leads were accessible only as abstracts or indexed extracts.

## Preregistered comparison

1. Two matched modes, independent Poisson means .5, candidate action and frequency fixed externally. One spectator qubit compares controlled input phase shifts with controlled local pad shifts plus a recording-dependent phase on that qubit. Choose independent angles for each input and pad uniformly in $[-\pi,\pi]$. Use the same instrument regardless of clock settings. Retain missing reports as failures. Main observable is the probability of the minus result or failure.
2. Ideal capture versus swapped pads with correct labels is the sole primary comparison. Use midpoint, independent launches, .005 probability bias and .01 one-sided error. Price a variant with 1% swapped operation separately as an illustration. Check wrong labels alone, both swapped, unmonitored diversion, correct total, a continuous fraction, a shift by a whole alias period, an extra store paid from a battery and dephasing. Hold out unequal means .25 and .75. Compare independent occupation sums, a Poisson analytic result and explicit ancilla evolution with discrete quadrature or random phases. Use absolute $10^{-9}$ at refined cutoff on deterministic identities, independent sample comparisons with simultaneous Hoeffding margins, seed 3709.
3. Quantify error for pad tolerance .25 of a proposed energy step and a wrong label in the one-excitation input sector including coherent 70/30 superpositions. Challenge the guarantee with measurement-basis rotation. Determine how clock precision, angular range, apparatus feedback and a delay mesh affect the interpretation. Test the grid explicitly before treating the continuous-angle comparison as an experiment. No direct pad energy measurement may be smuggled into the clock signal. Explicitly count independent assumptions about the generator and control cost.

## Search ledger

~~~text
n9173  interferometric quantum work measurement joint characteristic function initial and final Hamiltonians energy change open channels two point energy measurement Ramsey ancilla Talkner Dorner Mazzola
n9174  full counting statistics quantum heat exchange joint characteristic function local work channel instrument feedback outcomes multiple batteries Ramsey distribution
n9175  verification energy conservation quantum channel test symmetry intertwining covariance controlled unitary swap energy preserving isometry characteristic function
n9176  random time evolution energy eigenvalue projection filtering quantum rodeo spectroscopy variance phase estimation Gaussian random Hamiltonian simulation eigenstate verification arbitrary spectrum
n9177  certify average measurement error QND characteristic function energy transfer readout work quantum measurement single interferometer energy conservation
n9178  site:arxiv.org Dorner extracting work statistics quantum interferometry controlled initial final Hamiltonian Ramsey Mazzola
n9179  site:arxiv.org work characteristic function non unitary channel ancilla Ramsey interferometry arbitrary quantum processes measurements
n9180  site:arxiv.org 'heat exchange' Ramsey interferometer heat statistics ancilla counting quantum multiple reservoirs characteristic function
n9181  site:arxiv.org verifying symmetry transformations channels covariance intertwining isometry conservation quantum computing controlled test
n9182  site:arxiv.org rodeo algorithm Gaussian random time energy resolution eigenvalue projection error
n9183  site:arxiv.org measuring characteristic function quantum work open dynamics ancilla controlled quantum channels trace preserving heat Goold Modi Paternostro
n9184  site:arxiv.org Ramsey process work measurement channel with feedback classical register quantum measurement outcomes controlled energy distribution interferometric
n9185  site:arxiv.org measurement accuracy quantum nondemolition detector symmetry certification input and output random phase verification conserved observable isometry
n9186  site:arxiv.org radiation work fluctuations quantum calorimetry absorption interferometer distinguish energy transfer characteristic function controlled unitaries
n9187  site:arxiv.org quantum measurement detector noise operator RMS Ozawa precision joint distribution input output noiseless measurement perfect correlation observable
~~~

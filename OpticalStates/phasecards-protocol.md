# 48Y · Which complete count tables can be simulated by assigning angles to marks?

30 December 2026 UTC · [Source 3f3d2b2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3f3d2b2189b45e1b0fc115838427319771cc0a2a) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis

Replace the [48X](nocap.md) spectral variables by a list of marks with correlated random angles. For a common phase scan $\phi$ allow independent routing conditional on the list, with probability $(1+\operatorname{Re}(u e^{i\phi}))/2$ at the plus output and complementary probability at the minus output. The complex tags have $|u|\le1$. A time record adds preassigned arrival slots, with distribution independent of the scanned phase. Permit arbitrary shared randomness and source-specific lists. The visibility setting may be known when setting up the model. The phase must be chosen independently. Compare all complete total laws of a two-path delay experiment with the laws that retain the arrivals. Seek a sharp visibility boundary over arbitrary occupations. Distinguish a representation from a microscopic origin of the marks.

## Prior results

* [Coincidence Fourier spectroscopy](https://doi.org/10.1364/OL.31.001130), [extended Wiener–Khinchin, Eqs. (46), (48)](https://doi.org/10.1364/OPTICA.5.000093) connect interference to joint spectra. [Time-bin photonics review](https://doi.org/10.1016/j.physrep.2026.06.005) and [Simon and Poizat](https://doi.org/10.1103/PhysRevLett.94.030502) cover time-bin entanglement. The doubled phase of a pair and frequency diagonal counting are known.
* [Classical super-resolution bound, Eq. (6)](https://doi.org/10.1103/PhysRevLett.104.123602) and [high-visibility counterexamples](https://doi.org/10.1364/OE.21.014056) show why the comparator must be fixed. [Equatorial measurement compatibility](https://arxiv.org/abs/1610.04540) concerns more general responses. The model under test requires **sinusoidal independent routing** given the marks. It imposes no independent source, Bell or quantum-state linearity premise. Search covers spectral interferometry, visibility and joint measurement, with selected full papers and incomplete citation coverage. No priority claim.

## Checks

Use a single occupied spatial input, matched passive interferometer, vacuum otherwise, all times and both outputs. For total counts compare several integer delays and phases against an independently computed joint spectral distribution. For fixed delay and full time records compare a noisy time-resolved positive construction against direct optical transfer. Try one photon, an incoherent pair, and a superposition of both photons early versus both late. Include higher occupations, lost events and an explicit failure if conditional independence is relaxed. Require probability and operator agreement within $10^{-8}$. For the pure pair with intrinsic visibility factor .90 and efficiency .90, propose a test using unconditional records, .001 absolute mean score bias per hypothesis and .01 worst risks. No coincidence postselection.

## Queries

~~~text
1 frequency resolved two photon interference joint spectral intensity indistinguishable entangled states non frequency resolving detector passive time delay networks classical frequency mixture correlated photons phases
2 site:arxiv.org time integrated photon counting statistics joint spectral intensity unbalanced Mach Zehnder frequency entanglement phase insensitive detector frequency diagonal classical mixture JSI
3 site:arxiv.org frequency dependent beam splitter photon counting quantum interference passive photons single spatial mode spectral density diagonal joint spectral intensities coincidence frequency integrating detection
4 site:arxiv.org multiphoton path interference NOON states classical limit coincidence second harmonic visibility temporal pulses independent photon phases two photon de Broglie resolution visibility 50
5 site:arxiv.org Fourier transform spectroscopy multiphoton interferometer joint spectral intensity quantum light NOON sum frequency two photons time integrated measurement frequency correlation classical mixture
6 site:arxiv.org classical independent photons maximum visibility two-photon de broglie interference path entangled bunched NOON 50% time-bin entanglement Franson interferometry time-resolved postselection
7 site:arxiv.org frequency-resolved two photon interference Mach-Zehnder single input port correlated photons spectral intensity coincidence depending on phase entanglement N photon
8 site:arxiv.org temporal quantum correlations tomography frequency bin time detector commuting phase measurements hidden variables spectral phase dephasing
9 site:arxiv.org visibility '50%' classical limit phase super-resolution two photons NOON visibility detection classical coherent state correlated light phase randomization coincidence Mach Zehnder
10 site:arxiv.org high visibility classically correlated phase superresolution 100% higher order interference classical visibilities classical intensity correlation visibility factor NOON signals
11 site:arxiv.org time-bin entanglement bunching time-bin NOON state single interferometer both photons same spatial mode central peak phase superposition experiment
12 site:arxiv.org classical frequency mixture joint spectral intensity linear optical circuit arbitrary photons spectrally insensitive interferometer passive linear time invariant
13 site:arxiv.org joint measurability equatorial qubit observables optimal visibility 2/pi cos phase covariant measurements incompatibility on circle 1/2 classical phase space
14 site:arxiv.org phase POVM coherent states equatorial qubit joint measurement smearing classical simulate sinusoidal postprocessing visibility noisy measurements phase observable
15 site:arxiv.org GHZ correlation function equatorial measurements thresholds local visibility 2^(1-n) classical bounds rotational correlations phase sinusoidal
16 site:arxiv.org deconvolution phase noise GHZ state classical hidden phases independent photon angles phase signatures positivity quasiprobability time bin interference
~~~

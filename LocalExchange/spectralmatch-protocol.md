# 75Z · Can three filtered preparations test an amount per spectral component?

1 January 2027 UTC · [Source 931f85d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/931f85d3a2699a88d06a6f58553ebafe6774c738) · [Plan](../RESEARCH_PLAN.md)

## Nearest prior results

[75Y](fractionalspread.md) rules out some claims about the nominal carrier. Now compare an actual marked deposit Q to a specified action a times the incident spectral frequency. Try to certify the relation with bounded scores and three versions of a broadband waveform at randomly varied delays. Keep all failed preparations, allow state-dependent losses and coherent cross-frequency detection, and avoid assuming stationarity. Separate the ideal and finite conclusions.

* [Busch, Lahti and Werner, RMP](https://doi.org/10.1103/RevModPhys.86.1261), [Eq. (40) and discussion](https://arxiv.org/pdf/1312.4393#page=13) explain Ozawa's three-state method and why its zero for a single input is insufficient. [Ozawa, npj Quantum Information](https://doi.org/10.1038/s41534-018-0113-z), [Theorem 3](https://arxiv.org/pdf/1806.03780#page=9), treats complete errors on a unitary orbit. These are the closest results. We use physical time delays on the input, a bounded increasing or decreasing function of the observables, and an unnormalized successful subchannel with arbitrary failures. The candidate is an adaptation, with no priority claimed.
* [Hegerfeldt, Theorem 2, Eq. (14)](https://arxiv.org/pdf/quant-ph/9809030#page=6), Annalen der Physik 7 (1998), gives the semibounded-generator uniqueness step. A short interval cannot be assumed well conditioned. [Batenkov et al., Theorem 3.2](https://arxiv.org/pdf/1809.00658), preprint version, studies small singular values of partial Fourier matrices with clustered nodes. [64W](paymentclock.md) assumes a diagonal response and tests compatibility with a clock. [75X](localcopy.md) provides a way to measure thermal weights if the full local store is accessible.
* Searched quantum measurement error, detector tomography, energy-resolving detectors, spectroscopy, frequency filters, time-limited uniqueness, eigenvalue conditioning and later references. Public sources with incomplete coverage. Conventional quantum mechanics computes the measurement probabilities directly. The commuting spectral comparison reduces to a classical squared difference with the probability of a successful readout as weight.

## Prespecified design

Take a trial action and inverse temperature both one in fixed units. Test amplitudes 1, $X=e^{-\Omega}$ and $1-X$ on an input with frequency operator $\Omega$. Keep the measured transmitted norm, including zero transmission. Compare a sharp diagonal response with differing efficiencies, a permutation, random complex contractions with extra hidden outputs, an empty receiver and a coherent response tailored to one undelayed input. Check actual filtered output probabilities against a squared vector norm within $10^{-9}$. Use both equally and unequally spaced lines, fixed and randomized delays and a cluster of near frequencies. Recover an exact finite-dimensional conditioning factor and check it by quadrature at several resolutions. Include a held-out missing input line and hidden polarization. Look for a failure of any dimension-free precision inference.

Prospective test uses frequencies .25 and 2.25, equal spectral intensities, a coherent mark in their equal superposition paying the energy whose exponential is the mean of the two target exponentials. Choose a delay uniformly over one beat period. Use three independent batches of $2^{17}$ launches, combined absolute bias .003, one-sided family risk .001 by bounded scores. Keep zero for every failure. Simulate 20,000 repeats, seed 75026. Other settings are exploratory. If the single-delay variant fails, retain it.

## Search log

~~~text
site:arxiv.org quantum rms noise operator error Ozawa three state method zero error locally uniform accuracy cyclic subspace
site:arxiv.org measuring spectral response filtered broadband single photon detector spectral response reconstruction photon energy frequency calibration correlation tomography
site:arxiv.org optimal transport martingale prescribed marginal variance perfect correlation positivity quantum POVM calibration frequency operator measure three state method error Ozawa Busch
site:arxiv.org spectrally resolved single photon detector tomography frequency bin measurement coherent detectors calibration quantum efficiency energy dependence
site:arxiv.org quantum measurement calibration noise distribution disturbance three state method Ozawa experimental zero noise RMS error counterexample
site:arxiv.org term energy quantum nondemolition QND verification fidelity eigenvalue measurements performance detector tomography repeated measurements accuracy
site:arxiv.org "spectral" "filter" energy resolving single photon detector calibration broadband flash conditional distribution two filters
correlation spectroscopy calibration detector energy response spectrum three filters moments variance measurement detector efficiency interpolation quantum signal
site:arxiv.org locally uniform Ozawa error experimental Inoue 2024 2025 root mean square accuracy measurement orbit completeness
site:arxiv.org semibounded generator zero probability interval positive observable Hegerfeldt theorem positive energy
site:arxiv.org quantum measurement RMS error Ozawa three state approach binned detection noise POVM locally uniform arbitrary accuracy maccone 2026
site:arxiv.org Hilbert inequality nonharmonic Fourier Ingham separated frequencies exact constants Montgomery Vaughan 2pi lower bound Riesz
site:arxiv.org time limited lower bound smallest singular value clustered Fourier frequencies Ingham Super resolution bound Batenkov
~~~

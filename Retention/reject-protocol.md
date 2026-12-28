# 31T · A prompt bound from rejected light alone

28 December 2026 UTC · [Source 49c189e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49c189e5096d66b7386dccf0d99f245d152f747f) · [Previous test](pairs.md)

## Smallest claim and prior work

At an initially empty stationary passive device with one input mode per tick, measure only the integrated energy fraction in a designated rejected output space by a fixed finite deadline, for arbitrary pulse trains up to the deadline. Bound prompt acceptance in a disjoint space for a single flash. Require causal passive realizability, an equality and a strict control with identical rejection readings. Separate the cost of reconstructing a matrix from the cost of checking one inequality.

* **The optimization is established mathematics.** Y. Arlinskii, [Integral Equations and Operator Theory, published](https://doi.org/10.1007/s00020-011-1903-2), [preprint](https://arxiv.org/pdf/1109.4020), Theorem 6.1 and especially Theorem 6.5 pp. 17–18 equate the finite minimum of input energy less truncated Schur output energy, first coefficient prescribed, to the product of defect factors. Theorem 6.17 p. 29 identifies the maximizing central completion and cites Foias–Frazho, *The commutant lifting approach to interpolation problems* (1990), ref. 33. The [subsequent CMV formulation](https://doi.org/10.1007/s11785-013-0317-3), [Eq. (5.1)](https://arxiv.org/pdf/1307.0402), parametrizes the free Schur tail. We will specialize to a scalar input, use only intensity measurements, give a direct polynomial proof if feasible and separate attaining the extremum from being forced to attain it.
* [Inverse scattering for discrete transmission-line models, SIAM Review](https://doi.org/10.1137/1029075), abstract, and [Skaar and Haakestad](https://arxiv.org/pdf/1207.7234), §1 discussion of the leading reflected wave and dispersion. Recovering actual physical layers typically uses structural constraints and a complex impulse response. [Choi et al., PRL 111, 243901](https://doi.org/10.1103/PhysRevLett.111.243901), [Fig. 1 and detection method](https://pmc.ncbi.nlm.nih.gov/articles/PMC4092257/), measure the coherent time-resolved reflection matrix for focusing at a selected time. Our output is an upper bound on another port, using energy integrated through a deadline. [31Q](early-proof.md) instead required a full frequency operation. [31S](pairs-proof.md) used two port settings and a spectral inequality.
* Search included follow-on operator work, discrete inverse scattering, gated optics and finite energy tests. Publisher access varied. Theorem numbers above use author text, some older references and forward citations were available only by indexing or abstract. No claim of priority for the optimization, realization or interference protocol.

## Predeclared comparison

1. Compare energy accounting for one flash, optimization over finite coherent pulse trains and the earliest actual acceptance from an independently propagated lossless scattering network. Recover the finite rejection form from energy readings only. Check whether those readings determine the entire timing law. Remove stationarity or the disjoint exit condition and identify which claim breaks. Include vacuum, complete rejection, delayed total rejection, incoherence, complex phases, orthogonal output echoes, inconsistent data and nearly singular data.
2. Primary two-slot example. Use scalar immediate and next rejected amplitudes $1/\sqrt2,1/(2\sqrt2)$, and a two-pulse probe with real amplitudes proportional to $(1,.5)$. Compare its phase reverse and a delay solely in the accepted port. Hold out a complex scalar network of depth five and a two-mode rejected space with nonparallel coefficients. Test energy and matrix identities at $10^{-9}$ and independent real-coordinate optimization at $10^{-6}$. Separate finite gate effects from numerical truncation and conditioning. Retain failed controls.
3. One prospective rejection test using a single flash and the fixed positive pair, one-sided corrections for missing light. Simulate the equality case and a switched device giving .33 prompt acceptance with unchanged pair reading. Use independent samples at 16,384 and 131,072 launches per cell, seeds 3120001–2, 99% simultaneous binomial ranges. Only the larger run decides. Lower the observed favorable rates by .010 each (.005 adverse calibration plus .005 sampling) before applying the fixed pulse bound. Demand false rejection below .01 under the declared null and miss below .05 for the specified alternative. No selection of pulse phase from test data. Compare classical pulse energies and single-photon records with the same observable.

## Search ledger

~~~text
n6413  shorted defect operator Toeplitz Schur parameters Arlinskii central solution prediction error finite Schur problem
n6414  Arlinskii Schur parameters Toeplitz matrices shorted operators product defect operators Schur conservative system output
n6415  Caratheodory Fejer vector Schur interpolation passive realization finite Toeplitz loss maximum entropy defect
n6416  maximum entropy transmission Schur complement defect matrix reflection coefficients finite samples inverse scattering acoustic layers lossless discrete time Schur
n6417  causal inverse scattering one sided reflection response earliest transmission layer peeling Schur parameters finite time optical networks
n6418  scattering discrete time impulse transmission first arrival reflection polynomial product inverse scattering optical pulse ladder causal Schur
n6419  early transmission from reflected short time pulse multiple reflection transfer inverse scattering minimum phase layer stripping waveguide time gating
n6420  Schur algorithm lossless cascade finite strips transmission reflection inverse scattering product reflection coefficients optical fiber Bragg gratings
n6421  Arlinski Schur parameters Toeplitz matrices Krein shorted operator 1109.4020 DOI corrections Theorem
n6422  Arlinskii Toeplitz Schur shorted operators finite general Schur sequence recent cites 2025 dissipative systems prediction theory
n6423  lossless scattering embedding passive transmission product Schur parameters spectral factor zero delay transmission defect Schur complement finite samples
n6424  inverse scattering discrete layers Schur algorithm optical transmission lattice filter reflection energy Bruckstein Kailath layer peeling pdf
n6425  photonic time gated reflection operator maximal transmission eigenchannels time resolved energy transmission matrix ultrashort pulse early arrival upper bound
n6426  schur interpolation shorted finite defect operator time-limited reflection data sharp bound earliest transmitted signal
n6427  shorted Schur inverse scattering time resolved reflection only intensity interferometry optimal transmission waveform partial reflection matrix reflectance through scattering
n6428  complementary functions Schur parameter entropy finite product optimal factor Darlington defect first impulse all-pass passive Schur synthesis
n6429  Arlinskii Schur parameters Toeplitz matrices shorted operators DOI 2012 complex analysis operator theory erratum Schur 6.5 defect
n6430  Arlinski Schur problem block operator CMV matrices doi 2014 finite Schur parameters central solution DOI 10
n6431  passive network inverse scattering Schur algorithm Toeplitz maximum entropy central solution polynomial denominator scalar input finite Schur elementary proof shift identity
n6432  measurement of time resolved reflection matrix for enhancing light energy delivery wave packet temporal focus reflected light optical light delivery Choi 2018 paper DOI
n6433  minimal entropy Schur interpolation maximum determinant analytic matrix polynomial denominator normalized central solution inverse Toeplitz prediction Gohberg Krein 2025
n6434  Schur interpolation Verblunsky coefficients Toeplitz shorted operator Arlinski 2024 central solution prediction error reference
~~~

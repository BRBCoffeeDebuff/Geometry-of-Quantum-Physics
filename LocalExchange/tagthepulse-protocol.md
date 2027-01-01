# 81Y · Can a secret splitter angle expose a meter that pays the previous pulse?

1 January 2027 UTC · [Source 36c24223](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/36c24223b5d2b7cf528aea168511271c99909462) · [Plan](../RESEARCH_PLAN.md)

## Literature and surviving question

Fixed $n$, vacuum at second input, lossless optical splitter, fresh uniform left fraction and independent private phase scramble. Use just the fractions and final left readings to estimate the realized mean squared discrepancy from incoming number in a dephased experiment. Allow a single joint response to the whole incident record. No presumed correct mean, stationarity, per-pulse independence of the meter, inventory, or access to the route.

* The operator identity is old. [Bodmann, Leschke and Warzel, Eq. (4) and Table I, p. 3](https://arxiv.org/pdf/math-ph/9811016#page=3), [published](https://doi.org/10.1063/1.532714), give the contravariant spin symbol for $J_3$. With $j=n/2$ and $K=j+J_3$ it gives $(n+2)p-1$ directly. Their table includes quadratic symbols. We should expect any one-pulse second moment reconstruction to be an application.
* [Lundeen et al., Eqs. (3)–(4)](https://arxiv.org/pdf/0807.2444#page=2), [published](https://doi.org/10.1038/nphys1133), recover phase-insensitive response via known probe mixtures. Their coherent probes have Poisson weights. Here we use a finite binomial mixture and test one error without estimating the detector matrix.
* [Ozawa, condition II, p. 3](https://arxiv.org/pdf/1806.03780#page=3), [published](https://doi.org/10.1038/s41534-018-0113-z), distinguishes classical joint error from general quantum measurement error. The reference count here is a preparation label after dephasing, equivalently an unread number measurement in this ensemble. No claim about simultaneous unmeasured properties in arbitrary coherent experiments.
* Recent related verification, [Wang and Hayashi, Eq. (21) and Appendix G](https://arxiv.org/pdf/2606.21355), 2026 preprint, relates verification scores to measurement fidelity and explicitly tracks round independence in repeated tests. Here the goal is the risk of the realized record. For concentration use [Hoeffding, Theorem 2](https://doi.org/10.1080/01621459.1963.10500830) conditional on the prepared labels and complete readings.

Search included previous entries, spin symbols, direct detector characterization, later verification work and noisy-label methods. Located the exact linear symbol. Did not locate the full combination of a pulse-delay control, conditional finite-record guarantee and a private splitter test. Accessible texts and indexed references only. No priority inference.

## Before running

Attempt a quadratic score from the linear symbol and its conditional variance under a beta distribution. Require exact zero bias separately at every hidden count and representative continuous reading. Compare with direct propagation of complex amplitudes and an independent quadrature, tolerance $10^{-10}$. Train at five units, hold out one, two, eight and thirteen. Test finite nodes, deliberate undersampling and omission of the random phase.

Primary check at five units uses 50,000 launches, one two-sided 99% interval for mean squared error in optical units squared. Count all records. A lower limit above 0.5 rejects an error budget of 0.5. Predict margins against a one-launch delay, the two-draw program in [81V](recount.md) and an exact meter. Use a setting leak as a deliberately invalid control. Run repeated seeded coverage checks separately and retain discrepancies. Assess whether a few sharp number preparations would be simpler if available.

## Search log

~~~text
site:arxiv.org spin coherent states contravariant symbol spin Jz upper symbol j+1 Lieb coherent states integrals resolutions operators
site:arxiv.org detector tomography spin coherent probes angular momentum operator moments POVM spin coherent states quantum benchmark optimal direction estimation n+2
site:arxiv.org randomized detector tomography quantum measurement benchmarking average fidelity state preparation Haar probes noise observables directly fidelity estimation POVM
site:arxiv.org average-case measurement fidelity detector POVM classical shadows detector estimation quantum detector independent probes randomized
site:arxiv.org "mean square" quantum measurement error Ozawa calibration noise operator commuting input state weak values three state method randomized input detector error
site:arxiv.org randomized access finite probabilities detector error measurement preparation randomized probe trusted POVM measurement testing verification eigenstate projective
site:arxiv.org binomial beta posterior mean "spin coherent" state estimation n qubits Massar Popescu n+2 Haar coherent states sum estimator
site:arxiv.org photons beam splitter detector tomography phase randomized detector number resolving decoy states linear combination randomized intensities finite number probes efficiency
site:arxiv.org sequential non iid test quantum measurements independent probes devices memory Hoeffding Azuma estimator randomized tests optical
site:arxiv.org "classical shadows" "spin coherent" large spins SU(2) shadows reconstruction inverse channel angular moment
site:arxiv.org photon number detectors calibration "mean square error" quantum detectors tomography number resolving benchmark binomial detector process
"coherent states" "j+1" "upper symbol" spin Berezin Lieb lower bound partition function coherent spin Hamiltonian
site:arxiv.org "spin coherent states" "upper symbol" spin operator Lieb spin classical limit 2023 2024
site:arxiv.org "quantum detector tomography" Lundeen photon number diagonal operators data patterns coherent states
site:arxiv.org "data patterns" detector calibration tomography expectation values any observable probe state preparation detectors
site:arxiv.org "measurement fidelity" projective measurement POVM average state fidelity randomized detector measurement benchmarking noisy quantum detectors
site:arxiv.org "measurement error" "state" root mean square commuting observables Ozawa calibration distributions quantum measurements
site:arxiv.org "direct" "detector tomography" quantum measurement projectors direct characterization POVM matrix elements probe states 2025 2026
site:arxiv.org "Lieb" classical limit quantum spin systems upper symbols SU(2) expectation lower symbols spin Jx Jz j+1
site:arxiv.org "detector tomography" "memory effects" photons multi-time correlated model detector calibration randomized photon number statistics
site:arxiv.org "weak supervision" independent label corruption unbiased estimator squared error noisy labels regression known transition matrix
site:arxiv.org "spin coherent" "contravariant" Table operator J3 symbols coherent states Klauder spin path integral
site:arxiv.org "measurement error" "beta-binomial" quadratic loss unbiased estimators binomial inverse problem beta distributions
site:arxiv.org randomized detector calibration private probes "memory" detector tomography non iid measurement estimation sequential hidden variables concentration bound
site:arxiv.org Chernoff Hoeffding independent bounded random variables tail probability mean concentration conditional inequalities
~~~

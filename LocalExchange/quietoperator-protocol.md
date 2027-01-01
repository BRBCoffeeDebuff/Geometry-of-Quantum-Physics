# 71X · Does the three-setting square survive a coherent quantum input?

1 January 2027 UTC · [Source 78a4e7a2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/78a4e7a22d0e2ad6c925cc66a18b5f92cfb4b10a) · [Plan](../RESEARCH_PLAN.md)

## Claim and overlap

For [71W](subsets.md), keep the unconditional score on every attempted launch. Move to one common quantum state after loss, a trusted conditional filter and an arbitrary fixed positive operator valued measure for energy. Determine when that score is a nonnegative square and whether zero certifies the correct effects. Seek a two-level counterexample and test phase randomization.

* [Mičuda et al., Fig. 1(a) and adjoining paragraph](https://arxiv.org/pdf/1206.2852#page=1), [PRL 109 (2012)](https://doi.org/10.1103/PhysRevLett.109.180503), give the no-click operator $\nu^{\hat n}$ from monitored loss. [Coherence after noiseless attenuation, introduction](https://arxiv.org/pdf/2107.04582#page=1), [PRA (2022)](https://doi.org/10.1103/PhysRevA.105.013704), examines the preserved coherence. A monitored attenuator and ordinary unobserved loss have different actions.
* [Busch, Lahti and Werner, (36)–(39)](https://arxiv.org/pdf/1312.4393#page=11), [RMP 86 (2014)](https://doi.org/10.1103/RevModPhys.86.1261), give the intrinsic noise plus squared bias expression, the real cross term, and calibration on eigenstates. [Ozawa, (20) and Theorem 3](https://arxiv.org/pdf/1806.03780), [npj Quantum Information (2019)](https://doi.org/10.1038/s41534-018-0113-z), treats the incompleteness of the noise-operator error and a locally uniform replacement. [Danner et al.](https://doi.org/10.1038/s41534-021-00437-8) tested completeness with neutron optics in 2021. The latter was checked at abstract level. None of these general error concepts is claimed here.
* We screen the particular replacement of an error cross term by a **quiet probability times a conditional reading**, including an explicit false zero of that score with strictly positive ordinary noise. Searches included sequential products, detector tomography and dephasing. The literature check cannot establish originality.

## Comparison fixed before calculation

Use dimensionless target readings $a=e^{-sE}$ with $s>0$ fixed and conditional **amplitudes** $\sqrt a$ and $a$ in the two attenuated settings. Ideal veto, no dark counts, all unused inputs vacuum. Compare the operator expression with direct path amplitudes into a measurement dilation, at tolerance $10^{-10}$. Test a perfect meter, a rotated sharp meter on equal coherent components, its stationary mixture, missing input support, degenerate energies, unsharp response and a held-out two-color, fixed-number probe. Compare number phase averaging with relative delay. Check 4 and 32 equally spaced delay phases on a commensurate test.

Primary failure of unrestricted positivity. Use target $(1,.25)$, equal positive amplitudes, rotation with $\tan\theta=-1/6$ on the meter eigenvectors, and the 71W scoring rule. Reject nonnegativity below mean −0.0019 in 2,000,000 independent trials, under absolute score bias at most .0003. Require false rejection risk below .001. Check power separately. Calibrate state, phase, routing, effective filter including success probabilities and detector effects on separate probes. Compare simulated means with direct predictions at 20,000 and 2,000,000 trials to five standard errors plus $10^{-10}$, seed 71024. Other cases are diagnostic. An operator counterexample suffices to disprove a theorem without a physical run.

## Search log

~~~text
quantum detector calibration conditional optical filters no click measurement squared error exponential calorimeter POVM noiseless attenuation Ozawa
"noiseless attenuation" coherence no click heralded attenuator Kraus operator loss optical beam splitter experiment single photon
Ozawa measurement noise operator sound complete commutation state experimental root mean square error three state method 2019 2025
quantum measurement error calibration Busch Heinonen Lahti Werner Ozawa error commuting POVM measurement noise joint distribution
measurement errors imaginary time filtering sandwich vs Jordan product weak measurement skew information double commutator Leggett Garg probabilities energy measurement
quantum calorimetry energy measurement verification trusted thermal probes detector tomography photon number resolving phase insensitive 2025
time translation twirling global phase dephasing energy degeneracy quantum reference frame group averaging optical states
"soundness and completeness" "Ozawa" experimental test quantum rms errors three-state method neutron locally uniform 2021
"noiseless attenuation" "measurement" 2025 thermal quantum state verification filter beam splitter photon detection
sandwich sequential product sqrt effect quantum Jordan product Lüders effect double commutator positivity measurement sequential probability
quantum energy detector calibration error "noiseless attenuation" measurement error unsharp POVM cross term exponential
Ozawa measurement error mixed states disturbance theorem Naimark noise 2004 quantum measurement operator moments
time averaging dephasing projection energy basis equilibration eigenstate degeneracy pinching Reimann
~~~

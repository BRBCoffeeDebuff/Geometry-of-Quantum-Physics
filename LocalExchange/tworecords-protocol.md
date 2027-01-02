# 88R · Can two records expose a shared threshold without observing it?

2 January 2027 UTC · [Source abf0fc68](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/abf0fc6877d747836d56418d7e1551ed4b8ab9cf) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparison set first

Use one local apparatus and two independent, freshly heralded one-photon path qubits. On a private choice prepare either independent superpositions with gains $p,q$ and independent random signs, or independent basis states with the same respective path probabilities. Do not tell the apparatus which procedure was used. Record every detector pattern in each gate. Test the difference, basis minus superposition, in the fraction of scheduled trials with opposite isolated clicks. This gives a check with no observation of the share from [88Q](hiddenbudget.md).

Standard quantum mechanics predicts identical statistics if the two joint density operators, including all accessible side systems, are equal. A classical receiver acting on the same randomized basis labels also predicts equality. A classical amplitude sensor with exact access to premeasurement intensities need not. Test a **new** extension of the binary race using a common uniform threshold with probability $r$, otherwise independent thresholds. Each input is compared to its own pure-launch gain. Compare full pattern probabilities and include missed and multiple clicks. A positive signal requires ruling out preparation leakage. No physical evidence currently establishes reuse of a share.

## Literature screen

* [Simon, Bužek and Gisin, Phys. Rev. Lett. 87, 170405 (2001), Eqs. (1)–(3)](https://arxiv.org/pdf/quant-ph/0102125#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.87.170405), treat different decompositions and no signalling, drawing on remote preparation. Equal joint states having identical consequences is known. [Tolar and Hájíček](https://doi.org/10.1016/j.physleta.2005.12.064), [closing discussion of fluctuations](https://arxiv.org/pdf/quant-ph/0309158#page=9), illustrate why equality of single-particle states alone is insufficient for ensembles.
* [Schmid, Spekkens and Wolfe, Phys. Rev. A 97, 062103 (2018)](https://doi.org/10.1103/PhysRevA.97.062103), [§II, operational equivalences](https://arxiv.org/pdf/1710.08434#page=2), study the consequences of specified operational equivalences. This is a check of equality itself for two preparations, without attributing noncontextuality to a hidden theory.
* [Ozawa, Theorem 1](https://arxiv.org/pdf/1911.10893#page=3), [Scientific Reports](https://doi.org/10.1038/s41598-024-65927-z), proves agreement of observers measuring the same sharp observable of the same system under probability reproducibility. Here there are two independently prepared systems. [Bit-flip averaging, Fig. 1](https://arxiv.org/pdf/2106.05800#page=2), [Science Advances](https://doi.org/10.1126/sciadv.abi8009), models correlated readout. We do not invert a response matrix. The upper Fréchet bound for two indicators and the binary selector are prior material.
* [86X](keeptheresidual.md) treated a sequence of operations on one retained wave. The present proposal targets common randomness on two independent launches. Searched later work on readout errors, equivalent preparations, common thresholds and independent sources. Selected public texts only. No claim of priority.

## Prespecified checks

Primary case $p=q=.7$, $r=.10$ versus $r=0$, efficiency .72 on each photon, independent dark probability .0001 per port per window. Hold out unequal gains, balance, a pure endpoint, full reuse and zero transmission. Include a shared sign, an extra photon and a visible setting label as broken controls. Compare a direct density-matrix calculation against independent basis probabilities and a non-product receiver to $10^{-11}$. Compare the hidden-threshold formula with explicit trajectory draws, seeded, using six binomial standard errors plus $10^{-5}$. Keep every record. Declare a conservative test for one preselected contrast with an explicit allowance for characterized imperfections.

## Search log

~~~text
site:arxiv.org operational equivalence mixtures prepare and measure witness preparation contextuality same mixed state hidden probability two independent preparations shared classical randomness detector correlations
site:arxiv.org measurement device independent random number generator source trusted prepare two measurement devices correlated hidden shared randomness guessing auxiliary randomness same mixed state different ensembles
site:arxiv.org joint POVM approximate sharp observables measurement compatibility error calibration basis test two qubit local marginals correlated devices disagreement
site:arxiv.org quantum mechanical measurements uncorrelated independent sources shared random threshold Born rule correlated outcomes shared hidden variables outcome calibration two detectors
site:arxiv.org state preparation detector tomography quantum correlated errors crosstalk computational basis calibration dephasing pair readout matrix twirling bit flip mitigation
site:arxiv.org remote state preparation no signaling indistinguishable ensembles same density matrix nonlinear dynamics Gisin Simon Buzek 2026
site:arxiv.org two observers agreement Ozawa intersubjectivity quantum measurements same observable different input copies calibration
site:arxiv.org identical mixed states different decompositions measurement distinguish independently randomized preparations same density operators random phase common randomness quantum correlations photons
site:arxiv.org Bell locality independent prepared sources calibrated detector product basis shared noise prepare measure correlations bilocality dimension witness
site:arxiv.org identical density matrices distinguishable different decompositions ensemble independence shared randomness Fratini Hayashi "ensembles" mixed state improper mixing variance statistics
site:arxiv.org correlated quantum randomness detectors joint device use calibrated readout superposition private dephasing product probes tomography coherence of readout errors phase twirl
site:arxiv.org "operational equivalence" convex mixtures witness randomized correlation two preparation noncontextual 2026 Pusey photon preparation
site:arxiv.org two quantum independent qubit devices same random source common random variable "threshold" hidden common randomness outcomes measurement two photon polarization Born rule correlations
site:arxiv.org common uniform threshold maximal coupling comonotone Bernoulli Fréchet upper bound copula identical threshold common shock model
site:arxiv.org "bit-flip averaging" measurement errors twirling phase qubit superposition readout mitigation 2025 coherence confusion matrix 2026
site:arxiv.org experimental test "preparation" "no-signalling" equivalent mixed state ensembles Gisin nonlinear quantum mechanics two photons measurements
site:arxiv.org matching two copies measurement using correlated randomness independent outcome tests same preparation independent mixed states product ensembles physical distinction
"Fratini" "ensembles" different density matrices "statistical" comment distinguishable qubits de Faria improper preparation exact counts
site:arxiv.org indistinguishability "same density matrix" different ensembles statistical mixture discrimination experiment polarization photons equivalent ensembles no-signalling
site:arxiv.org detector tomography "coherent measurement errors" model correction Pauli Z twirling measurement qubit readout dephasing measurement twirling
site:arxiv.org "preparation noncontextuality" experimentally secondary preparations mixtures equal mixtures two decompositions Mazurek Spekkens
site:arxiv.org "same density" "different decompositions" quantum no signalling violation Gisin nonlinear distinguish ensembles 2025 2026
site:arxiv.org nonlocal correlation distinguish same density matrices ensemble multiqubit probabilities correlated hidden variable Born rule nonlinear expectation Gisin measurement records
~~~

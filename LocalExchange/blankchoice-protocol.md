# 77J · Can an unknown drifting detector test two-port sharing with a single bit?

1 January 2027 UTC · [Source 8c6ccea8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8c6ccea80d3e31d761a16a09a70de7c052ddd66f) · [Plan](../RESEARCH_PLAN.md)

## Question and scope

[77I](singlemeter.md) demands an accurate response curve. Add a blank input to the two individual and summed readings. Use two fresh independent switches. Can the report tell us whether one switch was open or both switches were in the same state? Test whether the answer is exactly a fair coin when at most one deposit exists, even with drift, different channel sensitivities, arbitrary detector memory and a response curve we cannot invert. Identify which failures of isolation or quantum interference mimic a split. Try to characterize the choice of settings.

## Closest precedents

* [Nonlinearity of Photodetectors, Eqs. (7)–(8) and Fig. 3](https://arxiv.org/pdf/1311.1629#page=3), [RSI](https://doi.org/10.1063/1.4879820), uses beam addition to test nonlinearity. That physical contrast is established. We reverse the question under a specified isolation premise. [77I screen](singlemeter-protocol.md) compares earlier one-detector antibunching work. [Note 74U](shutter.md) changes the signal at stations with separate readers.
* [Joint multipartite photon statistics by on/off detection, Eqs. (1)–(4)](https://arxiv.org/pdf/quant-ph/0606201#page=1), [Optics Letters](https://doi.org/10.1364/OL.31.003508), gives the relevant on/off identities. [Vacuum probabilities](https://arxiv.org/abs/2107.09380), [NJP](https://doi.org/10.1088/1367-2630/ac0b03), concern a different non-Gaussianity criterion. [Grangier et al.](https://doi.org/10.1209/0295-5075/1/4/004) directly compare singles and coincidences. The detector model matters.
* [Elkouss and Wehner, Eqs. (14), (20) and §IV.B on imperfect randomness](https://arxiv.org/pdf/1510.07233#page=8), [npj Quantum Information](https://doi.org/10.1038/npjqi.2016.26). Win/loss conditioning and binomial tails with memory are known. There is no Bell inference here. Indexed and open sources only. No priority assertion.

## Fixed test

Use one registered choice of 2,000 scheduled attempts. Two independent fair settings after storage, blind detector and analysis until a binary guess is fixed on every trial. Predict odd parity on any click and even otherwise, including a specified no-response fallback. Keep every trial. Target one-sided sampling risk .001 and independent joint calibration risk .001. Allow at most .004 conditional win probability bias from switching, leakage, detector and source imperfections, on top of an independently bounded .01 conditional probability of multiphoton contamination in the single-excitation comparator. Evaluate the null under arbitrary response. For a power calculation assume a specified controlled analog response with probability of silence $(1-d)e^{-10t}$ for admitted fraction $t$ and $0\le d\le.01$. Use the same 70/30 duration 32 lower bound as in 77I. Seek .95 power. Compare a genuine optical experiment using orthogonal modes with matched gain, known coherent pulses and with a single excitation. Distinguish the specified source preparations. Include dead time, missed launches, dark events, incomplete transfer and control of relative phase.

Try a leaky switch, shared setting information and erasure of path information. Check conventional number probabilities with independent number enumeration versus closed form to $10^{-8}$, vary cutoff and randomized trials separately, and simulate a history dependent detector. Seed 77010. Treat other variants as diagnostic.

## Search log

~~~text
photon coincidence from singles probability inclusion exclusion both blocked one detector no click threshold optical two arms randomized input reconstruction Hanbury Brown Twiss
single-detector measurement coincidence probability blocking arms transmission probability singles minus combined intensity threshold no click reconstruction two mode photon statistics Zambra
site:arxiv.org joint photon number reconstruction on-off detectors pairs no click probabilities joint statistics dark count losses optical multiplexing
site:arxiv.org Sorkin second order interference detector nonlinearity inclusion exclusion four paths open blocked intensities saturation classical light dark counts
site:arxiv.org single detector multiplexing photon antibunching coincidence probabilities optical shutter delay one detector temporal spatial
site:arxiv.org quantum non Gaussian witnesses click detectors vacuum probability both arms single detector variable attenuation Filip Jezek
site:arxiv.org adaptive randomized tests prediction accuracy fair coin martingale sharp null assignment testing classification unblinding
site:arxiv.org quantum loophole free binomial test local realism temporal memory arbitrary non iid prediction success CHSH Elkouss Wehner martingale
site:arxiv.org "Nearly optimal P-values" Elkouss theorem win lose Bell inequalities
site:arxiv.org nonlinear detector higher order multipath interference Sorkin correction nonlinearities photon detector dead time equation
single threshold detector "coincidence" "inclusion-exclusion" no-click probabilities two modes global on-off Bell quantum optics
site:arxiv.org coincidence signal single bucket detector camera total intensity two shutters intensity correlation dead time two photon absorption
site:arxiv.org quantum optical two path on off detector click matrix inclusion exclusion singles lower bounds photon quantum probabilities state nonclassicality
flux addition method detector nonlinearity two sources four combinations detector counts dead time indivisible photons superposition flux optical nonlinearity Kauten
site:arxiv.org measurement photon detector nonlinearity photon flux addition two beams count rates Kauten Hloušek
site:arxiv.org one click detector nonlinear response two beams antibunching single photon sub Poissonian temporal photon statistics Klyshko
site:arxiv.org "Nonlinearity" "two beams" single photon detectors absolute detector characterization flux addition method
~~~

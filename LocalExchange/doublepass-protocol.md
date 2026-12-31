# 64G · Can a random continuous wave supply every measured output energy at two settings?

31 December 2026 UTC · [Source 41f14f7e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/41f14f7e66cca1f402714ed5ea84a5e6d963b0e1) · [Plan](../RESEARCH_PLAN.md)

## Aim and closest results

After [64F](hardcap.md) allow **arbitrary** incident pulse fluctuations independent of the chosen setting. Feed one field and one empty input to two balanced mixers, with a time delay between. Compare one port when the delayed path is run twice in series with both ports when it is run once. Read all integrated energies with a calibrated bounded multiplicative error. Test for an implication between threshold events at these settings. Do not assume independent output arms, a known incident power spectrum or a cap.

* [Grangier, Roger and Aspect, Eq. 7 and Fig. 2](https://courses.physics.illinois.edu/phys513/sp2019/reading/week1/GrangierSinglePhoton1986.pdf), [EPL 1986](https://doi.org/10.1209/0295-5075/1/4/004), and [Jacques et al., p. 3](https://arxiv.org/pdf/0801.0979#page=3), [PRL 2008](https://doi.org/10.1103/PhysRevLett.100.220402), test anticorrelation in a splitter configuration. See [the earlier project comparison](../PhaseRouting/FollowUp/experiments.md). Their ratios and conditional photodetection assumptions differ from a two-setting threshold comparison with calibrated analog energy in each arm.
* [Khrennikov, Nilsson and Nordebo, abstract and model](https://arxiv.org/pdf/1112.5591), [J. Phys. Conf. Ser. 2012](https://doi.org/10.1088/1742-6596/361/1/012030), illustrate how changing the detector model can change coincidence tests. [64D](logmatch.md) assumed a multiplicative error on **energy deposits**, which need not equal continuous wave intensities on each launch. Include ordinary semiclassical stochastic counting explicitly.
* The double-angle formula and factoring a difference of squares are elementary. Searches by autocorrelation inequalities, duality, detector models, later work and double paths do not establish priority for the precise comparison. No experimental claim.

## Prospective comparison

Primary pulse has uniform geometric action on $[1,1.2]$, unit mean count with one unit of action per mark and delay $\tau=\pi/2.2$. Longer traversal uses $2\tau$. Threshold 0.85 on the minus port of the longer configuration versus both readings over 0.18 in the shorter one. Absolute log gain error at most 0.02 in each. Keep every trial, including blank and multiple events. Test a continuous random field with an exact repeated contraction in the delayed arm, break the identity with unmatched settings, compare to coherent quantum optics, a noisy single-excitation source and semiclassical Poisson readout. Include held-out means 0.25, 2 and 6, 85% independent photon efficiency, 0.001 false hit probability per gate and 2% vacuum plus 3% double preparation in the single-excitation comparison.

Compare analytical band integrals, independent complex propagation to $10^{-8}$ under refinement, and simulation with seed 64007. For 20,000 independent launches per primary setting with combined absolute allowance 0.015 on the probability difference, use a one-sided threshold of 0.05. Keep calibration, losses, gate length, coincidence windows, dark counts, recovery and setting independence explicit. A click-only instrument cannot verify an analog premise.

## Search log

~~~text
optics classical wave anticorrelation inequality different delays two interferometer intensities coincidence double delay threshold classical random field
site:arxiv.org Leggett Garg interferometer double delay classical wave inequality cosine double phase optical intensities detection coincidences
site:arxiv.org classical inequality energy conservation single photon anticorrelation threshold detectors calorimeters optics coincidence Grangier semiclassical detection energy divisible
site:arxiv.org autocorrelation inequality R(2t) 2R(t)^2-1 stationary process Bochner cosine positive definite inequality
site:arxiv.org classical limits light interferometer threshold detection intensity nonclassicality inequality click statistics correlation inequalities 2026
site:arxiv.org delayed choice single photon classical random waves thresholds two detectors Mach Zehnder wave particle duality no click coincidence threshold model
"Grangier" "Roger" Aspect 1986 single photon anticorrelation beam splitter inequality eq pdf
site:arxiv.org single photon source pulses anticorrelation experiments indivisibility at beam splitter coincide Grangier Jacques diamond dots 2026
site:arxiv.org optical coherence random classical fields photon statistics semiclassical theory photodetection Mandel Glauber coherent pulse conditional Poisson detectors
site:arxiv.org "classical signal model" single and coincidence detection threshold wave model inequality random fields
"inequalities" "characteristic functions" 1-Re f(2t) 4 real part Lukacs characteristic functions theorem inequality
site:arxiv.org classical intensity interferometer powers greenberger yasin distinguishability anticoincidences threshold detector inequalities classical random field
site:arxiv.org "I-U" contraction operator "I+U" norm trigonometric inequality double pass Mach Zehnder network cascaded double delay power identity
site:arxiv.org double pass interferometer detection threshold inequalities classical vs semiclassical continuous wave interferometer second pass contrast optical delay anti coincidence
~~~

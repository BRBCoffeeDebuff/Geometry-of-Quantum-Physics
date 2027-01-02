# 84B · Can correlated whole-path switches imitate coherent filtering in both interference and coincidences?

2 January 2027 UTC · [Source ffb3c553](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ffb3c553e525c189c7837c5baea2d68e9f6a7f61) · [Plan](../RESEARCH_PLAN.md)

## Smallest remaining claim

[84A](finerquiet.md) concerns independently switched resolved cells and an energy monitor. Here use two illuminated arms of one interferometer. Allow even correlated shutters with arbitrary joint open probability, held fixed for a whole pulse. Ask whether one phase-flipped click difference and a direct coincidence rate with an open reference can exclude **all** such settings of the shutters without calibrating the individual opening probabilities or detector efficiency. Identify when an agreement survives.

* Summhammer, Rauch and Tuppinger, [PRA 36, 4447 (1987)](https://doi.org/10.1103/PhysRevA.36.4447) already observed different interference from absorption and chopping in one neutron arm. See also [PRA 46, 7284 (1992)](https://doi.org/10.1103/PhysRevA.46.7284) and the subsequent [single-loop equations (10)–(13)](https://arxiv.org/pdf/quant-ph/0405091#page=6), [journal DOI](https://doi.org/10.1088/1464-4266/6/7/012). The amplitude fringe terms proportional to square root transmission and transmission are prior. Do not claim to discover the effect.
* Bohmann et al. [Eq. 3](https://arxiv.org/pdf/1603.02828#page=2), [PRA 94, 010302](https://doi.org/10.1103/PhysRevA.94.010302), transform normally ordered moments with a bivariate fading law. This supplies the physical moment comparison, including correlated paths. We seek a direct constraint on four bounded probabilities using whole-pulse gating. See also the measured phase information in [69C](routebits.md).
* Search covered follow-ups, neutron and optical absorption, fading, visibility, photon counting and fluctuating beam masks. Early APS records reviewed at abstract level and selected later full texts checked. No priority claim.

## Fixed experiment

Use an equal split of a coherent pulse, mean four, vacuum unused port, static equal attenuators of power .25. Nominal efficiency .75 per detector, independent dark probability .001, mode overlap .98 real. In separate direct settings count coincidences with test and both paths open. Recombine for a fixed detector with phase zero or pi. Retain all attempts. Use 5,000 independent groups of four launches, 1% upper-tail risk with .01 aggregate mean bias. These are design values. Test correlated and independent shutters, changing phase, a single excitation, held-out two excitations, multiphoton mixture, a shutter following brightness and synchronous chopping within the pulse. Compare closed photodetection formulas with independent photon routing and a separate number expansion, requiring $10^{-10}$ deterministic and six-standard-error simulated agreement. Check which source and aperture assumptions carry the conclusion and whether conventional coherent light already gives the effect.

## Search log

~~~text
neutron interferometry deterministic attenuation vs stochastic chopper absorber visibility sqrt transmission Summhammer Rauch Tuppinger experiments
two photon coincidence transmission one photon fringe visibility stochastic absorption coherent versus random shutters joint opened attenuation optical coherence bound
site:arxiv.org "stochastic" "deterministic" attenuation neutron chopper interference visibility absorption
site:arxiv.org fluctuating loss correlated fading transmission channel two modes coherence Bell entanglement transmission intensity correlations higher moments first order interference
site:arxiv.org correlated shutters optical transmission two modes random mask coherence first order coincidence visibility which path stochastic shutter deterministic absorption inequality
site:arxiv.org common random attenuation free space distribution transmission fluctuation two-arm channels coincidence first order coherence NOON interferometer
photon pair coincidences first order fringe visibility stochastic deterministic absorption two arms neutron interference chopper attenuator open optical tests common binary masks
classical probabilistic shutter correlated random mask first order coherence fringe two-detector coincidence subunity transmission fixed phase detector efficiency independent detector count
site:arxiv.org "Summhammer" absorption stochastic chopper neutron transmission amplitude interference Tuppinger
site:arxiv.org "Tuppinger" neutron interferometer absorber attenuation probability amplitude transmission intensity stochastic deterministic filters
optical two detector covariance fringe fluctuations on off normalized visibility variable optical density correlated losses binary mask click coincidence free space
~~~

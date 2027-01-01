# 74Q · Which records of a rotating threshold experiment can a fixed quantum meter reproduce?

1 January 2027 UTC · [Source 7db7b0f5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7db7b0f5d199c3f9578121b3d9f6637e87b2558e) · [Plan](../RESEARCH_PLAN.md)

## Narrow comparison and credit

Use a common rotation into an initially empty mode per arm, exposing a fraction of each incoming classical intensity. Compare each with the corresponding intensity of a separately prepared normalized residual field. Register the first crossing. Do not impose a frequency that depends on the input. Screen the port, time, intensity at crossing and extra crossings separately. Ask if arbitrary arm-dependent time profiles can work in the same fixed quantum measurement model for every input.

* [Oliynyk, Eq. (4.10)](https://arxiv.org/pdf/quant-ph/0504019#page=10), [Kadri, §§II, IV and S1](https://arxiv.org/pdf/2612.10051), [Sassoli de Bianchi, §7 and §10](https://arxiv.org/pdf/2612.07917#page=12) and [related work](../RELATED_WORK.md) already supply the winner, independence and minimum law. The last two are December 2026 preprints. [Kadri, Eq. (5)](https://arxiv.org/pdf/2612.10051#page=3) explicitly uses cumulative hazards crossing thresholds and requires independent exponentials to reproduce arbitrary quantum jumps. Here the response is restricted to bounded mode exposures and the comparison is with *some* fixed instrument on one excitation. No priority for turning a ratio race into a clock. [Khrennikov](https://doi.org/10.1016/j.physa.2013.09.009) treats field threshold detection with stochastic signals, a different process.
* [McNeil & Nešlehová, §3, Prop. 3.2](https://arxiv.org/pdf/0908.3750#page=11), [Annals of Statistics](https://doi.org/10.1214/07-AOS556), supply the joint survival law of a uniform simplex direction with an independent radial factor. Fix the radius to one. [Pellonpää, Thm. 1 and Remark 2](https://arxiv.org/pdf/1308.3154#page=9), [J. Phys. A](https://doi.org/10.1088/1751-8113/47/5/052002), already constrains refinements of rank-one outcomes to classical postprocessing. The analogous full-log issue appears in [26V](../Fields/axes-proof.md).
* Searched simplex thresholds, classical detectors, competing risks, first-arrival experiments, time reparametrizations and subsequent joint-measurement work. Limited to selected publications, preprints and indexes. The question left here is the boundary between allowed and disallowed records for this specific rotation and for unequal profiles, including the binary exception.

## Freeze the comparison

1. Turn each complex input into an empty companion through an ordinary real mode rotation. Compare the emerging intensity to its own residual share. Keep every mode in the simplex even if its input is zero. Set $u\in[0,1]$ to normalized physical time. Use angles $\pi u/2$ and, as a perturbation, $\pi u^2/2$ on one arm. Allow arbitrary nondecreasing smooth exposed fractions from 0 to 1 in the proof. Check product and entangled input interpretations separately. Treat second arrivals without an inhibition mechanism and the trigger amount as candidate extra records. Zero input, equality and missing triggers stay in the analysis.
2. Test by rotating pairs explicitly over time and locating zeroes from intensity signs, independently of any formula for the earliest crossing. Use complex random inputs, uniform simplex directions, seed 74017. Check time refinement, equality, zero input, linked versus different phases, 2, 3, 4 and 8 modes, equal and unequal schedules. Compare the whole measured time CDF on a prescribed grid with the theory to .012 on at least 60,000 independent draws per case. Label statistics are prior and are not a priority test.
3. Sole prospective comparison on a three-mode receiver. At $u=.5$ let the first arm turn at the regular speed and the second follow the delayed angle. Compare survival on a phase-random equal combination of these two arms versus the equal lottery of the two axes. The third is empty but present. Compare a matched two-arm device, synchronized controls and an additional late record as diagnostics. Use the theoretical gap, worst .002 absolute bias per rate, midpoint cut and one-sided .001 Hoeffding errors. Check 20,000 synthetic trials. Include all launched trials and explicitly separate this programmable analog test from any claim about photons.

## Search log

~~~text
"Born rule" hidden measurement uniform simplex threshold detector first to cross intensity ramp Aerts Sassoli de Bianchi
"Kadri" quantum "Born rule" minimum adjustment clock ratio uniform simplex first detector arxiv
"Born rule" detection "first" "threshold" random intensity quantum competing detectors threshold crossing classical pulse vacuum phase Khrennikov
"threshold" "Born rule" classical field uniform threshold variable integration oscillator accumulated power first passage particles detection single photon  arxiv
"classical" wave beam splitter detection first threshold coincidence time polarization model classical field first past post event anticorrelation
"quantum measurement" uniform threshold first crossing integrated hazard first jump norm waiting time trajectories collapse programmable rotation arxiv
"random threshold" quantum probabilities detection beam splitter hit channel time uniform simplex hidden measurement model
"exponential race" competing clocks first arrival time ratio sampling optical hardware analog circuit uniformly random thresholds ramp time to first spike probability proportional
"measurement" "simplex" "first" geometric hidden interaction probability ratios continuous collapse deterministic Bohmian quantum models arxiv
"rank-one" "POVM" postprocessing clean refinement joint observable rank one smearing outcome timing Pellonpaa quantum measurement
site:arxiv.org rank-1 POVMs "jointly measurable" "smearing" Pellonpaa
site:arxiv.org "first" time measurement order statistics boson arrival times minimum first click photons independent first detection density waiting times
site:arxiv.org "classical" "threshold" photon detection quantum optics La Cour Williamson beamsplitter detector dead time time amplitudes threshold phase
site:arxiv.org "first passage" threshold "Born's rule" detector energy signals threshold Khrennikov random competing detector channels calibration detection time
"burning fuses" "first" "quantum" Sassoli variable thresholds dependence ignition delay time of race distribution first second measurement
"quantum" "threshold" polarization beam splitter random uniform hidden variable uniform simplex intensities Bell photodetection classical models minimum ratio first click
"first spike" "proportional" sampling probability time to first spike neuron random threshold exponential race firing time distribution temporal probabilistic inference hardware
arcsin "quantum speed limit" transition probability angle time sin squared resonant transfer unitary pure two level minimum time Fleming theorem
"minimum" "uniform simplex" conditional distribution competing risks first failure positively dependent thresholds survival multivariate Pareto type II Archimedean copula joint survival Marshall Olkin sum
"Archimedean" competing risks cause specific hazard sum multivariate threshold proportional cause independence time prognosis dependent risks
"multi-state" "Archimedean copula" "competing risks" independent risk death time latent failure nonidentifiability first event
"first arrival" "rank one" photon detector POVM time-resolved outcomes distinguish path common envelope timing one photon
time-dependent hazard "simplex" "threshold" normalized hidden variable "Born" race quantum first detection constraints conditional local measurement compatibility
"Quantum probabilities as a race" "time" survival quantum normalized simplex preprint changes dependent clocks integrated hazards
"threshold" random uniform hidden variables Born probabilities "race" measurement detector timing waves proportional hazard electrodynamics rotating probability common clock
~~~

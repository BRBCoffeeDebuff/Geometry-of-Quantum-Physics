# 85C · Can a warm detector notice a single local change anywhere on a large surface?

2 January 2027 UTC · [Source db8626b2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/db8626b242cdc822a45a39dee1d6a9934a843d60) · [Plan](../RESEARCH_PLAN.md)

## Scope and originality

Use an equilibrium classical array with a finite-range energy. The signal makes one local permutation, then leaves. The site is distributed independently of the thermal state. No address, outgoing probe, work meter or pre-trigger snapshot is supplied to the subsequent amplifier. Test whether growing the array improves detection, with both sensitivity and false-alarm probability charged. Allow arbitrary later dynamics identical for pulse and blank. Start with a spin flip. Check long-range equilibrium correlations without assuming independent errors.

* [Csiszár, Hiai & Petz](https://doi.org/10.1063/1.2779138), [Thms. 1–2](https://arxiv.org/pdf/0704.0046#page=3), analyze a single state replacing a random factor in an independent quantum product. The entropy gain tends to the relative entropy cost, equivalently the randomly perturbed state tends to equilibrium in relative entropy. This directly overlaps the product case. [Optical covert communication](https://arxiv.org/abs/1404.7347) and the [square-root literature](https://www.cs.ox.ac.uk/people/andrew.ker/docs/ADK71B.pdf) study related dilution of evidence under noise.
* [Detecting structured signals in Ising models](https://arxiv.org/pdf/2012.05784#page=5), Thms. 1–2 and §2.2, studies an external field in the law generating the sample and uses conditionally centered statistics. [Pseudolikelihood preprint](https://arxiv.org/pdf/2510.04972#page=4), Eq. (2.3) and Thms. 2.1–2.2, develops the conditional centering method for dependent fields. Use that elementary cancellation for the actual likelihood ratios of one-shot changes. Seek a finite bound at arbitrary temperature including finite arrays with slow collective correlations.
* [Curie–Weiss measurement model](https://arxiv.org/pdf/cond-mat/0203460#page=4), [journal](https://doi.org/10.1209/epl/i2003-00150-y), uses a prepared magnet and a collective coupling. [33E](../ActionScale/local.md) treats a known site. [62N](prefix.md) supplies a clean bit array, [66A](firstheat.md) a prescribed change of rates. None is a passive equilibrium array after a single unannounced kick. The [last residual](aftermark.md) already failed its output test. Drop the residual schedule entirely.
* Searched sparse testing, conditional centering, thermal measurement, photon detection, metastability, information costs and translated states, including earlier and later papers. Access to selected texts, manuscripts and abstracts. No priority claim.

## Fixed comparison

Use binary spins on a ring and a periodic square lattice. Energy in units $k_{\rm B}\Theta$ is minus $J$ per aligned pair and plus $J$ per opposite pair. Include zero coupling, $J=.30,.80$ on rings and the square-lattice critical value $\log(1+\sqrt2)/2$ as a holdout. Compare a uniformly random flip and a known one, correlated and independent baselines, a fully prepared blank, and a receiver with a copy of the previous state. Report maximum event probability difference, best sensitivity at 1% false alarms and the work range. Compare direct pushes of probability with local ratios and a second calculation to $10^{-9}$ for small arrays. Simulate larger rings from conditional equilibrium transitions without burn-in and compare at six marginal errors for populated events. Keep every launch. Pick an independent finite comparison with one-sided error .001 and state the restricted null.

## Search log

~~~text
metastable detector signal amplification single photon dark counts lifetime nucleation critical droplet Ising model trigger sensitivity false positive thermal activation
thermodynamic bound single photon detection dark count probability triggering Gibbs distribution thermal detector work kBT log inverse dark count metastability
energy cost local signal detection equilibrium bistable detector relative entropy power dark count rate lifetime thermal false alarm bound
Ising spin avalanche detector single local perturbation switching probability work bound equilibrium metastability thermal fluctuation detailed balance seeded nucleation
quantum measurement metastable Ising local triggering single spin relaxation measurement apparatus Curie Weiss pointer microscopic mechanism finite range detector amplification papers
latching local detection detailed balance thermal blank survival amplification error thermodynamic work density ratio Gibbs displaced states rare event relative entropy single pulse
Max relative entropy work cost deterministic spin flip detector Gibbs state thermal dark count single shot stimulus hypothesis testing Jarzynski inequality detection false alarm
quantum thermal photon detector dark count rate detailed balance energy quantum photodetection thermodynamic detection limit photon counters Boltzmann factors
detect single random spin flip equilibrium Ising detection planted sparse contamination one site unknown location total variation likelihood ratio conditional neighbor graph Gibbs
single random local perturbation detecting error unknown position Markov random fields square root law steganography Ising Gibbs images KL bit flips likelihood
hypothesis testing Ising models sparse signal external field conditional on neighbors residual independent spin flipping detection boundary critical temperature Mukherjee
detecting random local perturbations thermal states quantum Gibbs dilution local quenches entropy volume detectors random position excitation
detecting a single excitation in many thermal modes unknown time arrival quantum sensing photon added noise covert communication square root law
Fisher divergence graph Gibbs local perturbation Stein operators centered conditional score Ising pseudolikelihood graph coloring variance covariance Gibbs measure
thermodynamic cost detection single local perturbation elsewhere amplification equilibrium thermal near criticality Ising probability global record
"single spin flip" detection "total variation" conditional equilibrium local disturbance Ising increasing sites detectability
site:arxiv.org "conditional centering" pseudolikelihood variance random fields finite range Markov
site:arxiv.org "Detecting structured signals in Ising models" detection boundary
quantum measurement detector many body thermal hypothesis testing "local perturbation" translation average quantum random local excitation delocalized state trace distance invisibility
"Square Root" "Markov" steganography detection changed pixels expected likelihood ratio proved linear law modification
"quantum" "thermal state" locating bit flip at unknown site relative entropy random translations Diósi scattering finite perturbation gas friction entropy increase
site:arxiv.org random shifts state perturbation entropy thermal reservoirs Diòsi Csiszar Hiai Petz quantum states shifted mixture replaces one copy
~~~

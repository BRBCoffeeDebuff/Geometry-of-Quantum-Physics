# 73P · Can on/off detectors bound a hidden record without a limit on photon number?

1 January 2027 UTC · [Source dcce1b6b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dcce1b6b26fd86509b0ebb30c278beb362af4aff) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

Apply the [one-launch bypass test](darkreference.md) to threshold detectors. Count only **a correct prediction of a sole signal click** as success. Include every bypass click and every selected difference-port click as costs, including coincidences. Compare direct detectors of different efficiencies with a third efficiency at the difference port. Seek an operator inequality on the whole optical space, a sufficient calibration regime for sharp one-photon coefficients, and a counterexample to using the same correction regardless of brightness. Keep late setting choices and outside guesses fixed before the visible record.

* [Fung, Chau and Lo, Theorem 1 and Appendices A–B](https://arxiv.org/pdf/1011.2982#page=5), [PRA](https://doi.org/10.1103/PhysRevA.84.020303), already give the one-particle reduction with random photon weighting for a passive optical measurement. The logical interval between a sole outcome and a click including coincidences is prior work. Common loss before the optical rotation gives the straightforward equal-efficiency case. [Gittsovich et al., §IV](https://arxiv.org/pdf/1310.5059#page=7), [PRA](https://doi.org/10.1103/PhysRevA.89.012325), discuss reductions with optical threshold detectors. The present test only requires a one-sided inequality for one reader score.
* [Sperling, Vogel and Agarwal, Eqs. (2–3)](https://arxiv.org/pdf/1205.4669#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.109.093601), specialize their click law to one counter for independent loss and background. Compare the project's [two lamps](twolamps.md) and [one trusted on/off detector](../OpticalStates/README.md#45u--can-one-trusted-onoff-measurement-remove-the-mean-budget). These assume a detector law. No proof derives discrete clicks themselves.
* Remaining comparison — for a fixed guessed path, compare the first detected photon in the direct pair with the first in each cost channel. Check a positive-operator ordering of the no-detection factors. Search covered passive optical measurements, detector characterization, complementarity and later uses of the one-particle reduction. Several items accessible as abstracts or excerpts. No priority claim.

## Register before calculation

Use a linear optical network with at most one resolved gate per detector per launch and independent thinning of each photon in each output. All modes in a path share a calibrated efficiency. Label probabilities for the nominal incident mode are .50 bypass, .35 and .15 signal. Set the squared difference ratios at .70 and .30, the bypass weight .65, efficiencies .85 bypass, .65 signals, .60 difference. Hold out three signals with ratios squared .60/.30/.10. Check full tensor operators and independent symmetric two-mode Fock matrices, vacuum through at least 20 photons in the latter. Include variable efficiencies, internal modes, nonclassical superpositions, a bright pulse, zero counts and a deliberately incorrect cost. Check whether the one-photon prediction fails for signal and bypass efficiency .10, perfect difference detection, equal ratios squared .50 at bypass weight .85. Tolerance $10^{-8}$, seed 73016.

For simulated trials mix 15% vacuum, 75% one and 10% two photons in the same matched incident mode. Use a fixed common-route guess. Also test a coherent state of mean one and a background firing probability .00001 per gate. Let the broken controller emit a route-flagged pulse occupying only the chosen path with the nominal path proportions on direct trials, using the matched wave on interference trials. Use one-quarter probability of direct readout, distribute the rest in proportion to the cost coefficients. Preserve misses, all singles and all coincidences. Score by inverse setting probabilities, with conditional mean allowance .005. Multiply one plus .012 times (score minus allowance), reject at 1,000. Preselect 300,000 launches with 5,000 as diagnostics. Check frequencies within five standard errors plus .0001. Give a one-sided power guarantee against the specified early setting leak. Compare conventional passive optics, a coherent classical input with independent Poisson counts and the unexplained step from an amplitude to an individual event.

## Search log

~~~text
"threshold detectors" universal squashing model photons passive linear optics single photon reduced state bound multiport optical measurements
site:arxiv.org measurement squashing random photon same one particle density matrix threshold detectors passive linear optical unitary multiple modes single-photon
site:arxiv.org "squashing" "qudit" multiple modes photon number measurement threshold arbitrary basis single click inequalities POVM
site:arxiv.org "squashing" coherent interferometer arbitrary linear optics threshold optical receiver double clicks random single photon dimension
"geometric coherence" "multiphoton" which way path distinguishability click detectors single path guesses complementary interference unbalanced
"threshold detectors" which-way multiphoton "duality" complementarity inequality double click single photons interferometer dark port
"multiphoton" complementarity interference visibility path information beamsplitter unequal probabilities n photons optical conditional distinguishability
site:arxiv.org general "squashing" "threshold detectors" non-uniform efficiency mismatch random photon conditioning linear optics 2026
site:arxiv.org "universal squashing" 2026 extension incoherent measurement double click rates passive linear optics
site:arxiv.org "squashing" single-photon exact click multiphoton exclusive threshold single click upper lower bound double counts mode measurement approximate
"Universal squash model for optical communications using linear optics" arxiv theorems proof optical arbitrary unitary
"Universal squash" detector efficiencies optical POVM general squashing bound efficiency mismatch unequal losses optical detector measurements
"multiphoton" "threshold detectors" arbitrary basis measurement upper lower probability click outcome photon choosing reduced density arbitrary efficiency mismatch
"threshold" photon "squashing" unequal efficiencies randomized first detected example arbitrary unitary modes random click pulse multiports optics
site:arxiv.org multiphoton "which-path" "interferometer" threshold complementarity multiphoton duality arbitrary photon number distinguishability unbalanced
site:arxiv.org "dark port" arbitrarily many photons "which-path information" threshold optical large photon number interferometer Mach Zehnder inequality
quantum optical experiment inequality for clicks on counters detector efficiencies photon number arbitrary witness geometric coherence on-off path distinguishes single click no clicks
"single click" "universal squash" multiphoton with losses efficiency efficiency mismatch QND Fock Hilbert space optical beam splitter reduction
"multiphoton" "threshold detectors" "squashing" double click rate inequalities universal map dimension detection efficiency polarization basis linear optics photon number resolving detector general
"click" photon counting threshold detectors arbitrary efficiency normally ordered probability vacuum no-click product no detection bunching Sperling Vogel Agarwal detector model arxiv
threshold detectors linear optics POVM ancilla passive interferometers detection efficiency approximate "squashing" click statistics tensor product projectors
"first detected photon" arbitrary photon loss efficiency detector optical multi-photon threshold detectors measurement POVM inequalities
"which-path" quantum optical multiphoton complementarity measure "click" no click coincidences arbitrary intensity duality wave particle coherent state
"first click" no click click detectors universal squashing photon threshold detector efficiency multiphoton efficiency mismatch conditional operator inequality beam splitter
site:arxiv.org squashing threshold detectors optical "detector-efficiency mismatch" general optical framework multiplexing detector efficiency dependence POVMs
site:arxiv.org detection efficiency mismatch threshold detectors POVM general optical detectors dark counts unitary beamsplitter photonic multiphoton mode efficiency in passive optical networks
~~~

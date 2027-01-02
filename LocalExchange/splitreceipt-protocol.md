# 73S · Can splitting one detector bound the amount hidden in each sole registration?

1 January 2027 UTC · [Source 1d31777c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1d31777c1d1ec53cc4593e6d0c410d6b41b1bcd2) · [Plan](../RESEARCH_PLAN.md)

## Small claim and prior work

At a selected receiver, divide the incident field among m separately monitored absorbers. Let K be the total number absorbed after loss, S the event that exactly one absorber fires and C the event that two or more fire. For arbitrary brightness and correlations ask whether a finite constant times $\Pr(C)$ controls $\mathbb E[(K-1){\bf1}_S]$. Determine which property of the accessible one-particle input space is necessary, and seek the best universal split for fixed m. Keep silent and coincident events. Check what remains without a trusted empty splitter input, with loss, and if counting misses absorbed energy.

* [Nunn et al., §II Eqs. (1–3)](https://arxiv.org/pdf/2112.11990#page=2), [PRA](https://doi.org/10.1103/PhysRevA.105.033702), characterize photon statistics conditional on a silent arm. [34L](../RayGeometry/quiet-protocol.md) and [35Q](../OutcomeGeometry/quiet-proof.md) discuss the distinction between a silent display and zero energy. [Jönsson and Björk, detector simulations §III](https://arxiv.org/pdf/1812.05422#page=2), [PRA](https://doi.org/10.1103/PhysRevA.99.043822), compare multiplexed detector performance. Treat the collision probabilities and corresponding binomial formulas as established.
* [Ye, Theorem 2, Eqs. (23–24)](https://arxiv.org/pdf/2607.04186#page=4), preprint v2, bounds suppression of noncoincidences on fixed incident number sectors by one-particle operator norms including losses. Compare [73Q](onebright.md) on total bad weight, [48O](../OpticalStates/onein-proof.md) on an incident one-photon certificate and [73R](equalclick.md) on an unbounded conditional deposit. The issue here concerns **excess absorbed number on sole flashes**, normalized after the passive losses, and whether leakage to other lamps must be uniformly positive even in infinitely many internal modes.
* Searched photon-counting arrays, silent-output filters, conditional inference, collision bounds and recent photodetection work. Some indexed texts and abstracts only. No priority claim.

## Predeclared checks

Use arbitrary number states and mixtures, multimode coherent superpositions and passive loss into a separate reservoir before faithful registration. Compare sector counting with a direct mask update or enumeration, noncommuting mode effects and a full passive transformation with loss. Primary splitter m=4 uniform, survival .80. Hold out m=2,3,8, unequal arms and nonuniform loss. Challenge any coefficient based on two photons alone, including 90/10. Check sharpness and the case of a bright port accessible via the unused inputs. Test a weakly illuminated monitor, a hidden absorption process and a positive intensity mixture with Poisson counts. Tolerance $10^{-9}$ and seed 73019.

Test 28% vacuum, 70% single and 2% pairs at the receiver with the nominal efficiencies. Use an extra energy flag H on sole flashes reporting at least two absorbed quanta. Compare a preselected concentration limit .26 for a single absorbed photon to a device with the auxiliary inputs excited so as to reach only one counter. Simulate 5,000 diagnostic and 300,000 primary launches per design. Count every gate including silence and coincidence. Allow .0005 conditional systematic error on the linear comparison of H to C. Use a one-sided Hoeffding test at .001, report sufficient size for .999 power against the specified broken control. Check registered frequencies to five standard errors plus .0001. Explain how a conditional-mean upper certificate could be reported from the lamps alone and what a calorimeter would have to verify independently.

## Search log

~~~text
"conditional mean photon number" "single click" "threshold detectors" split input multiphotons absorbed photons Hanbury Brown Twiss conditioned on no click
"average photon number" conditioned no click beam splitter attenuation multiphoton contribution thresholds no click filter zero photon subtraction
"zero-photon subtraction" noiseless attenuation mean photon number conditional no click beam splitter success probability derivative mean input photon number
"click" bound expected number photons given one click multiplexed array on off detectors single probability mean number single click misidentification conditional fidelity independent input
site:arxiv.org "single click" multiplexed threshold probability multiple photons upper bound given click single photon click fidelity two detector Hanbury Brown Twiss
site:arxiv.org "threshold detectors" "mean photon number" transmitted mode conditioning on zero photons no click filter attenuation arbitrary unbounded general source
"click counting" bounds true number of photons hidden by saturation conditional expected occupation coincidence multiplexed detection undercount quantum photodetection collision bins
number of hidden photons conditional given single detector clicks low rate multiphoton contribution mean energy measured on click heralded source split each path
"coincidence probability" "single photon" "upper bound" multiphoton component threshold coincidence rates average number of photons Waks click detectors heralded arbitrary modes
"single click" "photon-number-resolving" false single photon probability unconditional bound detection array efficiency Hanbury Brown Twiss energy-deposition
"zero-photon subtraction" mean number as function of no click probability conditional mean transmittance reflectivity n photons arxiv
"beam splitter" "zero-photon subtraction" conditional mean attenuation no click high energy 2025 2026
"photon number resolution" spatial multiplexing single input finite number of detectors single click probability unbalanced unequal efficiency occupation probability signal photons Jönsson
site:arxiv.org "number of clicks" probability conditional number photons balanced splitter on off nonidentical detectors multiplexing conditional inference occupation statistics
site:arxiv.org photon counting click probability conditional on input photon number splitting uniform bosonic modes detector networks single input number resolving optimal splitter photons click
site:arxiv.org "zero photon subtraction" "noiseless attenuation" photon number conditioned statistics mean single mode
site:arxiv.org "photon number" conditional "single click" misidentification probability array probability number photons upper bound multiplexed detector retrodiction 2026
spatially multiplexed click counting bounds missing photon number in one element threshold detectors "conditional" confidence fidelity input assumptions upper limit calibration
"photon-number" resolution confidence single click distribution independent measurement ideal splitter probability n to 1 probability coincidence estimate efficiency eigenvalues
site:arxiv.org "multiphoton" "single-click" upper bounds number optical detectors cross-click spectral gap passive linear optics detection efficiencies limitations
"Analytic properties of cross-click operators" optical convergence monotonicity rate spectral radius single click photon measurements dimension 2026 upper bounds
"single click" "multiphoton" "photon number" upper bound expected number absorbed per click threshold multiplexed camera calibration bounds linear optics no photon number cutoff
"photon-number-resolving" single click confidence probability posterior mean arbitrary input distribution time multiplexing fiber Braunstein linear splitter adaptive photon number
"photodetector" single click multi-click probability photon number mean collisions photon-number distribution bounds heralded single photons finite detector arrays conditional mean number photons
site:arxiv.org "click-counting" nonclassical "upper bound" "single-click" number of photons conditional multiplexed ratio probabilities no clicks conditional mean single detector
"single click" "photon number" monitor beam splitter single photon absorbed output excess expected number of photons split coincidence conditioned threshold detector
~~~

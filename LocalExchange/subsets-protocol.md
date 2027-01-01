# 71W · Can three paths test the energy of each retained part of a pulse?

1 January 2027 UTC · [Source a83cc08c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a83cc08c6e91b6dcab602ee4c178cd5bff0298fb) · [Plan](../RESEARCH_PLAN.md)

## Target and related work

Replace the curvature check in [71V](balancedquiet.md) by the mean square difference of two exponentials after randomly retaining part of the signal. Use three settings on separate launches to obtain the two squares and the cross term. Seek protection against opposite changes in one pulse and a single input with an arbitrary hidden payment. Check a nonadditive response depending only on the delivered subset. Separate a classical list of occupations or a number-diagonal preparation from coherent operator tests.

* [Last and Penrose, Lectures on the Poisson Process, §5.3, Definition 5.7](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=55), give independent thinning by marks. The finite product calculation here does not assume a Poisson source. [Photon reconstruction via no-count probabilities, (1)](https://arxiv.org/pdf/quant-ph/0502060#page=1), [PRL (2005)](https://doi.org/10.1103/PhysRevLett.95.063602), and [detector-independent multiplexing, (6)](https://arxiv.org/pdf/1701.07640#page=3), [PRL (2017)](https://doi.org/10.1103/PhysRevLett.118.163602), are relevant generating-function and square precedents.
* [71V's screen](balancedquiet-protocol.md) covers asymmetric detection. The internal [64A](pairedmark.md) and [35R](../OutcomeGeometry/retap.md) tests concern a joint count/amount law or constraints from re-splitting. Here each retained packet is compared with its known frequency cost without reading its frequency or resolving the number of marks.
* Searches included later detector calibration, Bernoulli subsets, marked processes, optical attenuation and quantum root-mean-square measurement error. The last issue will be analyzed separately. These are established mathematical tools. The specific implementation is the target of the screen, not a priority claim.

## Before simulation

Fix $J_0=1$, $s=\log 2$ per reference energy, retention probability $c=.5$ before the three comparisons. For $q=0,1,2$ chosen with probabilities .25,.5,.25 use no registered click and an exponential of the calorimeter reading at $(2-q)s$. Seek effective probabilities of a veto $c(1-e^{-q s J_0\omega})$ and of successful delivery to the calorimeter $ce^{-q s J_0\omega}$. Use actual capture efficiencies .75 for the veto and .80 for energy, and .02 dark probability common to all choices. Keep all trials and center the signed score as in 71V.

Primary comparison. Two unit-frequency arrivals, actual amounts .10 and 1.90 on the same launch, versus two correct ones. Reject above .0075 at 200,000 independent launches, absolute mean bias .0015, both risks below .001. External calibration must cover spectral response, actual routing and losses, effects of simultaneous arrivals, timing, missed outcomes and the independently calibrated work meter. Seed 71023. Simulate at 20,000 and 200,000 launches within five standard errors plus $10^{-10}$. Independently enumerate subsets and all three destinations per mark to $10^{-10}$. Keep one-photon mixture, nonadditive saturation, no thinning, color and occupancy changes, low efficiency, a held-out three-color case and a switch-dependent failure. Only the two-arrival comparison is powered.

## Search log

~~~text
optical calorimeter spectral attenuation on-off "no-click" Laplace transform generating function total energy known spectrum bolometer photon energy test quantum
site:arxiv.org quantum optics arbitrary photon number "no-click" attenuation spectral beam splitter probability generating functional photon counting thinned point processes law
site:arxiv.org Bernoulli thinning equality of random sums two marked point processes Laplace functional squared distance test for equal individual marks
site:arxiv.org measuring photon energy without spectral resolution spectrally dependent beam splitter frequency selective attenuation counting coincidences photon tomography multiplexing quantum optics
site:arxiv.org Bernoulli subsampling random subset inner product kernel product weighted polynomial binary features squared norm coherence probability number state
site:arxiv.org "Cauchy-Schwarz" on off photon nonclassicality unbalanced beam splitter generating function observables violation click moments variable attenuators
site:arxiv.org generating function common Bernoulli thinning variance Laplace powers marked point processes shot noise marks independent order factorial moments recovery sizes
site:arxiv.org joint detection "no-click" photon statistics attenuation spectral detectors arbitrary linear optics losses no count generating quantum state distribution
site:arxiv.org arbitrary photon number distribution calibration unequal efficiencies unknown spectrum moment generating function Poisson binomial photon detector energy measurement
site:arxiv.org Bernoulli thinning identifiability probability generating functional product independent marks daley vere jones marking theorem Laplace functional
site:arxiv.org calorimetric tests photon energy Planck constant monochromator energy resolving detectors two photon joint histogram calibration test variable photon energy
site:arxiv.org Klyshko absolute calibration photon counting quantum light energy conservation detector black box indistinguishability wavelength estimation spectral sensitivity
site:arxiv.org optical detector spectral mismatch tomography equality moment square errors random thinning photon number multiplexed clicks generating functional Hellinger product
site:arxiv.org Gibbs energy filtering imaginary time attenuator amplitude attenuation linear optics cooling no click postselection measuring partition function
site:arxiv.org joint photon counting probability generating function threshold detectors PNR arbitrary multimode Gaussian detector efficiency loss photodetection statistics generating function
site:arxiv.org "generating functions" "threshold detectors" PNR multimode spectral modes linear optical networks no click probability generating function
site:arxiv.org measuring photon counting generating function joint output beam splitters weighted detector kernel no click arbitrary quantum state
site:arxiv.org multimode detector response arbitrary state "generating function" frequency dependent detection broadband photon probabilities loss beamsplitter
"Laplace functional" "thinning" marking theorem Last Penrose probability generating functional linear superposition independent thinning pdf lecture notes markov
photon counting "moment matrix" cross correlations detector-independent nonclassicality square of different click responses on off probability universal detector independent tests
site:arxiv.org random thinning reconstruction simultaneous no-click efficiency photodetector action square energy price probability detector calibration single-photon
site:arxiv.org spectral filter "Laplace transform" frequency resolved spectroscopy exponential transmission photon flux spectrometer Fourier attenuation
site:arxiv.org photon number arbitrary POVM detector response calibration detector tomography randomized phase averaging time dephasing detector reference state fidelity photon number coherent probe click
site:arxiv.org nonlinear optical detection arbitrary detector responses tomographic characterization energy calibration programmable Bernoulli attenuator no clicks
site:arxiv.org "noiseless attenuation" heralded beam splitter vacuum projection Fock amplitude noiseless loss filter
site:arxiv.org quantum root mean square noise Ozawa detector calibration commuting input state weak values direct measurement error apparatus POVM energy
site:arxiv.org "three-state method" Ozawa noise measurement error mixed state commuting input calibration RMS apparatus arbitrary POVM weak
site:arxiv.org optical POVM calibration energy observable proper scoring rules mean square errors phase randomized detector thermal states self testing unknown photons
~~~

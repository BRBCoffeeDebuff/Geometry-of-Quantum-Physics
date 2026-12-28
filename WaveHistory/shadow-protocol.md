# 27L · The closest classical shadow of one excitation

28 December 2026 UTC · [Source 5e427df](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5e427df7fc4cb44aac30f2763393a57766d5e5e4) · [Repeated readings](repeat-proof.md)

## Question and prior work

Use a calibrated linear projection of a two-component oscillator at a fresh uniform random angle. First bound the frequency of the large post-measurement displacements needed by 27K. Then see if the linear readout alone is enough. For a lossy one-excitation state ask for the **exact minimum total variation distance of the observed real projection law** to the law of the projection of any positive planar probability distribution. Seek the closest such distribution and an optimal score bounded between zero and one. Do not optimize a quantum state trace distance.

* [Lvovsky et al., PRL 87, 050402](https://doi.org/10.1103/PhysRevLett.87.050402), [abstract, Figs. 1–2](https://arxiv.org/pdf/quant-ph/0101051), report phase-randomized single-photon homodyne tomography at about 55% efficiency. [Kot et al., PRL 108, 233601](https://doi.org/10.1103/PhysRevLett.108.233601), [Eqs. 2–4 and 8–9](https://arxiv.org/pdf/1110.3060), already disprove positive phase-space descriptions with projected moments. [Fresta, Borregaard and Sørensen, PRA 92, 062111](https://doi.org/10.1103/PhysRevA.92.062111), [§II and Eqs. 28–29](https://arxiv.org/pdf/1508.00828#page=9), optimize polynomial tests and discuss inverse Radon filters for a disk. Our target is an optimum over arbitrary bounded tests of the projection data.
* [Semenov and Klimov, NJP 24 (2022)](https://doi.org/10.1088/1367-2630/ac40cc), [Eqs. 15–16 and 29–32](https://arxiv.org/pdf/2009.05843#page=7), bound mean test scores by the supremum over classical phase-space points and use a quadrature-density test for a three-photon example. This is the closest general dual bound. The one-photon case with loss, optimal bounded score, a matching classical mixture and explicit distance are the target difference.
* [Mari et al., PRL 106, 010403](https://doi.org/10.1103/PhysRevLett.106.010403), [pp. 1–2](https://arxiv.org/pdf/1005.1665) discuss distance to positive Wigner **states** using the trace norm. [Chabaud et al., Quantum 5, 471](https://doi.org/10.22331/q-2021-06-08-471) study fidelity witnesses. A positive planar competitor need not be a physically valid quantum state. [La Cour, journal article](https://doi.org/10.1142/S021947752540036X), [abstract and discussion](https://arxiv.org/pdf/2512.13462), illustrates the need to check postselection, thresholding and assumptions mapping a detector to quadratures. Test all launches with the selection flag set before the angle.
* Searched prior and subsequent work on radial tomography, Wigner negativity, quadrature criteria, bounded filters, arcsine mixtures, Abel inversion, spherical marginal approximation and dual optimization. No equivalent exact projection-distance formula located. Coverage includes abstracts and accessible manuscripts, without exhaustive citation access. Existing experimental nonclassicality, the physical distribution, and the general dual inequality are prior results.

## Before solving and simulating

1. In units of vacuum RMS one, the quantum target is $p_\eta(x)=(1-\eta+\eta x^2)\varphi(x)$ for excitation fraction $\eta\in[0,1]$. Compare all random classical arrows with $X=2\operatorname{Re}(Z e^{i\phi})$, $\phi$ uniform independent. Use the same model for every previously tagged trial even if the first tag is untrusted. Compare a simple band $a<|X|<b$ with the full bounded optimum. Try deleting the inner signed radial mass out to its first positive cumulative zero and extending an interval score by Abel inversion. Prove both directions or retain the failure. Check boundary cases, atoms, arbitrary radius, unknown angle dependence, calibration and changes of scale.
2. Work out the large-radius check $|Z|>2$ using $|X|>3$ from 27K separately. Check whether this needs a second nonlinear apparatus or the Gaussian reference. Test for an independent finite-angle failure. Compare against the closest positive measure and a fixed circle. Record why even exact failure of a positive planar description might leave a classical detector model open.
3. Use $\eta=0.95$ as the primary case. It represents 95% survival of one excitation for an ideal quadrature readout. Hold out efficiencies 0.50, 0.55, 0.70, 0.80 and 1. Use a second computation by discretized linear optimization with at least three mesh sizes. Independently integrate the angular responses and probability densities. Target $10^{-8}$ on continuous deterministic checks away from singular endpoints, separate discretization from quadrature error and random sampling. Include a control where the direction is known in advance.
4. Simulate 300,000 source launches per example with seed 271200. First tag before choice, independently at probability $1/e$ for a number measurement of unit coherent input. Use an unconditional bounded score, zero contribution on untagged launches. Retain all misses and tails. In the primary run, allow per-reading error at most 0.01 in vacuum RMS units using the worst-case score over each uncertainty interval and up to 0.0015 unconditional exceptional probability for invalid trials, angular bias and contamination. Use a one-sided 99% decision and sufficient launch count for 95% power including adverse timing-independent measurement error. Give the effect of loss and coarse calibration, and assess the performance of the simple interval. Do not choose a scoring threshold on simulated data. Preserve a failure if the conservative test lacks power.

## Searches

~~~text
m2854  phase randomized quadrature homodyne nonclassicality test negativity single photon Bessel J0 minimum classical probability distribution characteristic function witness
m2855  "classical" "J0" homodyne single photon nonclassicality Wigner negativity minimum Bessel function quantum characteristic function phase averaged
m2856  phase averaged quadrature distribution single photon Wigner negativity witness classical joint distribution single Fock phase randomized homodyne radial Bessel bound
m2857  quantum homodyne tomography phase randomized positive joint distribution probability witness single photon Fock state oscillator radial conditional phase-space marginal classical
m2858  "homodyne" "single photon" test positive phase space radial Wigner negativity single quadrature sign inequality sub poisson detection threshold single photon loss
m2859  "phase randomized" "Wigner" single photon direct negativity homodyne data test without tomography positive joint classical Bessel inequality
m2860  "without tomography" Wigner negativity detection quadrature characteristic function classical continuous variable phase space single photon upper bound detector efficiency
m2861  "single photon" homodyne detection probability distributions phase independent classical envelope hidden variables test large amplitude excursion coherent detector tomography
m2862  "quantum nondemolition" "homodyne" measurement postselection photon QND fidelity verify repeatability classicality quadrature Fock state
m2863  random quadrature probability outside interval bound norm phase space radial arcsine oscillator detection hidden variable Wigner positivity photon number
m2864  angular random homodyne projection tail bound amplitude classical oscillator energy measure inverse Abel transform estimation radial Fock measure
m2865  homodyne quantum efficiency loss threshold nonclassicality quantum state negativity test radial phase averaged quadratures Fock state 2025 2026
m2866  arcsine distribution quantum Fock states classical quadrature harmonic oscillator inequalities Wigner negativity phase randomized CDF radius witness
m2867  "homodyne" "repeatability" "nonclassicality" detector calibration unknown input state vacuum classical quadrature photon number resolution calibration
m2868  "nonclassicality" criterion homodyne probability histogram single photon witness without reconstruction bounded functions Bessel negativity randomized phase
m2869  heralded single photon quadrature distribution phase space classical inequalities without quantum mechanics Kot Banaszek 2012 experimentally Fock state
m2870  single photon Wigner negativity test homodyne marginal "arccos" phase random bound classical joint probability interval quadrature
m2871  phase independent homodyne witness distribution folded quadrature interval classical limit arcsine probability nonclassicality single photon angle averaged
m2872  "arcsine" "Wigner negativity" "homodyne" interval phase averaged witness mixture classical hidden variables photon Fock state
m2873  Kot Neergaard Nielsen Wigner negativity improved finite statistics bounded interval phase space witness efficient quadrature Vogel nonclassical phase randomized detection
m2874  "Breakdown of the Classical Description" Kot optimal phase space no go inequality single photon negativity second measurements radial polynomial tests criticism
m2875  "breakdown of the classical description" tests quadrature moments nonclassicality negativity witnesses bounded functions statistical efficiency 2015 2026
m2876  Wigner negativity nonparametric witness quadrature distribution positive phase-space interval indicator error bound homodyne single photon random oscillator phase
m2877  "phase-space" "quadrature" "arcsine" classical limit negative Wigner distribution lower bound homodyne photon count test radial Bessel single excitation
m2878  "homodyne" "phase-randomized" "Wigner" negativity single photon probability window lower upper threshold nonclassical tests direct D'Ariano witness pattern function
m2879  "positivity" "Abel" "Wigner" homodyne detection negativity marginal probability characteristic oscillator direct stochastic classical bound random phases
m2880  "positive Wigner function" "single-photon" nonclassicality witness homodyne decomposition probability bound tomography heterodyne threshold sign test without quantum mechanics
m2881  "without quantum" homodyne classical phase space negativity test probability quadrature distribution upper lower bounds interval Kot optimal test
m2882  Wigner negativity single photon homodyne test only probability between two thresholds random quadrature histogram classical phase space model boundary hidden variable
m2883  "classical" "Wigner" "arccos" phase-space region marginal inequality homodyne tests quantum state Fock quadrature
m2884  "tests of Wigner negativity" homodyne efficient positivity nonclassicality bounded witness observable functions Fock 2024 2025 2026
m2885  "quantum mechanics" "classical oscillator" quadrature random phase probability between x1 and x2 arccos interval inequality density radial marginal
m2886  "arcsine distribution" homodyne phase randomized quadrature nonclassicality optical phase tomography positive random classical
m2887  "quantum oscillator" quadrature "classical" phase independent witness histogram arcsine test nonclassical harmonic oscillator energy trajectories
m2888  "Abel" quantum Wigner negativity optimal bounded test classical phase-space radial homodyne projections functional total variation single photon Fock state
m2889  "elementary test for non-classicality" filter backprojection optimal test statistic tomography Kot Wigner negativity angular projections bounded disc Fock
m2890  "optimal" "homodyne" positive phase space marginal Wigner classical simulation minimum distance total variation Wigner negativity nonclassical test dual convex optimization single photon
m2891  "total variation" classical phase space "homodyne" Wigner negativity minimax optimal bounded witness single photon oscillator marginal projections dual inequality
m2892  "closest" phase space probability measure positive radial Wigner function total variation homodyne distribution quadrature single Fock state
m2893  "arcsine" "total variation" radial projection mixture of arcsine distributions marginals Wigner test positive phase probability
m2894  total variation projection best approximation Abel transform probability densities convex cone radial one dimensional marginals d-spherical distribution derivation
m2895  "optimal" positive hidden variable phase space quadrature data probability test nonclassicality Banaszek Kot "elementary test" Radon transform statistics homodyne Fock
m2896  "optimal" nonclassicality tests phase space Wigner negativity theory reconstruction bounded detector kernel density witness Abel tomography inverse Radon filter
m2897  "phase-space classical simulation" "homodyne" dual witness optimal distance joint distributions n photon efficient detection probability 2026
m2898  minimum distance Wigner function positive phase space marginals total variational distance single photon classical approximation closest states negative distributions
m2899  bounded pattern functions Wigner single photon Fock overlap optimal witness dual formulation "positive" homodyne phase randomized direct statistical evidence
m2900  "phase randomized" "Wigner" "Abel" negativity measurement efficiency optimal single-photon direct measure radial probability states nonclassical entropy
m2901  "convex" "homodyne" quadrature statistics Wigner negative optimal inequalities non-negative classical distribution linear program total variation Fock direct
m2902  "nonclassical depth" mixture of arcsine densities phase randomized homodyne classical bound dual optimal witness positivity Radon Abel transform
m2903  "single photon" "Wigner negativity" "total variation distance" measurement distributions classical analog joint distributions coherent phase space models 2026
m2904  "total variation" "Wigner" "homodyne" "closest" classical probability distribution projections single photon
m2905  "Abel" "Fock state" radial homodyne single photon classical probability distribution optimal bounded witness
m2906  "arcsine" "Semenov" "quadrature" classical simulation dual form single photon Wigner homodyne tests maximum achievable excess
m2907  "Abel transform" radial joint probability measure single photon negative Wigner "total variation" closest positive classical distribution
m2908  "closest classical" "homodyne" distance from projection positive phase-space cone Wigner density classical test optimal probability bounds Fock single photon
m2909  "optimal" "homodyne" "Fock" single photon nonclassicality inequalities dual program detection quadrature positive phase-space Semenov 2026 comparison
m2910  "radial" "wigner negativity" closest nonnegative Wigner state homodyne TV distance optimization distributions 2026 detector efficiency
m2911  "Abel" homodyne photon negativity "bounded" kernel Radon transform nonnegative test function maximum negative volume optimal statistical detection
m2912  classical mixture of spheres distance one-dimensional marginal normal weighted Hermite distribution estimator distance total variation mixture arcsine inversion
m2913  "arcsine" "quadrature" homodyne tests single photon "positive distribution" angular average inequality cosine arccosine
m2914  "lower bound" "Wigner negativity" homodyne single photon distribution finite-angle bounded test classical total variation transition tomography
m2915  "dual form" phase-space simulation criterion optimal test positive Wigner marginal inequalities Semenov Klimov 2025 2026 Fock balanced homodyne
~~~

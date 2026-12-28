# 26M · What fixes the energy of one turn?

28 December 2026 UTC · Starting point [ff7f61c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ff7f61ca2ae062852674dbaf626c56d00b415b6b) · [Clock result](ladder.md) · [Earlier universal slope argument](../Composition/contact.md#does-this-explain-a-common-unit-of-action)

**Question before calculation.** Assume the positive integer phase clock on the prepared span, independent meters, nonnegative additive energy records with a quiet vacuum, stationarity and equality in distribution of total energy across a passive balanced split. Does adding physically closed resonant conversion fix a sharp action step? If it fails, test a single comparison of a doubled energy scale against doubled angular frequency. Can one brightness suffice even when the converter changes many excitation sectors?

## Originality checkpoint

* [Sahoo, J. Phys. A, Theorem 2](https://doi.org/10.1088/0305-4470/37/3/031) uses restriction of tensor products of Hamilton algebras. [Field, Eur. J. Phys. (2004), Eqs. 2.8–2.12](https://arxiv.org/pdf/physics/0403076) compares the transformation laws for photon energy and frequency. The former uses compatible local algebra products. The latter uses relativistic single-photon kinematics. Neither supplies a probability model for our meter. [Mangano, Lizzi and Porzio, IJMP A (2015), Eq. 3](https://doi.org/10.1142/S0217751X15502097) consider a fluctuating action constant in the commutator. Shared calibration fluctuations and independent meter noise have different consequences here.
* [Harper, Bustamante and Nazarenko, J. Phys. A (2013), Theorem 1, Eq. 2.4](https://arxiv.org/pdf/1212.3156) identify the null space of the three-wave interaction matrix with quadratic invariants. [Kartashova and Tec, Commun. Comput. Phys. (2013)](https://doi.org/10.4208/cicp.181212.220113a) give a constructive treatment of generalized Manley–Rowe relations. Treat the finite-network rank test as prior linear algebra. Our quantities also include log transforms of probability laws.
* [Wang et al., Nature Communications (2025)](https://doi.org/10.1038/s41467-025-63783-7), [preprint Eq. 3 and Fig. 1c](https://arxiv.org/pdf/2401.02738), study coupling of one excitation in one resonator mode to two in another. [Napoli et al., preprint 2607.29313, abstract and introduction](https://arxiv.org/abs/2607.29313) treat open-system conversion and absorption. These make the exchange physically interesting. A measured avoided crossing or driven swap alone does not certify conservation of a proposed total reading with all work and losses accounted for.
* [Zhang et al., New J. Phys. (2012), Eq. 19](https://arxiv.org/pdf/1207.3501) give the Poisson expansion of diagonal measurement probabilities with phase-randomized probes. [Smirnov, NIM A (2008), Eqs. 4–5](https://arxiv.org/pdf/0705.3225) sums the independent single-photoelectron response to obtain a compound Poisson characteristic function. Here we ask when a split forces that form and whether it makes the response deterministic.
* [Schilling, Song and Vondraček, Bernstein Functions (2010), Thm. 5.2](https://doi.org/10.1515/9783110215311) classify continuous convolution semigroups on the positive half-line by their Laplace exponents. [Alsmeyer and Mallein, J. Theor. Probab.](https://doi.org/10.1007/s10959-021-01151-z), [Theorem 1.2 and Remark 1.3](https://www.math.univ-toulouse.fr/~bmallein/publications/smoothtran.pdf), address fixed points of random weighted sums. A nonnegative random variable equal in law to the average of two independent copies is a familiar deterministic special case. The question here is how little input and output data can enforce that case. Do not count a probability identity as new physics.

The screen followed earlier methods and later work by title, author, citations visible in the papers, related equations and device names. Some books and later articles were accessible only in indexed excerpts or abstracts. I found no exact comparison of the two bounded pulse contrasts with unknown higher conversion efficiencies in this search. No priority claim.

## Freeze before deriving or running

1. At each frequency compare a stationary positive operator valued measure with a sharp observable. Subtract one fixed vacuum zero. Require that one empty-input split preserve total law on a brightness interval. Separately require only conservation of means. Check an uncoupled device, shared noise, loss and a missing meter. On modes with angular frequencies in the ratio 1, 2, 3, 4 compare the links $1+2=3$, $1+3=4$ with the same graph plus $1+1=2$. Also test all positive sum links and an externally powered swap.
2. For one doubling link use a coherent high mode of strength $\mu$ and empty low mode. Record the entire total on distinct launches before or after a resonant interaction. Use the bounded score $e^{-E/E_*}$ with independent positive calibration $E_*$. Compare also to the low mode at the same strength scored at $2/E_*$. Include a low reference scored at $1/E_*$. Use $\mu=1$ as primary, 0.25 and 3 as numerical holdouts. Derive a finite bound that allows arbitrary higher-sector conversion probabilities. Try to break it with no conversion, unrecorded work or collective gain noise. Do not assume the desired energy formula in the angular generator.
3. Standard sharp oscillator units put $\hbar\omega=E_*$ at the low frequency. A second comparator uses a gamma response with unit scale in these units and shape equal to the frequency ratio per step. Test also a unit-mean exponential per low step with its scaled copy at high frequency. Compare these with the classical deterministic energy of a calibrated wave at fixed brightness and with the same classical counter statistics followed by a noisy meter. No fitted gains. If all conversion and splitting tests can be passed at arbitrary width, abandon the inference of sharpness from these alone.
4. Simulate a real passive rotation in each fixed sector, then independently a resonant generator proportional to $a_{\rm low}^{\dagger 2}a_{\rm high}+\mathrm{h.c.}$ with single-sector transition probability $1/2$. Check two matrix methods, vacuum, zero coupling, normalization and analytic response laws within $2\times10^{-11}$. Compare high occupation cutoffs 16 and 40, bound omitted Poisson probability, and refine separately from sampling. Cross-check the gamma transform by numerical integration. Retain discrepancies. Simulate 200,000 independent pulses per setting, NumPy generator seed 261300, for the primary gamma comparison. Include all zeros, no conditioning. Numerical holdouts and broken controls are diagnostics.
5. For four primary means in $[0,1]$ take simultaneous two-sided Hoeffding intervals with total failure probability 0.01, plus a separately warranted bias budget 0.001 per mean. Use the same intervals for every contrast. Reject a joint equality only if a difference excludes zero. Evaluate power for the gamma alternative and a bound on one-step scatter using an independently justified conversion lower bound 0.45. This is a conditional design, with no laboratory data. Keep duration, frequency, gain and clock calibration separate.

## Search record

Web queries on 28 December 2026 UTC, with scholarly search at m1608–10, m1627–29, m1647–49, m1666–68, m1680–82, m1688 and m1692. Empty or irrelevant matches retained. Follow-up PDF checks above.

~~~text
m1594  site:arxiv.org "Planck" "universal" "frequency conversion" Manley Rowe relations photon energy quantum optical action universal hbar
m1595  "Planck's constant" "Manley-Rowe" explanation photon energy proportional frequency classical waves photon energy derivation quantum
m1596  "derive" "Planck's relation" photon energy proportional frequency splitting absorption additivity parametric nonlinear optics frequency conservation Cauchy
m1597  site:arxiv.org derive E=hbar omega photon energy from energy conservation frequency additivity nonlinear conversion fundamental theorem quanta
m1598  site:arxiv.org Planck constant universality fuel no interaction different Planck constants scaling physically interacting systems photon frequencies universal hbar energy gaps
m1599  "energy" "frequency" "Planck constant" derivation functional equation E(ω) from conservation frequency mixing Cauchy 2 photon transitions
m1600  "photon energy" "conservation" "frequency addition" proportionality Cauchy functional equation energy simple derivation
m1601  site:arxiv.org photon energy Planck relation derivation special relativity additivity frequency superposition energy E = h nu
m1602  site:arxiv.org "Manley-Rowe relations" nonlinear optics three wave mixing quantum Hamiltonian conservation laws energy exchange phase symmetry
m1603  site:arxiv.org "Manley-Rowe" cluster resonant triads invariants matrix classical waves conservation frequency conversion linear algebra energy action
m1604  site:arxiv.org "Manley-Rowe" independent quadratic invariants cluster graph harmonic oscillator resonant nonlinear waves additive collision invariant
m1605  site:arxiv.org quantum thermodynamics harmonic oscillator photon number energy spacing linear certification beam splitter no work passive mixing assumption Hamiltonian
m1606  site:arxiv.org passive linear optics energy conserving Hamiltonian photon number uniqueness energy expectation beam splitter additive conserved quantity coherent states
m1607  "energy conservation" "equally spaced" beam splitter excitation number conservation derivation quantum optics photon spectrum Hamiltonian
m1608  "photon energy" derivation Planck relation parametric downconversion energy conservation sum frequencies universal coefficient classical nonlinear optics
m1609  Manley Rowe invariants resonant triads Hamiltonian wave turbulence cluster graph action energy frequency
m1610  action universality Planck constant common frequency energy system interactions photon quantum of action derivation
m1611  site:arxiv.org photon number diagonal POVM energy calorimetry coherent states response energy resolution Gaussian Poisson splitting photon counting detector tomography invert probability
m1612  site:arxiv.org quantum detector tomography coherent probes energy estimation diagonal measurements reconstruction cutoff phase insensitive decoy-state coherent state bounds
m1613  site:arxiv.org reconstruct photon number yields coherent states decoy method upper lower bounds analytical arbitrary finite intensities energy Poisson weights quantum measurement characterization
m1614  site:arxiv.org classical field splitting compound Poisson energy measurement additivity detector impulse single photon resolution charge gain noise response convolution power
m1615  "photon number" "convolution" detector model independent identical photons additive detector response convolution photon number detector tomography calorimeter Poisson coherent pulses
m1616  "single-photon response" "convolution" compound Poisson detector linearity photon statistics coherent state photon number charge spectrum deconvolution calibration
m1617  "single photoelectron" compound Poisson law decompounding independent signal superposition n-fold convolution Poisson photomultiplier statistical inference photon detector
m1618  site:arxiv.org "photon counting" "convolution" response model photon number linearity bias Poisson gain photon detector transition edge sensor pulse energy shot noise
m1619  site:arxiv.org photomultiplier single photoelectron response "compound Poisson" convolution statistical model calibration charge spectrum
m1620  "divisible" "compound poisson" stochastic response calorimetric detector photon number energy splitting invariance transition edge sensor detector tomography additive independent
m1621  "beam splitter" photon number diagonal observable addition energy measurement probability transformation conservation law uniqueness Poisson response
m1622  site:arxiv.org "beam splitter" photon counting loss invariance binomial thinning independence photocounts Poisson unique probability distribution
m1623  site:arxiv.org additive observables splitting passive beam splitter conservation photon Hamiltonian Poisson distribution quantum optical power detector response POVM independent
m1624  site:arxiv.org quantum theory measurement stationary covariant energy time phase noiseless measurement repeatability energy levels outcomes POVM smearing convolution
m1625  site:arxiv.org "energy measurement" POVM laws quasiprobability thermodynamic work distribution additivity conservation repeatable sharp measurement commuting Hamiltonian
m1626  site:arxiv.org single mode energy measurements on optical coherent states nonlinear energy observable stationary passive additive splitting spectrum
m1627  photon calorimetry coherent detector tomography gain noise additive experimental single photon pulse energies convolution
m1628  quantum detector tomography photon response Poisson weighted inference finite probes detector calibration statistical stability
m1629  stochastic energy distribution for coherent photon states independence splitting response detector compound Poisson superposition
m1630  "photon energy" distribution Planck constant stochastic fluctuating photon energy "Lorentz" proportionality frequency Doppler photon Planck relation variance
m1631  site:arxiv.org stochastic Planck relation photon energies distribution conditional frequency non fixed action random hbar photon conservation Lorentz invariance Doppler
m1632  site:arxiv.org quantum theory "fluctuating Planck constant" photons energy jumps stochastic hbar conversion constraints Lorentz phase
m1633  site:arxiv.org frequency photon energy Lorentz transformation photon massless four momentum proportionality constant universality Planck relation derive Doppler ratio assumption monochromatic
m1634  "photon energy" "proportional" frequency additivity relativity Doppler boost wave-energy frequency transformation Planck-Einstein relation derivation proportional energy postulate proportional constant
m1635  site:arxiv.org Doppler effect photon energy proportional frequency relativistic derivation monochromatic pulse energy four momentum wave vector E=hν Planck
m1636  site:arxiv.org "photon" "additivity" Planck energy frequency conversion nonlinear Lorentz invariance dispersion law classical waves Manley Rowe
m1637  photon energy stochastic subordinator "Planck" "convolution semigroup" spectral energies law frequency additivity distribution survival independent optical splits
m1638  "convolution semigroup" frequency "photon energy" Lorentz law Lévy photon stochastic jump model energy quantum efficiency random energy
m1639  site:arxiv.org photons energy random variable additive frequency sum stochastic law jump distribution partitioning modes split calibration infinitely divisible
m1640  "ratio" "energy to frequency" Einstein Planck relation necessity universality light energy time scales derivation geometric phase amplitude
m1641  "energy" "photon" "Planck's constant" "frequency doubling" quantization second harmonic generation parametric down conversion Einstein derivation measured energy distribution single photons
m1642  site:arxiv.org quantum nonlinear frequency doubling "trilinear Hamiltonian" single photon coherence upconversion two photons unit probability energy conservation nonlinear optics single photon strong coupling
m1643  site:arxiv.org single photon down-conversion deterministic degenerate pair Rabi oscillation chi2 cavity second harmonic generation coupling coherent pump depleted quantum optical photon number
m1644  site:arxiv.org quantum three wave mixing single photon strong coupling second harmonic generation nonlinear Hamiltonian two-photon single transitions swap population no pump
m1645  site:arxiv.org "energy conservation" "single photon" SPDC calorimetric measurement sum frequencies one pair energy local frequency two detectors joint spectral amplitude coincidence inefficiency
m1646  site:arxiv.org parametric downconversion energy conservation per individual photon pair energy resolved synchronic calibration spectrometer coincidence calorimeter photon quantum
m1647  photon energies distribution Doppler covariance frequency doubling energy conservation quantization derivation Planck constant
m1648  quantum field energy frequency proportional E h nu derivation Relativity wave four momentum universal constant photon action law
m1649  degenerate three wave mixing cavity pump single photon two photon states quantum Rabi oscillations coherent conversion
m1650  nonnegative random variable distribution equal to mean of two iid copies constant Laplace transform Jensen characterization concentration without moments
m1651  "same distribution as" "arithmetic mean" independent copies stochastic stability positive random variable degeneracy Laplace convex Jensen
m1652  "sample mean" "same distribution" semi-stable laws mean iid nonnegative fixed points Laplace constant Jensen variance
m1653  site:arxiv.org approximate smoothing transform problem equal its average characterization probability stability Jensen gap bounded Laplace transforms independent identically distributed nonnegative variable
m1654  site:arxiv.org "1-stable" "subordinator" self similar Levy process deterministic linear drift Cauchy distribution scaling semi self similar monotone process
m1655  site:arxiv.org convolution semigroup Bernstein functions pure drift additive independent nonnegative variables scaling semi selfsimilar Levy subordinator Laplace exponent deterministic theorem concave
m1656  site:arxiv.org "semistable" subordinator "self-similar" deterministic index 1 strictly positive Levy stable processes rigidity
m1657  site:arxiv.org "Laplace transforms" concentration inequalities variance exponential transform positive random variable sharp Jensen gap Laplace tail stability
m1658  site:arxiv.org probability laws fixed point averaging stability Kolmogorov distance mean of two iid distribution sharp bound Wasserstein Laplace variance
m1659  quantitative stability of Jensen inequality variance Laplace transform exponential moment concentration two independent copy average total variation distance
m1660  "energy conservation" "measurement statistics" POVM sample energies energy transfer dependence stationarity multiply tensor product conservation distributions full counting statistics
m1661  site:arxiv.org "energy conservation" measurements energy observables measurement statistics probability distribution commuting unitaries symmetry energy spectrum independent additive energy conservation laws
m1662  site:arxiv.org time covariant energy measurement additive composition output distribution commuting POVM energy conservation quantum clocks phase reference additive energy independent probes
m1663  site:arxiv.org "collision invariants" wave kinetic equation phonons three-wave equilibrium conserved measurable functions additive connected resonances acoustic waves frequency energy
m1664  site:arxiv.org "quadratic invariants" "cluster matrix" 3-wave resonances wave turbulence generalized Manley Rowe conservation law null space
m1665  site:arxiv.org energy distribution single photon Planck constant variation energy photon stochastic hbar relative frequency Lorentz boost covariance
m1666  selfsimilar subordinator convolution semigroup discrete scale invariance fixed deterministic positive one-stable laws Laplace
m1667  distributional fixed points average nonnegative independent identical random variables equality Laplace Jensen stationary
m1668  energy conservation probability distribution additive scaling covariant quantum measurement frequencies quantum oscillator
m1669  Harper Bustamante Nazarenko quadratic invariants discrete clusters waves matrix null space arxiv
m1670  Sahoo Planck constant universality quantum Hamilton algebra tensor product quant-ph 0301044
m1671  Lévy Khintchine Bernstein function convolution semigroups theorem 5.2 Schilling Song Vondracek PDF subordinator
m1672  positive variable averaging X + X' equals 2X distribution deterministic Laplace transform fixed point theorem
m1673  stationary quantum measurement energy convolution photodetector gamma excess noise photon per event response quantum detector tomography beam splitter calibration
m1674  optical coherent detector tomography phase randomized input estimation one photon response detector performance bounds coherent amplitude finite difference exponential Taylor
m1675  site:arxiv.org photodetector tomography phase averaged coherent states measurement statistics individual photon detectors
m1676  site:arxiv.org "compound Poisson" photomultiplier response convolution one photon calibration
m1677  site:arxiv.org "distribution" "conservation" POVM energy quantum conserved quantity Noether statistical operator commuting measurement alhambra marvian
m1678  self-similar subordinators stability convolution positive stable laws Bernstein homogeneous deterministic drift theorem discrete scales
m1679  degenerate frequency doubling two photon energy distribution conservation laws gamma scale covariance distributional test probabilistic Planck constant energy
m1680  phase averaged coherent state detector tomography single excitation probabilities calibration response function weak pulses sensor tomography quantum optics
m1681  additive energy stochastic calibration quantum energy translation measurements convolution semigroup conserved quantities Planck relation
m1682  quantum optics phase randomized coherent state tomography reconstruct photon number yields nonparametric positive detector response extrapolation limit weak coherent probes
m1683  "second harmonic" "factorial moments" conservation arbitrary input Statistics photon number down conversion Manley Rowe distribution inequality energy variance
m1684  quantum optics second harmonic generation photon number distribution Fock conversion coherent input weighted transfer moments energy conservation corresponding stochastic measurement convolution
m1685  energy measurement self convolution radiation Doppler scaling "beam splitter" photon law stationarity coherent energy conservation quantum detector compound poisson
m1686  multiphoton down-conversion nonlinear beam splitter convex order Laplace transform energy distributions variance splitting Jensen single photon quality test photon energy dispersion vacuum
m1687  calorimetry single photon sensor harmonic conversion infer energy resolution thin coherent pulses doubled frequency detector single photon response self convolution passive splitting conservation variance
m1688  photonic quantum transduction harmonic generation Manley Rowe conservation higher moments photon energy distribution nonzero efficiency general input stochastic noise
m1689  site:arxiv.org "strong coupling" "single-photon" Wang two photon Fock states parametric down-conversion Rabi oscillations resonant subsequent work 2026
m1690  site:arxiv.org "quadratic invariants" harper cluster matrix 2025 triad topology invariants
m1691  site:arxiv.org "recursive quantum detector tomography" photon detector single photon response 2025
m1692  single-photon calorimetry test energy conservation distribution coherent downconversion photon number resolution energy spectrum harmonic scaling independent noise
m1693  "a simple method to find all solutions to the functional equation" Alsmeyer Mallein doi journal
m1694  Schilling Bernstein functions 2010 Theorem 5.2 subprobability convolution semigroup ISBN De Gruyter DOI
~~~

## Additional screen during analysis

After running the primary simulation, I checked the direct one-mode estimate against [Saldanha et al., NIM A (2017)](https://doi.org/10.1016/j.nima.2017.02.086), [Eqs. 7–9](https://arxiv.org/pdf/1602.03150). They recover the single-photoelectron mean and variance from compound-Poisson pulse moments with background removal. Recovering single-step response statistics without isolating individual steps is prior work. Our shorter alternative uses log Laplace transforms to estimate the variance of a bounded score under a zero-background premise. No change to the simulated sample, rule or hypothesis. Web m1695–98 and scholarly m1699–1700 on the same date.

~~~text
m1695  "compound Poisson" "Laplacian" detector calibration Poisson brightness fixed response log characteristic function single photoelectron variance exponential score self convolution
m1696  photon counter compound Poisson intensity doubling test Laplace transform jump dispersion deterministic jumps Panjer Jensen detector response calibration
m1697  distribution of photodetector pulse height single photon resolution second moment photomultiplier model independent calibration Poisson photons finite data PMT
m1698  nonparametric compound Poisson decompounding Laplace transform estimate jump distribution variance single event nonnegative detector response
m1699  quantum detector calibration phase insensitive coherent states energy variance nonlinear scaling known photon number individual measurement Poisson strength
m1700  decompounding method of moments cumulants compound Poisson log Laplace transform variance single photon response calibration photomultiplier
~~~

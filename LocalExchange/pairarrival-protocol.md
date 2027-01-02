# 89T · What can two one-photon arrivals tell us without a launch clock?

2 January 2027 UTC · [Source 6911db41](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6911db41f9c933c10f6ff0a8ac3e3ca15e141200) · [Plan](../RESEARCH_PLAN.md)

## Prior work and restricted question

Use $d$ consecutive frequencies of equal weight in one photon per arm. Compare (i) a fresh uniform time origin per photon, (ii) a common uniform origin per pair with a product preparation conditional on that origin, (iii) a fixed reference. Test if ordinary equal labels of two finite Fourier measurements recover the fourth moment of [89R](intensityfit.md), how this differs from a coherent measurement on two photons, and whether a separate local comparison can ever flag a distortion with zero chance on all aligned inputs.

* [Bartlett, Rudolph and Spekkens, Rev. Mod. Phys. 79, 555 (2007), Eq. (2.14)](https://arxiv.org/pdf/quant-ph/0610030#page=6), [DOI](https://doi.org/10.1103/RevModPhys.79.555), give the group average with no shared reference. Independent and collective averages are standard. [Davis et al., PRL 121, 083602 (2018), Eq. (2)](https://arxiv.org/pdf/1709.05248#page=2) recover spectral interference with a known shear and delay. [Bhattacharjee et al., Opt. Express, pulse-gate setup p. 4](https://arxiv.org/pdf/2408.12306#page=4), [DOI](https://doi.org/10.1364/OE.540125), also use a characterized reference. Neither scheme is a measurement on an independently dephased photon with no correlated device.
* [Heinonen, Lahti and Pellonpää, J. Math. Phys. 44 (2003), Eqs. (2), (24), (27) and canonical difference p. 13](https://arxiv.org/pdf/quant-ph/0209101#page=13), [DOI](https://doi.org/10.1063/1.1534383), already give the covariant difference of two canonical phase measurements. Restrict to a finite frequency grid and compare exact sampled probabilities with a continuous density. A finite bin of a time tagger is a different measurement.
* [Liu and Helmy, npj Quantum Inf. (2020), Eqs. (3–5)](https://arxiv.org/pdf/1912.11505#page=2), [DOI](https://doi.org/10.1038/s41534-020-00293-y), give joint sum-frequency and relative time detection in an ideal broadband limit. [Merkouche, Thiel and Smith, PRA 103 (2021), Eqs. (19–21)](https://arxiv.org/pdf/2101.06360#page=4) give a weighted two-photon effect. Equal microscopic amplitudes do not mean equal probabilities for every normalized sum direction. See also [89N](joinpair.md) on the allowed directions and their rank.
* [Bhat, Int. J. Quantum Inf. 4 (2006), Theorems 1–3](https://arxiv.org/pdf/quant-ph/0409032), [DOI](https://doi.org/10.1142/S0219749906001797), already gives the exact complementary subspace for arbitrary numbers of systems, its absence of product vectors and the geometric progressions on the other side. [Chefles, PRA 69 (2004), theorem on p. 3](https://arxiv.org/pdf/quant-ph/0302066#page=3), [DOI](https://doi.org/10.1103/PhysRevA.69.050307), gives the local unambiguous detection condition. [Oszmaniec and Kuś, J. Phys. A 45 (2012), Eq. (5)](https://arxiv.org/pdf/1111.1005#page=5) use a related two-copy projection for highest-weight coherent states with a different orbit. The zero-error obstruction here is prior mathematics.

Search covered clocks, optics, phase observables, quantum state testing, unextendible product systems and later citations. Public texts, snippets and cross-references only. The proposed addition is a finite comparison on identical preparations with [89S](brightlimit.md) and an explicit outcome model. No priority claim for twirling, the subspace, a coincidence scheme, or the projector.

## Registered test

For $L\ge 2d-1$ labels compare the finite Fourier collision probability with $J/(Ld^2)$ using independent calculations in the time basis, the sum-frequency basis, and by averaging density matrices over a complete grid of common or independent phases. Test all signs through eight tones, an explicit unknown common offset, a quadratic phase, random phases, relative jitter and a held-out 31-tone band. Assess the coherent pass projector and a nonconstant efficiency control. Test aliasing at $L=2d-2$, identical single-arm marginals, nonflat spectra, and a correlated source control. Absolute tolerance $10^{-9}$ after normalization, grid refinements separately from Monte Carlo. NumPy seed 89020.

Primary operational contrast uses $d=3$, $L=5$, phases $(1,1,1)$ versus $(1,1,-1)$, one common random origin per trial, independent preparations given that origin, 4,000 independent launch attempts per setting. Test a positive difference in **unconditional equal-label double tags** at one-sided 0.005 by a Hoeffding bound for the difference. Give a symmetric bound on the discrepancy from the calibrated prediction. Reserve 0.005 for the latter two-sided comparison. No discarding losses. Efficiency 0.70 independently per arm, random false tag probability 0.001 on a miss, one retained label per arm. Allow an adversarial 0.005 fraction of out-of-model launches per setting plus 0.002 absolute calibration error per setting, both in probability units. Report no, single and double tags. One fixed gate per trigger with recovery before the next. All other patterns diagnostic. This is a conditional design, no hardware observations.

## Search log

~~~text
site:arxiv.org quantum clocks frequency comb single photons spectral phases absolute time reference absence twirling time translation two copies quantum state relative phase common frame
site:arxiv.org quantum resource theory of asymmetry multiple copies lack common time reference operational twirling local phase coherence activation two copies no shared phase
site:arxiv.org reference frame alignment particle number superselection rules collective U(1) twirling two copies relative phase single photon
site:arxiv.org time reference measuring coherence single photon sum frequency projection onto superposition of all frequency pairs symmetric frequency bins two single photons
site:arxiv.org energy frequency bin encoded photon sum frequency generation bright state projector Bell measurement relative time total energy coincidence
site:arxiv.org two single photons joint detection projected sum frequency generation total frequency equal superposition frequency bins upconversion energy time entanglement Bell measurement
site:arxiv.org verification quantum clock pure states time translation twirl orbit testing unknown shift two copies projection symmetry total energy additive
site:arxiv.org clock free single photon arrival time spectral amplitude tomography characterization reference photon direct single-photon phase spectral shear
site:arxiv.org nonlinear function of single photon state copies time translation covariant measurements clock reference Fourier phases twirling conserved charge unknown delay
site:arxiv.org testing orbit property quantum state verification group twirling orbit tensor power invariant projector one-sided error subgroup entanglement
site:arxiv.org measuring moment of probability distribution interference phase estimation purity with independent copies randomized time reference inverse participation ratio coherence
site:arxiv.org single photon pulse temporal shape phase tomography using two photon interference unknown reference arrival time spectral phase single photons autocorrelation
site:arxiv.org single-photon autocorrelation second-order temporal phase two synchronized copies time difference intensity fourth moment quantum state autocorrelation single photons
site:arxiv.org single photon pulse characterization autocorrelation without reference pulses Hanbury Brown Twiss two photon spectral phase retrieval FROG
site:arxiv.org "spectral phase" "copies" time frequency entangled photons self referenced second order detection autocorrelation intensity arrival time difference
site:arxiv.org quantum state testing orbit membership with perfect completeness project onto span of tensor powers optimal one sided test
site:arxiv.org optimal one-sided tester for property of pure quantum states span tensor powers property testing perfect completeness polynomial tester
site:arxiv.org quantum property testing orbit spin coherent state tester two copies projection highest weight product states symmetric irreducible representation
site:arxiv.org testing generalized coherent states purity projection two copies Veronese variety coherent state membership
site:arxiv.org U(1) superselection rules coherences adjacent number sectors detected two copies single particle coherence bound activation distinguishability twirl collective reference frame
site:arxiv.org two copies group averaging translation invariant inference orbit recovery spectra unknown shifts independent common quantum tomography random translations moments phases
site:arxiv.org quantum orbit recovery phase estimations quantum multi reference alignment sample complexity covariant time transfer unknown origin coherence two copies
site:arxiv.org "frequency-bin" "sum-frequency generation" quantum coherent projection Bell state measurement photon pairs time difference entanglement coherent mode normalization
site:arxiv.org time frequency Bell measurement upconversion frequency sum difference two single photons spectral phase 2026 collective measurement joint projection frequency anticorrelated states
site:arxiv.org "frequency sum" "time difference" single photons sum frequency detection "Liu" "Helmy" 2025 2026 projection
site:arxiv.org "single photon" two copies time of arrival difference timing detector autocorrelation single-photon pulse shape arrival difference common delay
site:arxiv.org photon timing statistical measurement canonical time observable phase POVM absence of clock relative time quantum synchronization clocks time translations
site:arxiv.org upper bound on two photon absorption separable product two photons entangled Schmidt modes temporal projection single quantum pulse time bandwidth
site:arxiv.org identical photon pulses unmeasured spectral phase common reference optimum projection unknown delay time shift group invariant single photon density matrix
site:arxiv.org "twirling" "no external" time-energy phase time distribution relative clock photon generalized entanglement time translation quantum resources
"perfect completeness" "span" "copies" general pure quantum states one-sided property testing project work Harrow Montanaro
site:arxiv.org "span" "perfect completeness" optimal tester k copies property testing pure quantum states subspace spanning project onto
site:arxiv.org "optimal" "perfect completeness" tester pure states k copies projection symmetric subspace property testing Slater determinant span product quantum testing
site:arxiv.org orbits of coherent states project symmetric copies nonclassicality generalized coherent states simple tensors projector Oszmaniec Kus convolution
site:arxiv.org "two copies" quantum coherence relative phase phase-estimation average two copies shared unknown phase superselection Bartlett
site:arxiv.org "common" phase twirling statistical mixtures unknown phase laser reference tensor copies de Finetti photon time translation
"Joint measurement of time-frequency entanglement via sum frequency generation" journal Liu Helmy citation DOI
"frequency comb" "sum-frequency" single photons joint pulse shaper temporal focusing conversion maximization time frequency Bell state Schmidt modes coincidence autocorrelation
site:arxiv.org sum frequency projective "frequency bins" "Bell" temporal profile experimentally sum time entanglement energy joint measurement frequency 2026
site:arxiv.org spectral phase shifted photon arrival times relative difference frequency time sum photon POVM twirling lack clock alignment reference single-photon sampling
site:arxiv.org "two-photon" "sum-frequency generation" quantum frequency comb phase spectral correlations POVM joint measurements phase matching 2025
site:arxiv.org "single-photon" "phase" common delay pulsed photon tomography spectral overlap characterization equal time coherence quantum frequency bins
site:arxiv.org quantum property testing affine Fourier phases "two copies" phase states complex Hessian tensor cyclic linear characters U2 BLR
site:arxiv.org quantum U2 norm testing stabilizer Fourier phases tensor copies property tests discrete fourier state affine linear phase
site:arxiv.org "two-copy" tests autocorrelation of quantum states diagonal phase states shifted frequency spectrum Fourier phases reference-frame independent testing
site:arxiv.org two independent single photons discrete time bins same slot arrival probability inverse participation ratio source temporal phase pulse delay distribution purity autocorrelation collision estimator
site:arxiv.org number phase Pegg Barnett quantum reference relative time canonical phase POVM relative phase difference total number projector two oscillators covariance
site:arxiv.org time difference POVM relative phase observables "canonical" "phase difference" Lahti quantum clocks absolute phase distribution
site:arxiv.org joint arrival time time difference total frequency sum POVM photon Cherenkov Helmy quantum phase joint measurement discrete finite dimensional time domain time bin
site:arxiv.org single photon inverse participation ratio temporal probability distribution identical single photons fourth moment collision probability detector wavepacket time bins independent readings
site:arxiv.org frequency bin discrete Fourier comb joint temporal probability correlations two photons relative times entanglement time resolved biphoton frequency comb 2025 2026
site:arxiv.org time averaging arrival event coincidences HBT single photon density coherence identical copies joint arrival photon pair distribution independent Fourier phases
site:arxiv.org "phase difference" "canonical phase observables" number sum relative phase Pegg Barnett complementarity optical phase 2002
site:arxiv.org single photon chronocyclic tomography temporal Q interferometer reference sum frequency spectral phases delay "Davis" 2025
site:arxiv.org "frequency-bin" "time" joint spectral marginal Fourier transforms joint photon time Kraus sum-frequency mode weighting Merkouche 2025 2026
site:arxiv.org test unknown distribution collision estimator probability norm L2 uniformity sample optimal quantum identical phase measurements Renyi entropy
site:arxiv.org characterizing photon temporal coherence with second order autocorrelation coincidences time delay probability self referenced quantum temporal coherence photons spectral phase cancellation
site:arxiv.org "phase difference" two mode relative phase phase observables number sum coefficients matrix equal superpositions beam splitter probability phase canonical
site:arxiv.org maximal completely entangled subspace no product vectors diagonal sums zero Bhat Vandermonde vectors convolution
site:arxiv.org Bhat maximal completely entangled subspace indistinguishability unambiguous LOCC detection necessary sufficient support product vectors no product
site:arxiv.org local unambiguous discrimination entangled subspace product vectors complement Chefles conclusive detection separable mixed states
site:arxiv.org "maximal completely entangled subspace" "Bhat" local indistinguishability orthogonal complement unambiguous mixed states product sets
site:arxiv.org "completely entangled subspace" unambiguous discrimination UEB nonlocality mixed states partial transpose algebraic geometric support
site:arxiv.org sum convolution totally entangled subspace minimum overlap product vectors geometric entanglement of Bhat subspace lower bound
site:arxiv.org "Bhat" quantum "product vectors" projector gap unextendible product basis minimum overlap convolution geometric measure
site:arxiv.org completely entangled subspace quantitative gap geometric entanglement polynomial multiplication anti-diagonal shifts Vandermonde matrix subspace
site:arxiv.org local quantum state verification perfectly complete pure states LOCC subspace verification separable entangled subspace effect support orthogonal complement
site:arxiv.org "subspace verification" LOCC entangled subspace complement has no product state separable unextendible verification local operations
site:arxiv.org reverse product inequality unit circle l2 norm polynomial convolution sharp bounds Mahler factor coefficient norm factor inequality
site:arxiv.org multiplicative reverse Young inequality convolution of sequences support finite signals l2 product lower bound phase retrieval polynomial multiplication Bombieri
"product of polynomials" "norm" L2 lower bound convolution coefficients multiplication L2 unit circle sharp Mignotte Mahler
~~~

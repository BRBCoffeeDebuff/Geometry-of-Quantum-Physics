# 40R · Can a finite list of correlations force a whole payment?

29 December 2026 UTC · [Source 6d61cf5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6d61cf561a01d31a49b47d2b86c826b5d70303e5) · [Plan](../RESEARCH_PLAN.md)

## Question

Read [40O](fraction.md) and [40Q](sheettime.md). Replace the assumption of discrete shares by a bound on the number of independent product terms in the **pure joint wave** of the two output systems. Can the same energy-conserving conversion allow partial payment at two different incident quadratic phases? Is a finite precision version observable? Keep the source action, any preferred basis, any finite memory claim and the production of a single record separate from the mathematical question.

## Previous work and remaining difference

* The optical effect is established. [Bell et al., Eqs. (8)–(9), Fig. 2](https://arxiv.org/pdf/2007.00441#page=3) ([journal record](https://pubmed.ncbi.nlm.nih.gov/33182898/)) induce the cross phase by pump chirp and see it in multi-photon interference. [High-purity design, Fig. 5](https://arxiv.org/pdf/1807.01015#page=6) studies chirp and purity numerically. [Intensity interferometry, Fig. 3](https://arxiv.org/pdf/2107.06244#page=4) measures the phase directly. [Eq. (28) of this source analysis](https://arxiv.org/pdf/0904.3923#page=5) gives visibility equal to purity for identical heralded photons, inverse to the effective mode number. These works already explain why a spectral intensity plot misses phase correlations.
* [Minimum entangling power, Theorem 26](https://arxiv.org/pdf/1210.1296#page=13) studies generic **finite-dimensional** unitaries with a Schmidt rank criterion. [Subspace bounds, Proposition 6](https://arxiv.org/pdf/0706.0705#page=2) likewise concern finite-dimensional matrices. [Shirokov, §1](https://arxiv.org/pdf/1110.4363#page=2) distinguishes pure-state Schmidt rank and mixed-state Schmidt number in infinite dimensions. Here we ask about one specified continuous multiplication operator, two arbitrary finite ranks, and the cost of approximate low rank.
* [Kronecker characterization, Theorem 2.1](https://arxiv.org/pdf/1701.05805#page=5) concerns finite-rank Hankel structure. A fixed response multiplying the incoming spectrum may have arbitrary dependence on **both** outgoing energies. [HRT, Theorems 1.1–1.2](https://arxiv.org/pdf/1609.08230#page=2) concern finite time-frequency translates of one function. Our slice spaces can be different. Treat analytic Gram determinants, oscillatory decay, Plancherel and Schmidt approximation as standard.
* Screened entanglement of continuous gates, dispersion and later optical characterizations, bounded-rank subspaces, phase-independent witnesses, covariance and finite-rank kernels. The comparison to check is a two-input prohibition for a single broad continuous output plus a quantitative bound using the two marginal spectral densities. Searches used public papers, manuscript versions, bibliographic entries and snippets. Forward citations incomplete. No claim of priority.

## Tests set before calculation

Use nonnegative angular frequencies in units of a calibrated rate $\Omega$. Require a fixed linear isometry intertwining input total frequency with the sum on two distinct outputs. Compare inputs related by $\exp[it(E/\Omega)^2/2]$ at $t=0,16\pi$. For a nonzero partial sector assume two absolutely continuous coordinates, no hidden source of energy and no omitted entangling bath. Test a mere linear phase, an exact energy lattice, a precompensating response and one input alone. Check whether the purported finiteness follows from a finite number of ports, bounded energy, or finite accuracy.

Compare the exact ranks and a finite test using purity. In units $\Omega=1$ take the reference $f(E)=\sqrt E e^{-E/2}$, unit flat share amplitude on $(0,1)$, no empty branch. More broadly test a reference partial output with rank at most two and both marginal probability densities bounded by one at zero chirp. Seek a bound after chirp with no fitted phase. A simple comparator is a rank-at-most-two pure output at the chirped input. Directly combine the first ports of two independent identical preparations on a balanced splitter, checking the other ports for one excitation each. Score a valid fourfold coincidence as one and all other launches as zero. For a one-sided primary comparison use ideal deterministic pair production for power, total systematic bias 0.01 in mean score, size and miss at most 0.01 by Hoeffding at the midpoint of the conservative limits. Report calibration and pair loss separately. No postselection.

Compare analytic integrals with direct sampled spectra, independent integration of the exchange signal and a deliberately aliased grid. Vary cutoffs independently, seek $10^{-6}$ accuracy on refined reference calculations and retain failures. Hold out $t=3.5$, a prechirped input and a two-component reference. Quantum comparator is ordinary coherent frequency conversion and two-copy interference. A joint classical amplitude obeys the same rank mathematics, with no automatic four-click prediction.

## Queries

~~~text
1 site:arxiv.org finite Schmidt rank biphoton amplitude exact infinite spectral entanglement sum frequency compact support phase matching entangled photons Schmidt number bandwidth energy conservation
1 site:arxiv.org parametric down conversion Schmidt number spectral entanglement lower bound pump bandwidth joint spectral amplitude frequency anticorrelation phase matching dimension
2 site:arxiv.org exact biphoton Schmidt rank finite rank photons sum frequency product analytic theorem separability sum and difference frequency gaussian beam splitter factorability
2 site:arxiv.org finite Schmidt rank beam splitter general theorem nonclassicality entanglement infinite Schmidt rank polynomials quantum optics boson
3 site:arxiv.org conservation energy finite Schmidt rank scattering quantum field theory no particle production factorization entangling power continuum S matrix
3 site:arxiv.org finite rank Hankel kernel f(x+y) weighted Hankel product finite rank theorem continuous truncated correlations Kronecker
4 site:arxiv.org energy conservation continuous vacuum excitation covariant quantum channels dilation affine isometry tensor product Clebsch Gordan Schmidt rank wavelets
4 site:arxiv.org time translation covariance quantum energy entanglement exact no broadcasting coherence continuous spectrum symmetric transformations clock synchronization bipartite
5 pump chirp spectral entanglement photon pairs Schmidt number purity increases quadratic phase sum frequency energy anticorrelation same joint spectral intensity hidden entanglement
5 site:arxiv.org pump chirp Schmidt number degree spectral entanglement two photon pulse quadratic spectral phase continuous variables purity
6 site:arxiv.org controlled phase gate continuous variables product wavefunction entanglement capacity shear Schmidt coefficients entropy strong coupling asymptotic purity Riemann Lebesgue
6 site:arxiv.org purity decoherence asymptotic quantum entanglement continuous spectrum cross Kerr interaction H=A tensor B limit phase ultrafast oscillatory
7 site:arxiv.org controllable spectral entanglement two photon pure phase chirp Schmidt number pump dispersion biphoton frequency resolved measurement phase 2025
7 site:arxiv.org time frequency entangled photon chirp phase Schmidt entanglement purity upper bound arbitrary amplitude ultrafast parametric down conversion Hong Ou Mandel
8 site:arxiv.org spectral entanglement phase sum pump chirp HOM experiment hard to detect same spectral intensity four photon interference measuring heralded single photon purity temporal modes
8 site:arxiv.org quantum entanglement entropy diverges continuous variables diagonal Hamiltonian pure dephasing strong coupling entangling power time typical rank almost every
9 site:arxiv.org operator Schmidt rank linear transformations product states preserve finite Schmidt rank continuous variables decomposable tensors product vector subspace entanglement generating unitary
9 site:arxiv.org bounded rank infinite dimension continuous family moment phase matrix rank algebraic variety bipartite quantum exact Schmidt rank
10 "pump chirp" purity Schmidt number chirped phase correlations downconversion spectral entanglement analytic arbitrary functions Gaussian pump phase web
10 "Diagnosing phase correlations" pulse shaper chirp recent spectral entanglement pump exchange Hong Ou Mandel 2025 single photon sources
11 site:arxiv.org continuous variable evolution entanglement Schmidt rank arbitrary initial state coupled Hamiltonian position position multiplication purity asymptotic interaction diverges entanglement semiclassical Schmidt spectrum
11 site:arxiv.org phase only entanglement temporal continuous Schmidt rank infinite for almost every parameter controlled-Z continuous variable rank two-body gate spectra
12 site:arxiv.org energy conservation bipartite continuous multiplication joint frequency eigenstates exchange phase chirp Schmidt number finite bound frequency anticorrelation thin diagonal bandwidth purity
12 site:arxiv.org Schmidt rank wavefunction generic infinite continuous time exponential shear phase almost every state analytic minors von Neumann entropy conservation
13 finite dimensional subspaces modulation intersection multiplication by exponential almost every frequency linearly independent translates modulations HRT theorem Gram determinant
13 site:arxiv.org linear independence functions concentrated finite rank e^(i xy) finite rank product function modulation subspace independence finite-dimensional HRT almost all frequencies
14 "finite Schmidt rank" "controlled" phase gate spectral phase continuous variables infinite Schmidt rank correlations chirp nonlocal unitary
14 finite rank modulation kernels "finite rank" integral operator chirp e^(ixy) entangled continuous multiplication exponential destroys separability
15 site:arxiv.org entropic uncertainty relation entanglement two different tensor decompositions complementary bipartite purity product sum bounds mutually entangling gates
15 site:arxiv.org universal entangler any product state entangling power minimum Schmidt rank unitary continuous-variable maximal entanglement of bipartite transformations
16 site:arxiv.org pure entanglement two copies Hong-Ou-Mandel visibility identical input purity swap single photon reduced state pair Schmidt number inverse purity Eq measured mixed states
16 site:arxiv.org entanglement lower bound pure biphoton spectral purity two copy measurement without postselection simultaneous photons swap purity relation Schmidt rank
17 site:arxiv.org phase-only entanglement purity change two possible quadratic phases unknown pump optimizing hidden spectrum model independent joint spectral intensity chirped photon purity bound
17 site:arxiv.org preventing finite rank universal entangler L2 integral operator multiplication e^{ixy} continuous Fourier quantum information Schmidt rank sum
18 continuous variable entangling power Schmidt rank lower bound controlled phase gate continuous Fourier kernel purity rank product Schmidt coefficients bound marginal density
18 site:arxiv.org entanglement uncertainty principle Schmidt rank subspace bounds purity product integral Fourier bipartite unitary entangler maximal mixing
19 site:arxiv.org Fourier controlled phase gate Schmidt number product bound entangled orbital angular momentum nonlocal phase Schmidt rank diffraction phase strength purity reduced density matrix supremum
19 site:arxiv.org uncertainty relation between entanglement bases product entanglement two factorizations nonlocal gate maximal marginal density operator Schmidt rank Fourier
20 site:arxiv.org temporal mode number dispersion pump chirp purity bound marginal spectral density inverse temporal width Fourier transform two chirps entanglement measurement Schmidt modes
20 site:arxiv.org entanglement power infinite dimensions controlled phase CV quantum gates universal entangler separable Schmidt rank completely entangled subspace minimum product state output rank
~~~

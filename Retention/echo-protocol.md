# 31P · Can a flash and a spectrum both miss a delay?

28 December 2026 UTC · [Starting commit 8ead024](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8ead024d65484a162acdd2ab39914069b96b5e86) · [Previous boundary test](surface.md) · [Earlier arrival problem](../WaveHistory/arrival.md)

## Literature checkpoint

The narrow claim concerns a **device** measured at each frequency plus an impulse intensity record. Ask how much freedom remains in the temporal response, which additional two-frequency records resolve it and how few time slots suffice for a change. Compare a phase-only control with the same fastest time, transmission, polarization response at each frequency and impulse probabilities. Account for rejected energy.

* [Åberg, Annals of Physics (2004)](https://doi.org/10.1016/j.aop.2004.04.013), [gluing manuscript, Prop. 3, Eqs. (4)–(5)](https://arxiv.org/pdf/quant-ph/0302182) and [single-particle interference](https://arxiv.org/pdf/quant-ph/0312132), abstract and §II. A contraction connecting two sets of Kraus operators is extra information. The two operations in isolation do not fix their interference. They need not correspond to samples of a common causal filter.
* Closest general result is [Hasenack and Škorić, October 2026 preprint](https://arxiv.org/pdf/2610.32823), Corollaries 4.20–4.21. A causal frequency multiplier with a positive analytic kernel has a minimal representation and a related output spectrum. The two-frequency kernel and uniqueness of the minimal dilation are prior. [Guţă and Yamamoto](https://arxiv.org/pdf/1303.3771), Theorem 3.1, treats minimal passive linear quantum models with known transfer functions up to a unitary equivalence. Intensity records are weaker.
* [Bechhoefer, Am. J. Phys. (2011)](https://arxiv.org/pdf/1107.0071), pp. 3–4, delayed and all-pass responses. [Heebner et al., JOSA B (2004)](https://www.hajim.rochester.edu/optics/sites/boyd/assets/pdf/publications/Heebner_JOSAB_04.pdf), Fig. 2(a,b), shows a flat transmission and variable delay in a circulating cavity. [Patel and Michielssen](https://arxiv.org/pdf/2003.06985), §II and Eq. (1), and [lossy generalization](https://arxiv.org/pdf/2206.01403), one-port discussion, distinguish group delay, scattering and energy. [27E](../WaveHistory/range-proof.md) already uses delay operators on known filters with different input pulses. Phase-blind intensity by itself would be an old objection.
* [Ephremidze, Transactions of A. Razmadze Mathematical Institute (2017)](https://doi.org/10.1016/j.trmi.2016.12.004), [manuscript Theorems 1–2, (6),(16)](https://arxiv.org/pdf/1610.06310), gives a genuine earliest cumulative energy law for a minimum-phase factor at fixed spectrum. [Rank-deficient polynomial factorization](https://arxiv.org/pdf/1008.3122), Theorem 1. These concern which responses are possible. A physical selection of the earliest needs evidence.
* [Rectangular lossless filters](https://arxiv.org/pdf/1410.0280), Theorem 3.1 and Cor. 3.6, known factorization and parametrization. [Quantum walk with nonlocal initial data](https://arxiv.org/pdf/quant-ph/0602188), Eqs. (1)–(3), established sensitivity to initial wave phases in a walk. [Frequency-bin interference](https://arxiv.org/pdf/1709.05274), Fig. 1 and discussion, illustrates measurement by coherently overlapping optical frequencies. The [Pauli problem](https://arxiv.org/pdf/1401.1481), introduction, also concerns incomplete phase retrieval from two intensity records.
* Screen included impulse autocorrelation, Gram matrices, complementary codes, polarization and finite walks, and recent causal-channel and optical-memory work. Some records were only available in index, abstract or manuscript form. No priority claim for filtering, the two-frequency description or a small example. Focus on the minimal support, exact compatible set and a prospective all-launch check under the specified data.

## Frozen comparison

* Use causal time slots one nanosecond apart. Include a measured common baseline of five slots and a synchronization reference at the input. Use a loss splitter of intensity transmission .8 before the device, collect all surviving paths but leave the path label unread, and keep polarization available. Make the device independent of polarization. Compare arbitrary finite, static, lossless vector filters after the loss splitter with a common scalar frequency response in intensity. Read a single impulse histogram as well. Check one, two and three consecutive taps, in particular weights (1/4,1/2,1/4). Distinguish phase information from a shortest time. Do not assume a unique microscopic realization.
* Start with a coherent pair of tones separated by one quarter of the sampling rate, then change the frequency origin. Compare with a single flash, two equal adjacent flashes of relative phase 0 or π/2 and held-out phases π and .73. Use two balanced splitters with a delay on the second rail after each, with the same phase on the two delay elements. Compare settings 0 and π. Hold out .61 radians. Check the deliberately incoherent control and nonideal coupling. Use direct path evolution and independent Fourier propagation, with grid refinement including wraparound. Tolerances $10^{-9}$ identities and $10^{-6}$ refined differences. A zero-duration impulse stands for an orthogonal input time mode.
* A rule given only the shortest propagation time, the separate-frequency polarization operations and the impulse histogram predicts no control dependence at fixed preparation if those records agree. Compare conventional wave intensities and standard one-photon detection for the same experiment. Keep every trial. Use a single test of the **second reachable slot** on an equal, in-phase double flash. At 1024 independent launches per setting reject the invariant rule if the absolute unconditional probability difference exceeds .20. Permit at most .03 absolute systematic shift per setting. Require size below .01 and miss below .05 against the ideal coherent model with these errors. Require external validation that unmeasured imperfections cannot drive the null contrast beyond the allowance. Simulate 1024 and 16384 launches with seeds 3116001–2 and simultaneous 99% binomial checks. Other settings are diagnostics.

## Search ledger

~~~text
n6267  polarization transfer depolarizing medium two frequency cross spectral density Mueller Jones path delay mutual coherence time dependent polarimetry broadband hidden spatial modes
n6268  polarization transformations Wolf two frequency coherence matrix spectral polarization spectral density channel pulsed polarization two-frequency Jones matrices time resolved Mueller polarimetry incoherent paths delays
n6269  frequency dependent scattering matrix principal modes Wigner Smith group delay eigenvalues pulse multimode optical fiber stored energy transmission matrix causality
n6270  pulse delay interferometric phase invisible polarimetry all pass cavities minimum phase Kramers Kronig inner factor group delay time delay stored energy optics
n6271  quantum channels superposition gluing different frequencies Kraus cross terms paths Sjöqvist Oi interferometry channel coherence unobserved environment
n6272  gluing quantum channels energy-preserving frequency off diagonal time bin coherent control Stinespring interferometer channel phases
n6273  Erik Sjöqvist Johan Aberg gluing completely positive maps coherence two subspaces proposition gluing matrix quantum interference DOI
n6274  minimum phase energy delay theorem Robinson Wiener Masani spectral factor vector minimum delay allpass passive systems theorem Hardy matrix optics
n6275  polarization "two-frequency" "Mueller" pulse time-domain Mueller matrix time-resolved polarimetry delay Jones matrices absolute phase reference interferometry measurement wavelength
n6276  Gires Tournois all-pass interferometer phase group delay dispersion intensity unchanged optical pulse Kramers-Kronig minimum phase time delay spectral phase Bode
n6277  Wigner Smith lifetime matrix stored energy optical cavities electromagnetic scattering theory Patel Michielssen Smith network group delay relation dwell time correction self interference
n6278  Spectral interferometry differential group delay Jones matrix frequency dependent global phase ambiguity temporal polarization optical phase reconstruction all pass device 2025 2026
n6279  time resolved Mueller polarimetry broadband spectral correlation polarization phase response pulsed scattering ballistic light frequency domain 2026
n6280  Johan Aberg Gluing completely positive maps transformation interference interferometer subspace preserving gluing matrix
n6281  minimum phase system minimum delay energy delay theorem Robinson operator factorization Hardy matrix causal min phase group delay
n6282  Wigner Smith time delay matrix electromagnetics Patel energy integral lossy dispersive delay energy scattering decomposition
n6283  optical transmission time delay group delay stored energy cavity reflection Smith scattering dwell self interference one port allpass pulse interferometer
n6284  time resolved Mueller matrix polarization light propagation media temporal response transmission matrix monochromatic frequency broadband two-frequency coherency optical experiments
n6285  On matrix generalization Robinson energy delay theorem Ephremidze DOI inner outer energy minimum phase theorem continuous time 2017
n6286  Gluing of completely positive maps Aberg Annals physics 2004 DOI Operations and single particle interferometry
n6287  proper delay optics one port resonator Gires Tournois equation unit modulus frequency response phase shift group delay equation optical all pass resonator
n6288  ultrafast Mueller polarimetry polarization time resolved Jones matrix relative spectral phase polarization spectroscopy delay measurements optical transmission matrix spatial modes multispectral correlation 2026
n6289  causality timing dilation time-energy scattering coherent control environmental modes interferometry path delay superposition two frequencies paired coherence delay spread depolarization Jones
n6290  minimum phase delay physical impulse response all pass group delay Kramers Kronig Bechhoefer 2011 zeros minimum phase upper half plane
n6291  spectral transmission matrix ultrashort laser pulse through scattering medium unknown spectral phase spatially averaged calibration spatio-temporal focusing time reversal reference
n6292  minimum delay causal spectral factor positive matrix maximum energy prefix all input sequences matrix outer right inner coisometry Wiener Masani rank deficient Hardy filters
n6293  operator valued causal spectral factorization nested time projections maximal outer factor matrix minimum delay past energy causal full matrix inequality Loewner
n6294  rank deficient spectral factorization rational matrix positive unit circle rectangular outer factors Wold deterministic innovations Wiener Masani theorem polynomial degree inner
n6295  quantum channels causal transfer frequency resolved Mueller spectral factorization Choi matrix causal completely positive impulse response outer spectral factoring passive dispersion gain rank
n6296  waveforms arrival time matrix minimum delay causal optical propagation minimum phase Wigner Smith delay operator bound causal scattering all pulse
n6297  quantum link two frequencies Kraus representations phase freedom coherently superposed channels causal pulse arrival cross-spectral density spectral factorization optical
n6298  generalized energy delay theorem MIMO strongest minimum phase cumulative prefix positive semidefinite matrix time domain FIR precoding all inputs
n6299  Wiener Masani matrix function energy delay matrix spectral factorization sharp positive definite causal all-pass prefix minimum delay optimal matrix Loewner phase Wilson Robinson 2026
n6300  optical passive system Jones Mueller "spectral factorization" causal least delay matrix impulse transfer frequency Jones ensemble absolute phase
n6301  theorem rank deficient matrix spectral factorization optimal rectangular matrix rank deficient polynomial DOI Ephremidze Lagvilava
n6302  Zames matrix inner outer factorization scattering matrix minimum time-delay positivity Wigner Smith passive pulse causal filter positive contractive optical
n6303  Bode phase relations Kramers Kronig zeros Bechhoefer Am J Physics all-pass delay article arxiv
n6304  complementary Golay pairs two path pulse equal tap intensity impulse response paraunitary hidden polarization allpass time delayed pulse two delay Hadamard walk optical depolarizing
n6305  discrete time quantum walk split step two Hadamard path input adjacent initial states relative phase single photon time bin coherent distribution loop delay time multiplexing quantum optics
n6306  Haidinger two-frequency channel coherent time stationary quantum gluing temporal interference equal frequency Mueller Kraus incoherent hidden delays wave packets optical time bins
n6307  polarization mode dispersion cascaded two rotated birefringent plates delay line impulse response degenerate path phases identical intensity hidden ports propagation lossless
n6308  minimal Stinespring isometry kernel Gram matrix Kolmogorov unique up to constant unitary time dependent quantum optical decoherence channel
n6309  frequency bin single photon coherence phase measurement comb two frequencies electro optic Ramsey frequency beamsplitter experiment pulse shaping 2026
n6310  Golay complementary sequences optical pulse interleaving orthogonal polarization pair constant spectrum paraunitary constant total intensity matrix complementary pair recursion
n6311  two cascaded balanced Mach Zehnder unequal delay time bins three time slots single photon quantum walk interferometer delayed choice polarization walk phase input time slots interference
n6312  stinespring representation unique up to unitary minimal dilation quantum channel Kraus equivalence theorem 2.22 Watrous PDF
n6313  Spectral temporal equivalence passive quantum delay lines quantum memory shift register storage path delay constrained stationary electromagnetic circuit all pass pulse reshaping
n6314  "time-invariant causal" quantum channels scattering transfer information cross frequencies entanglement all pass analytic Kraus frequency preserving delay 2026 optical linear filters spectral factor minimum
n6315  "time-invariant causal quantum channels" McMillan spectral factor energy delay analytic Stinespring amplitude minimum arrival probability pulse
n6316  quantum walk time bins two position initial states phase coherent first sites Hadamard bias interference position input initial position delocalized phase asymmetry accessible probabilities
n6317  Klein polarization time bin delay single frequency identical Mueller matrices correlation time measure same impulse response optical scattering memory spectral degree coherence Jones stationary
n6318  quantum inverse problem time-invariant passive linear quantum system transfer function identifiable up to unitary equivalence quantum storage delay network passive Guţă Yamamoto
n6319  paraunitary FIR vector three coefficient length 3 matrix lossless two-channel vector constant norm autocorrelation Gram matrix classification filter bank Schur polynomial first last orthogonal degree two Golay pair complex
n6320  degree 2 FIR lossless vector paraunitary impulse response first last orthogonal triangular unitary lattice Vaidyanathan cascade filter banks length three
n6321  phase retrieval unitary transfer matrix power spectrum time intensity Gram matrix off-diagonals low rank temporal phase retrieval Pauli problem mixed states diagonal time frequency tomography lag length three
n6322  minimum number frequencies spectral coherence interferometry three tap autocorrelation energy identical time and Fourier intensity Gram positivity disk phase retrieval time delay optics
n6323  quantum walk 2 steps 3 slots initial superposition consecutive position initial state effect input phase nearest temporal site on time-bin distribution two Hadamard rotations probabilities
n6324  Gram spectrahedra trigonometric polynomial sums diagonal Fourier coefficients sum-of-squares rank Gram matrix phase retrieval Toeplitz moment power spectral density
n6325  discrete Pauli problem two mutually unbiased bases pure mixed states three dimensional same probabilities two observables incomplete phase retrieval tomography
n6326  unitary FIR lossless vectors paraunitary filter factorization characterization finite impulse first coefficients orthogonal discrete time finite rank system
~~~

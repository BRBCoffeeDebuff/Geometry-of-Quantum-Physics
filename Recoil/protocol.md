# 28A · Replacing fixed phases by receivers that can recoil

28 December 2026 UTC · [Starting source 110d97e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/110d97e3bd4168fb141c98c6126d9e97a0088a87) · [Research plan](../RESEARCH_PLAN.md)

## What is left to test?

[Note 10](../ActionTransfer/README.md) extracts a classical transfer from the derivative of a returning phase. [Note 11](../PhaseLinearity/README.md) restricts that phase. [Note 12, §3](../PhaseRouting/README.md) gives a particularly simple factorization by detector phases. [Note 21](../TemporalPaths/action.md) already identifies the assumption behind a ladder and tests coherent recombination. [Note 26M](../Fields/energy.md) separates step counts from energy calibration. Do not claim that replacing the phase by a quantum shift derives a unit of action.

Fix a single sweep with its frequencies externally programmed. Promote the phase factors in the column evolution to transfers of one level between a common source and a receiver. This is a new controlled quantum comparison. The hidden ensemble and nonlinear dynamics of the original rows are **not** being quantized. The meter models the action coordinate of a resonant rotor of constant angular speed. A free rigid body with kinetic energy quadratic in angular momentum would have different resonance conditions.

Test the smallest remaining claim. With two equal active alternatives and fixed initial total receiver occupation $L-1$, what is the best joint performance of reading the receiving port from **final occupations only** on forward runs and observing the return fringe on separate runs? Optimize over all probes, including mixed states, and all decision rules on the counts. Contrast a coherent measurement using the same registers.

## Closest results

* [Åberg, PRL (2014), Eqs. (1)–(2), Fig. 1](https://arxiv.org/pdf/1304.1060#page=2), [DOI](https://doi.org/10.1103/PhysRevLett.113.150402) couples matrix transitions to rigid translations of an energy ladder. Phase moments of that ladder determine coherences. Compare the [2024 RMP review](https://arxiv.org/abs/2306.00798) and [full counting statistics of a general variable](https://doi.org/10.1140/epjb/e2003-00293-1). Here each transfer acts within a fixed total sector with nonnegative levels. A final level is not a measured change unless the initial value was known.
* [Soukup et al., JCP (2021), Eqs. (14), (24a), (32)](https://arxiv.org/pdf/2105.00814#page=7), [DOI](https://doi.org/10.1063/5.0048806), explain disappearance of interference with a number eigenstate in a light pulse. Compare [Asano et al., PR Research (2022), p. 4 on entangled Fock states](https://arxiv.org/pdf/2202.05763#page=4), [DOI](https://doi.org/10.1103/PhysRevResearch.4.013115). Their diffraction amplitudes depend on occupation. Here the unit shift is deliberately idealized. [Angular optomechanics review](https://doi.org/10.1088/0953-4075/49/15/153001) concerns actual mechanical systems. Our fixed level spacing is a separate physical premise.
* **Closest general bound.** [Englert, PRL (1996)](https://doi.org/10.1103/PhysRevLett.77.2154) and [Schwindt et al., PRA (1999), Eq. (1)](https://arxiv.org/pdf/quant-ph/9908072#page=1) give the familiar $K^2+V^2\le1$ path-knowledge and fringe-visibility comparison. [Erez et al., J. Phys. B (2009)](https://doi.org/10.1088/0953-4075/42/11/114006) distinguish predictive and retrodictive tasks. The unrestricted pure-state discrimination benchmark is known. The restricted fixed-ladder, final-number optimization is the target.
* **Closest phase endpoint.** [Luis and Peřina (1996)](https://doi.org/10.1103/PhysRevA.54.4564), [Najafi et al., preprint, Eq. (1)](https://arxiv.org/pdf/2303.12503#page=2) give the sine profile for fixed maximum occupation. Compare [Zhang and Jennewein, preprint, Theorem 2](https://arxiv.org/pdf/2501.16670#page=4) on ancillary photons and telescopy. The cosine bound on adjacent coherence is standard.
* Related inequalities include [Ilyin, Laptev and Zelik, preprint, Theorem 2.1](https://arxiv.org/pdf/1407.0675#page=11) on optimal point evaluation on a lattice given a gradient norm and [Klaassen, JIA, Theorem 2.1 and Corollary 2.1](https://arxiv.org/pdf/2312.05150#page=4) on discrete Opial inequalities, also [the 1967 discrete analogue](https://doi.org/10.4153/CMB-1967-013-3). The objective here involves the full variation of the squared amplitudes on a **finite path**, including both exposed ends, plus adjacent overlap. Replacing variation by a single peak for an arbitrary input is false. Check whether a central peak is nevertheless extremal.

Searched by rotor recoil and pumping, Fourier transfer distributions, quantized light in interferometers, optimal phase states, distinguishing one-step translates, probability metrics, finite sequences and tridiagonal eigenvalues. Followed the sine-state and interferometer references back to their 1990s sources and forward to recent related work. Some journal items were screened through metadata or abstracts. Open copies were available for the main applied arguments. The search does not establish priority. The scalar periodically kicked rotor and adiabatic pumps have different propagators. The exact Note 12 factorization gives a more direct comparison to a detector.

## Freeze before simulation

* Zero-extend $p_j$ on $L$ consecutive relative occupations. Put $D=\frac12\sum_j|p_j-p_{j-1}|$ and $V=|\sum_j\rho_{j,j+1}|$. Try to disprove the proposed bound on $D+\lambda V$ for $\lambda\ge0$. The candidate best value is the top eigenvalue of a path with off-diagonal $\lambda/2$ and a unit diagonal entry at the center. Enumerate every sign decision through $L=12$ at weights 0, 0.1, 0.5, 1, 2, 5, 20. Check odd and even lengths, holes, scrambled phases, mixed states and the failure of replacing variation by the largest probability. Compare to the general disk and the sine limit. Tolerance $10^{-9}$.
* Solve the binary Hamiltonian independently in the fixed occupation sector and the three-column representation. Use $p=0.70$, $X=0.70$ at $T=128$. Hold out shorter sweeps, a near tie, a clear winner, zero coupling and an imbalance. Use a second integrator or time-step refinement. Require probabilities consistent within $10^{-8}$. Check actual occupation statistics before reset, return after phase-independent reset and a literal inverse with the recoil coupling. Test unequal matrix elements from ordinary creation operators. No fitting or grid-based trial estimates.
* Primary prospect uses $L=2$, equal positive amplitudes, one complete three-setting contrast at $\lambda=1$. On forward runs score correct and wrong port guesses as $+1,-1$ with zero for the central alternative. On two independent reset groups record central return at phase 0 and $\pi$. Add the first mean to the second minus the third. Test the ceiling for a reader restricted to final occupations. The positive control uses coherent discrimination with the same stored action. Model independent registration 0.92, symmetric sign or bit flip 0.02, zero score for a missed report and independently established systematic allowance 0.005 per mean. One-sided Hoeffding size 0.01, target power 0.95. Score all runs. Other variants are diagnostic. A rejection implicates the finite resource, preparation, coupling, calibration or reader restriction. No prediction departs from conventional quantum mechanics.

## Search queries

28 December 2026 UTC. Local identifiers.

~~~text
m3783  quantum rotor kick e i phase unitary winding number derivative angular momentum impulse distribution angular phase gradient optics Fourier OAM spectrum noninteger torques variance spiral beams
m3784  "winding number" "mean orbital angular momentum" pure phase aperture Fourier harmonics uniform azimuthal intensity OAM variance angle derivative topological charge
m3785  "winding number" "phase" "angular momentum" variance of angular momentum Fourier coefficients vortex beams optical phase-only variance relation topological charge
m3786  "angular momentum" transfer quantized rotor single photon torque phase hologram angle wavefunction e^i phase Fourier distribution optical recoil kick photonic vortex torque full counting statistics
m3787  "quantum rotor" "angular momentum transfer" scattering optical torque single-photon rotational Doppler shift optomechanics quantum phase kick
m3788  "quantum kicked rotor" single kick momentum distribution arbitrary potential phase derivative variance semiclassical stationary phase arcsine repeated resonance ratchet
m3789  "quantum resonance" kicked rotor repeated phase grating momentum distribution weak limit derivative characteristic function arbitrary potential phase winding
m3790  "weak limit" Fourier coefficients powers unimodular functions derivative circle momentum distribution quantum walk ballistic rescaled angular spectrum
m3791  semiclassical "Fourier coefficients" powers smooth unimodular function measure phase derivative asymptotic distribution n winding unit circle
m3792  "winding" phase gradient semiclassical angular momentum harmonics weak convergence OAM large charge derivative probability quantized transfer
m3793  "full counting statistics" unitary phase winding Fourier coefficients single rotor mechanical quantum pump quantized charge noise optimal pump scattering
m3794  quantum angular grating fork diffraction phase plate OAM exchange phase-only kick recoil angular momentum per photon quantum rotor fractional holograms minimum variance
m3795  "winding number" photon torque mean quantized interaction back action nonuniform optical elements orbital angular momentum Fourier winding integer degrees scatterer
m3796  "angular momentum" "characteristic function" quantum kicked rotor exact resonance derivative arbitrary potential Bessel moments semiclassical kicked rotor weak convergence
m3797  "angular momentum" quantum rotor coherence interaction photons kick quantum reference angular momentum rotor which path interference unit angular momentum exchange
m3798  "multiplication operator" ballistic motion circle quantum walks angular momentum limit distribution eigenphase gradient Fourier weak theorem
m3799  "average" winding e^iφ quantization mean variance Fourier coefficients angular momentum broadband arbitrary phase mask mean integer uniform intensity mode decomposition
m3800  "mean angular momentum" Fourier coefficients gradient of the phase azimuthal nonuniform topological charge single photon spectrum optical modes phase masks probability quantum
m3801  "mechanical" torque photon orbital angular momentum transfer quantized recoil measurement quantum rotor which way path full counting statistics process 2026
m3802  "variance" OAM spectrum "phase derivative" topological charge uniform rotor amplitude fluctuation orbital angular momentum spectral second moment 2026
m3803  quantum phase reference back action covariant controlled shift measurement single excitation unitary columns e^{i phase} controlled reference frame position basis energy conserving coherent reservoir recoil Aberg catalytic coherence conservation
m3804  "catalytic coherence" "Åberg" energy conserving unitary matrix conditional translation quantum reference shift coherent reservoir exact state return degradation distribution number erasure
m3805  "energy conserving" unitary shift weight work distributions translation invariant Åberg battery energy quanta feedback interference return conditional measurements full counting stats distribution shortcuts
m3806  "quantum rotor" Mach Zehnder two interferometer angular references rotor coherence which way erasure phase uncertainty angular momentum torque recoil unitary visibility path distinguishability
m3807  "quantum phase reference" "which path" erasure distinguishability recoiling beam splitter rotor quantum interferometric power single photon quantitative wave particle duality
m3808  "controlled shift" quantum battery recovery work distribution phase interference visibility Ramsey projectors quanta quantum walk full counting statistics visibility path coherence
m3809  "catalytic coherence" two separate energy reservoirs interferometer two coherent sources phase reference number states which way visibility laser pulses recoils
m3810  "full counting statistics" quantum degrees fields superconducting phase coherences detector initial number phase uncertainty two projective measurement shift operator work quasiprobabilities
m3811  "quantum rotor" "angular momentum" single photon transfer discrete entangled rotor mechanical recoil scheme optical angular momentum photon kicks OAM spin Hahn
m3812  "quantum router" photon measurement multiple batteries excitation transfer phase setting recoil coherence conditional shift which way catalytic coherence paths Kleinmann
m3813  recoiling sources photon interference number shift laser stimulated transitions cavity which path eraser Englert complementarity controlled recoil meter atom
m3814  "two" "quantum batteries" interferometer measurement energy phase references coherent work storage correlations visibility erasure energy quanta path information
m3815  relational quantum mechanics interference single photon recoil phase reference energy transfer a photon which way visibility overlap momentum kicked wavefunction bound exact quantum clocks
m3816  "angular momentum" "visibility" "reference frames" variance phase number complementary uncertainty intelligent states rotor cosine expectation minimum Mathieu Berry Hall quantum phase estimation
m3817  finite reservoir optimal phase visibility translation shift variance quantum number uncertainty Mathieu sine states path distinguishability bounds catalytic coherence shift
m3818  "quantum coherence" energy work controlled shift reference frame complementary reduced state overlap perfect return counting stats erasure reference frame qubit
m3819  "atom interferometer" "quantized" beam splitters states light quantum interference loss visibility which path cat states number Fock kick shift phase amplitudes
m3820  "two" "quantum" rf fields neutron interferometry photon energy states visibility coherent exchange quantum eraser cavity experiment
m3821  "sum" "squares" Loschmidt echo quantum return probability which path recoil interference detectors inverse participation ratio controlled shift quantum reference decoherence
m3822  "resource theory" interference detector energy preserving unitaries additive charge phase shift ideal weight which path record visibility coherence single transfer full counting statistics
m3823  "visibility" distinguishability "photon number" single excitation two detectors initial superposition neighboring number shift plus minus cavity photon which way sum overlap sine optimum
m3824  "which way" photon addition adjacent photon number statistics visibility optimal phase finite Hilbert path distinguishability sinusoidal coefficients number states one photon emission interferometer quantitative
m3825  "which way" kicked momentum recoil distribution "total variation" visibility overlap bound shift interferometry finite support Hellinger
m3826  "distinguishability" "visibility" position measurement momentum shift total variation distance wave packet Gaussian which-way optimum distribution exponential Englert saturation kicked meter
m3827  "momentum" "path distinguishability" shifted detector state "visibility" optimized path guessing phase translation recoil finite dimension interference measurement
m3828  "interference" quantized reference number states visibility Susskind Glogower one photon transfer finite population optimal phase cosine visibility shift adjacent states two paths erasure
m3829  "optimal" total variation distance translation finite support discrete autocorrelation Hellinger distance one unit shift tradeoff largest eigenvalue sharp
m3830  "total variation" "Hellinger" shifted discrete distributions first autocorrelation inequalities extremal sequence finite support probability bound adjacent entries
m3831  "discrete" Fisher information total variation probability mass function shift difference square roots finite interval optimal constants inequality discrete Sobolev
m3832  "sum" absolute difference consecutive squares adjacent products finite sequence inequality total variation normalized Hellinger discrete eigenvalue Jacobi sharp inequality
m3833  "distinguishability" "visibility" neighboring populations finite phase reference optimal complementarity "sine state" two mode fixed photon number
m3834  "total variation" shift discrete probability sharp bound Bhattacharyya overlap square roots finite support additive noise distinguish neighboring shift
m3835  "conditional shift" detector quantized interferometer translation "path information" recoil position sum nearest neighbors particle wave duality
m3836  "photon number" discrete distributions "path information" Ramsey quantized photon absorption coherence relative phase localization readout cavity two modes Englert
m3837  "quantum reference" "interference visibility" quantum which-way information number detector kicked distinguishability optimal support adjacent quantum harmonic oscillator states
m3838  "which-way" visibility "field states" atom laser quantized kicked detector photon number distance optimal duality oscillator phase uncertainty two modes fixed N
m3839  "finite" "which path" quantized light atom interferometer quantum photon number optimal states fringe visibility phase references quantized beam splitters nonclassical illumination
m3840  "complementarity" recoil momentum distribution shifted laser detector populations distinguishability visibility finite field phase Susskind Glogower zeno
m3841  "discrete" "Hellinger distance" "random variable and its translate" total variation bound extremizer Hellinger distance translation discrete unimodal optimum sharp
m3842  "phase estimation" fixed number two mode optimal cosine cost sine function canonical phase Holevo Luis Barnett Pellonpaä reference frame sine state adjacent 1990
m3843  maximum "total variation" discrete sequence adjacent square differences autocorrelation Jacobi tridiagonal rank one perturbation optimal path endpoint bound Hellinger
m3844  discrete Sobolev inequality "sum" "differences of squares" absolute value finite sequences l2 nearest neighbor first difference total variation Opial inequality sharp Wirtinger
m3845  "Opial" discrete sharp constant sum absolute differences squares sequence endpoints zero sum gradient eigenvalues tridiagonal inequality
m3846  "discrete Opial inequality" sum absolute difference adjacent squares extremal finite sequence best constants zero endpoints
m3847  sharp inequalities finite sequences "Opial" absolute consecutive differences of squares discrete Wirtinger two endpoints sharp eigenvalue
m3848  "Opial" sharp discrete "symmetric" best constant tridiagonal total variation squares path weighted l2 increments nearest neighbours
m3849  "total variation" shift "phase estimation" sine state adjacent photon counts finite support maximum number phase distinguishability optimal path
m3850  "number-phase" "which-way" photon transfer recoil Ramsey fringes distinguishing paths photon statistics "visibility" quantitative complementarity two modes
m3851  "complementarity" which path detector "discrete" translated momentum distribution visibility overlap neighboring shift coefficients total variation finite Hilbert space
m3852  "signal" optimal wavepacket recoil detector visibility maximum distinguishability "position" translates wave particle duality overlap optimal shape discrete
m3853  "shifted" "Bhattacharyya" probabilities autocorrelation unit translation "finite support" "total variation distance" optimizer
m3854  "maximum" momentum distinguishability "translation" path recoil detector visibility minimum uncertainty wavepackets path knowledge mutually unbiased Englert quantity pointer measurement
m3855  total variation "Opial" finite sequence sum |x_i^2-x_{i-1}^2| inequality best constant tridiagonal eigenvalue gradient endpoint
m3856  interferometry "which way" "fringe visibility" optimal photon number distribution number detector beam splitter quantization relative phase distinguishability canonical finite size
m3857  sharp constants "Opial" difference analog discrete Dirichlet function zero ends total variation of square Hilbert space best eigenvalues
m3858  discrete Opial inequality two-sided "Opial" weighted square variation matrix norm best constant Clarke Boyd Wong endpoints sequence telescoping
m3859  "which-way" "photon statistics" which way "visibility" photon number entanglement measurement momentum recoil number states Hellinger trace distance
m3860  "Sine state" "distinguishability" quantum clocks visibility reference photon number pair translation shift detector complementarity incoherent measurements adjacent amplitudes two interferometer
m3861  "visibility" and "knowledge" distinguishability fringe shifted detector phase finite number phase optimal autocorrelation Banaszek Scully Wiseman Durr
m3862  "fringe visibility" "which-way" Jaynes Cummings visibility complementarity quantized which-path photon number cavity measurement photon exchange Englert total variation shift Scully
m3863  "number states" "field" "single photon" "visibility" "which way" quantum beam splitters photon absorption interference coefficient n n+1 atom quantum field resonance nonclassical cavity which path
m3864  "Optimal" "phase" "sine" number states fixed photon number cos pi N+2 relative phase Pegg Barnett Berry Wiseman Bužek Massar Popescu quantum clocks shift photon number phase sharpness
m3865  "predictability" interference fringe "photon number distribution" Jaynes Cummings adjacent which way contrast optimal distinguishability Englert atom light beam splitters visibility
m3866  "visibility" finite dimensional phase reference optimal number distributions cos ladder coefficients adjacent overlap optical beams relative phase restrictions Susskind Glogower resource visibility
m3867  "discrete analogue of Opial" sum difference "square" Maroni Wong Beesack best constants discrete zeros optimal
m3868  "finite" "discrete version of Opial's inequality" two endpoints partial sums squares sharp constant Wong Opial variation derivative of squares
m3869  "total variation" sharp bound shifted probabilities "Hellinger" translates Fisher information adjacent distributions lattice translation concentration finite support shift noise
m3870  "sharp" discrete variation |u(n)^2-u(n-1)^2| "Opial inequality" discrete optimal pathological shifts two endpoint gradient square variation Leighton
m3871  "tridiagonal" discrete Opial inequality best constant symmetric boundary value difference sequences sum square norms inequality version theorem
m3872  "quantum reference frames" "interferometry" "visibility" SSR sine states shift adjacent overlap finite resource optimal visibility coefficients distinguishability
m3873  "optimal phase states" visibility sine "finite" maximum nearest neighbor coherence trace photon number Fock state bounded cosine resource theory adjacent off-diagonal
m3874  "particle" "visibility" macroscopic distinguishability "shift" which-path adjacent photon numbers interference translated detector wavefunctions optimal wave packet
m3875  "fringe visibility" which-way information recoil "finite" eigenvector detector maximum interference probability distribution Markum atom Englert restriction measurement number
m3876  "discrete Opial" telescoping "absolute differences" squares discrete equations best constants Ky Fan Taussky Todd
m3877  "sharp" "discrete" "Opial" difference norm inequalities absolute variation Boyd elementary best constant triangular quadratic form
m3878  "discrete" Sobolev inequality sharp constant maximum value finite string mixed gradient norm point potential Schrodinger path graph Green Ilyin inequality
m3879  rank one perturbation central vertex largest eigenvalue path graph tridiagonal point mass discrete Sturm rearrangement diagonal perturbation sum signed first differences eigenvalue sharp
~~~

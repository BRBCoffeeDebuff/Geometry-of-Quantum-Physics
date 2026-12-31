# 29B · A clock cross-check on the same trial

28 December 2026 UTC · [Source 42b386f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/42b386f955d6c0db9f470715d4176d39fa254271) · [Hidden meter](loop-proof.md) · [Earlier probe](../Fields/probe.md)

**Small claim.** Allow any positive measurement, even a destructive one. A probe qubit sees a controlled clock phase **before** the apparatus reads the system. Correct the probe by the phase of the reported energy **afterward**. Can one randomized binary outcome per launch quantify a wrong integer assignment, or bound a continuous error, on a clock-dephased ensemble? Can we keep the same conclusion on coherent inputs? Separate correct labeling from transfer of energy, disturbance and subsequent repeatability.

## Closest prior work

* **Closest circuit.** [Hofmann](https://doi.org/10.1103/PhysRevResearch.3.L012011), Phys. Rev. Research 2021, [Fig. 1 and Eqs. (4)–(9)](https://arxiv.org/abs/2006.13402), already compensates a probe qubit by an estimate from a subsequent POVM. Eq. (7) is a finite-coupling expression. Its small-coupling limit measures a squared noise error. His two branches have opposite phases. We use one rotating and one fixed branch, with a random finite angle and a bounded disagreement cost. On clock-diagonal input and after matching the relative angles the two arrangements agree.
* [Ozawa](https://doi.org/10.1016/j.aop.2005.08.007), Ann. Phys. 2006, [Theorems 3.1, 5.3](https://arxiv.org/abs/quant-ph/0501081), connects exact agreement with the cyclic subspace. [Ozawa](https://doi.org/10.1038/s41534-018-0113-z), npj Quantum Information 2019, [Eqs. (21)–(23), (55), Theorem 3(v)](https://arxiv.org/abs/1806.03780), gives an invariant mean of the squared error on the dephased input. [Sponar et al.](https://doi.org/10.1038/s41534-021-00437-8), npj Quantum Information 2021, [Fig. 2](https://arxiv.org/abs/2009.06418), test an error profile. [Dvorak et al.](https://doi.org/10.1103/pthn-81pm), [open version](https://arxiv.org/abs/2505.22221), use weak values in neutron interferometry. These are precedents for testing accuracy, including sensitivity to the input state.
* [Guerlin et al.](https://doi.org/10.1038/nature06057), Nature 2007, [Eq. (1) and calibrated likelihood on p. 2](https://arxiv.org/abs/0707.3880), measure a photon-number-dependent cosine using a Ramsey atom. [Mazzola et al.](https://doi.org/10.1103/PhysRevLett.110.230602), PRL 2013, [Fig. 1, Eqs. (3)–(4)](https://arxiv.org/abs/1301.7030), extract a characteristic function of quantum work. [Choi et al.](https://doi.org/10.1103/PhysRevLett.127.040505), PRL 2021, [Eq. (2)](https://arxiv.org/abs/2009.04092), give the same conditional cosine-squared response for a selected energy. Here the label is returned by the tested device during the trial.
* [Boixo, Knill and Somma](https://arxiv.org/abs/0903.1652), Quantum Information and Computation 9 (2009), Eq. (4), Theorem 2 and Sec. III, use the Fourier transform of the time distribution to remove coherences. [Cunningham and Roland](https://doi.org/10.4230/LIPIcs.TQC.2024.7), TQC 2024, [Theorems 14–15](https://arxiv.org/abs/2406.03972), extend randomization for traversal. Uniform integration of integer harmonics, Fourier uniqueness and bounds by positive trigonometric polynomials are existing methods. For finite photon number see also the [26K screen](../Fields/probe-protocol.md), including Fong and Lau, Eqs. (23)–(25), and the dispersive limit in Blais et al., Eq. (44).
* [Gherardini and De Chiara](https://doi.org/10.1103/PRXQuantum.5.030201), PRX Quantum 2024, [Eqs. (11)–(14)](https://arxiv.org/abs/2403.17138), distinguish a sequential measurement from the two ordered Kirkwood–Dirac expressions. This matters for a coherent input. See the follow-up screen below for the separate question of sharp bounds on the resulting discrepancy.
* Followed the compensation, photon-box, uncertainty and randomization references to subsequent work. Searched by physical circuit, Fourier kernel, measurement verification and probability equivalences. Some sources were accessible only as abstracts or manuscript versions. No priority claim for the circuit, the harmonic identity or the numerical consequences.

## Frozen tests

1. Use an independently phase-randomized oscillator preparation or a state commuting with the clock. Verify that a uniform angle through a half turn checks integer labels on the whole ladder. Try retaining unrounded energy. Seek a tolerance guarantee for a half-step error without assuming bounded readings. State explicitly whether individual errors are identified. Check if a shorter interval suffices for the exact mismatch identity. Keep finite timing grids, deliberately bad labels, a rotation-rate error, an uninvolved spectator, measurement dependence on the angle and unrandomized coherent input as challenges.
2. Conventional quantum prediction from the joint system and ancilla with the positive effects of the actual meter. Independent calculation by Fourier averages. Also propagate a classical clock carrying a continuous phase winding, or a classical lottery of sectors. Use the 29A preparation at $\mu=1$ plus $\mu=.25,2.3$ and non-Poisson inputs. Require absolute numerical agreement $10^{-9}$ on refined direct probabilities, stress a truncated angle grid, and use exact sums or explicit tail tolerances. Retain all failed controls.
3. Prospective test on one fixed preparation. Compare 1% or fewer mislabeled trials with at least 10%. Use one-sided size .01 and target power .95 with up to .005 extra bias in the probability of the binary alarm. Keep flagged failures including no readout. Assume calibration is independent of all main runs. Separate energy-slope errors from assignment errors, record the effect of clock error increasing with occupation, and state how a known prior tail changes a finite test. No hardware trial.

## Search ledger

~~~text
m4269  Ramsey interferometry verify energy measurement calorimeter characteristic function compare single outcome phase kickback test quantum energy readout detector assignment same shot
m4270  quantum instrument verification nondemolition measurement device fingerprint Hamiltonian energy eigenvalue controlled time evolution score phase reference outcome phase mismatch
m4271  energy measurement verification phase estimation inexact energy eigenstate phase random evolution Hadamard test certification trace norm detector tomography
m4272  experimental oscillator photon number detector calibration Ramsey fringes controlled conditional displacement quantum nondemolition measurement photon number phase shift Haroche qubit detector energy
m4273  QND measurement validation fidelity photon number repeated probes Ramsey photon box transition quantum error assignment fidelity
m4274  "energy measurement" certification verification of quantum work quantum meter energy characteristic functions interferometric scheme initial final outcomes stochastic work
m4275  "conditional" "Ramsey" work energy measurement outcome characteristic function measurement errors generalized energy measurements fluctuation theorem Talkner Watanabe
m4276  characterization of a detector via phase estimation energy discretization spectrum characteristic function Hadamard test direct verification of quantum measurements coherent controls
m4277  eigenstate filtering random times verification eigenvalues quantum phase estimation error confidence cosine window energy spectral leakage ground state phase estimation filter
m4278  "random time" "eigenstate" energy verification cosine Hadamard filter phase randomized time evolution dephasing Boixo Knill Somma filtering spectral gap
m4279  energy eigenstate witness random times phase estimation filter protocol quantum spectral projectors inverse spectral gap verification rodeo algorithm distribution
m4280  quantum metrology "phase error" sine window spectral bound randomized time photon number modulo measurement parity controlled-phase at random angle
m4281  "energy measurement" calibration oscillator dispersive Ramsey measurement comparison photon number calorimetry microwave photons energy measurement fidelity
m4282  randomized Hadamard test energy label verification energy estimates spectral measure Wasserstein distance quantum phase estimation probability tails discrepancy
m4283  quantum measurement tomography detector certification measurement channel observed label phase correction random challenge from measurement covariance trap verification classical post-processing
m4284  bounded characteristic function tail probability inequality Fourier uniform interval Esseen Prawitz Feller sharp sin x/x optimal constants
m4285  "tail" "characteristic function" lower bound integral probability sinc inequality random variables Loève constant Gurland
m4286  classical Fourier inequality probability bound near zero from characteristic function finite frequency interval minimax positive definite bandlimited kernel
m4287  "test" "measurement errors" spectroscopy photon number conditional Ramsey energy phase kickback photon statistics calibration parity cavity thermodynamics
m4288  Quantum detector tomography loss dark events phase randomized coherent states individual energy bins unsharp POVM coherent quadrature probes measurement conditioning randomized phase 2025
m4289  two-time energy measurement full counting statistics randomized Ramsey work distribution quantum measurement quasiprobability coherence Margenau Hill initial eigenbasis diagonal
m4290  quantum nondemolition measurement identification measurement calibration Gibbs dephased energy random phase conditional expectation characteristic function POVM quantum retrodiction
m4291  frequency estimation spectroscopy incoherent randomized time robust phase measurement witness occupation energy nonlinear Hamiltonian 2026
m4292  photon number resolved Ramsey phase estimation cavity oscillator 2026 quantum nondemolition classical measurement comparison harmonic oscillator repeated trials
m4293  verification of quantum measurement POVM comparison same input eigenlabel random Pauli generator fidelity noisy projective measurements stabilizer measurement benchmarking binary labels observable estimation
m4294  "quantum measurements" "verification" "certification" POVM estimation measurement fidelity direct fidelity estimation output probability Pauli eigenspaces mid-circuit energy eigenbasis
m4295  quantum apparatus verification projective measurement ideal output label Fourier random character essentially optimal query Hadamard test diamond measurement testing errors detector tomography
m4296  "phase" "readout" energy rigidity Ramsey measurement thermal characteristic function measurement indicator quantum non demolition measurement fidelity photon count cross correlation
m4297  quantum one bit phase estimation photon number modulo superposition interferometer compare clock cavity detector calibration phase shift after measurement feedforward
m4298  "unambiguous" matching label compare phase estimation verification measurement ideal correct labels syndrome errors random stabilizers single ancilla state verification optimal cyclic group characters
m4299  phase randomization optimal time distribution random evolution discrete spectra optimal dephasing duration uniformly spaced eigenvalues quantum measurement Hamiltonian verification
m4300  "phase randomization" "optimal" cost probability measures compact support Fourier transform spectral gap eigenpath Knill Boixo time optimal 2026
m4301  extremal trigonometric moments max minimum cosine k theta probability measure support arc regular polygon Fejer inequality Caratheodory Fejer antenna cosine minimax
m4302  circle probability measure support shortest arc zero Fourier coefficients first n moments orthogonal polynomials roots unity probability design trigonometric quadrature
m4303  "Fourier coefficients" arc probability measure first vanish circle minimal length convex hull trigonometric moment curve regular simplex trigonometric design interval
m4304  trigonometric moment curve shortest arc origin centered first moment n design Chebyshev cosine Fourier coefficients Carathéodory quadrature Szegő unit circle
m4305  spectral filtering randomized time positivity bandlimited uniform characteristic function zeros integer sampling finite controls phase test phase estimation aliasing
m4306  quantum error detection stabilizer verification random nonidentity stabilizers optimal acceptance 1/2 same outcome equality randomized hash roots of unity
m4307  photon number quantum nondemolition fidelity via correlation measurement number repeated detector imperfections heralded parity Ramsey photon shift Haroche Guerlin evidence
m4308  quantum trajectories conditional characteristic functions measurement scheme work generalized final energy POVM initial coherent ordered weak values distribution Kirkwood Dirac
m4309  "Ramsey" oscillator harmonic cavity conditional "characteristic function" detector tomography photon number nondemolition field final readout interferometric initial photon statistics
m4310  quantum estimation "energy" random Hadamard test spectral projector eigenvalue filtering randomized time evolution rodeo variants near-eigenvalue samples shifted estimates time distribution optimized cost
m4311  "validation" Hamiltonian energy label verification energy eigenvalue state projection verification phase estimation register single ancilla clock energy shift characteristic function phase randomization
m4312  "quantum fingerprinting" equality random inner product phase qubit cyclic Fourier output hash quantum measurement collision probability error detection
~~~

~~~text
m4341  "Direct evaluation of measurement uncertainties by feedback compensation" Ozawa Hofmann labels phase correction feedback qubit dephasing weak differential
m4342  "feedback compensation" "quantum" error measurement qubit coherent measurement result conditional phase correction controlled rotation probability observable characteristic function
m4343  Hofmann "feedback compensation" qubit decoherence non perturbative finite coupling cosine measurement error context quantum feedback compensation direct measurement errors eigenvalue correction
m4344  "feedback compensation" weak value measurement error quantum observable evaluation qubit finite interactions projective measurements dependence coupling full phase rotation 2026
m4345  "feedback compensation" Hofmann Ozawa experimental measurement uncertainties feedback test 2025 decoherence strong finite measurement outcomes qubit
m4346  Hofmann "Direct evaluation of measurement uncertainties" cited experimental confirmation feedback compensation neutron photons Ozawa 2026
m4347  "feedback compensation" probe qubit experimental Ozawa decoherence strong entanglement qubit error conditional measurement entanglement measurement outcomes
m4348  Hadamard test estimate fidelity computational basis measurement sample randomized Fourier projective measurement output labels comparison POVMs apparatus joint equality payoff conditional feedback fidelity calibration
~~~

### Additional screen for the subsequent coherent-input question

Do average binary errors with one coherent reference constrain the ordinary disagreement probability on the corresponding dephased ensemble? Search for dimension-dependent sharp ranges for the real ordered overlap versus the sequential agreement, and for POVMs attaining the boundaries. [Vidick](https://doi.org/10.1063/5.0056512), J. Math. Phys., [opening definitions](https://arxiv.org/abs/2103.02468), concerns consistency across two subsystems. Here two tests on one Hilbert space need not commute. The closest relevant overlap is the ordered quasiprobability cited above.

~~~text
m4313  calibration measurement disturbance noise Ozawa POVM perfect correlation projection spectral test time average operator error same state quantum meter measurement verification
m4314  "perfect correlations" Ozawa measurement quantum observable accuracy single state zero noise operator measurements cyclic subspace POVM
m4315  approximate perfect correlations quantum measurements noise operator Ramsey POVM disturbances uniform noise Ozawa sound complete errors local uniform RMS unsharp quantum
m4316  quantum correlations two observables projective measurement error average over phases commutator measurement disturbance state dependent approximation detector
m4317  "locally uniform" rms error quantum Ozawa operator phase average cyclic subspace experiment measurement accuracy
m4318  "measurement error" "Kirkwood" POVM quasiprobability weak values dichotomic cyclic subspace quantum measurement ideal spectral error probability
m4319  measurement error POVM Ozawa Branciard "perfect correlation" calibration quantum device measuring same state equality projection dimension operated phase average error measure
m4320  state-dependent measurement error ideal projective measurement disagreement probability controlled gate quasiprobability measurement quantum verification entangled reference phases average error
m4321  measurement verification "probability of disagreement" POVMs state-dependent quantum probability Pauli measurements self testing entanglement fidelity measurements syndrome verification
m4322  coherent quantum detector calibration fidelity phase average measurement error projectors sequential different joint probability diagonal Ozawa interferometric noise operator error calibration phase kickback characteristic function
m4323  state-dependent metric POVM approximation unsharp measurement quantum errors dephased eigenstates average error disagreement probability Ozawa recovery Hadamard test
m4324  measurement fidelity measuring quantum observables interleaved randomized benchmarking coherent error POVM diagonal maximal disagreement Kraus quantum detector self-test
m4325  phase covariance noise operator Ozawa root-mean-square error dichotomic estimator approximate quality positive observables marginal Bochner detector diagonal sum response projection
m4326  measurement error coherence quasiprobability Kirkwood Dirac cyclic subspace norm difference outcome error quantum probability equality dephase violation 2026
m4327  "measurement error" "Kirkwood-Dirac" probability of agreement ideal projective measurement same label trace sequential versus quasiprobability fidelity tight inequalities POVMs
m4328  "root mean square" "state-dependent" Ozawa probability of disagreement eigenvalue same distribution disturbance coherent comparison POVM bounds
m4329  "Kirkwood-Dirac" "probability of agreement" measurement projectors match sequential measurement fidelity transition relation overlap disagreement calibration
m4330  "dephasing" "measurement error" coherent state calibration errors upper bound error on basis states projectors energy clock Ozawa cyclic subspace error
m4331  "quantum measurement" verification fidelity state dependent overlap ideal projection coherence average errors POVM identity target errors trace Cauchy Schwarz
m4332  "agreement" "sequential" measurement mismatch probability bound "quasiprobability" projectors complete measurement phase ancilla dephasing Kirkwood-Dirac 2025 2026
m4333  measurement error outcome mismatch distance state-dependent projective measurements POVM closeness consistency gentle measurement lemma sequential test error optimal Ji Natarajan Vidick
m4334  "probability of disagreement" state dependent distance two measurements projector approximate consistency relation quantum measurement sequential error self consistency Nagaj Ozawa norms
m4335  "quantum measurements" "probability of error" POVM measurement calibration error comparison PVM state dependent probability distribution measurement device worst case distance Renes
m4336  "weak-valued" "error probability" projective measurements outcomes equality Ozawa noise same outcome probability difference mismatches coherent measurement
m4337  "locally uniform" "average" noise operator quantum Ozawa accuracy profile rms cyclic subspace state phase ensemble mixture spectral decomposition error definition probability
m4338  characteristic functions "measurement error" Ozawa time averaging likelihood POVM accuracy joint phase operator shifted characteristic function Busch Werner
m4339  "consistent" measurements distance squared on same state POVM rounding sharp bound state-dependent consistency relation PVM quantum proofs
m4340  phase kickback verification of energy eigenspaces announced classical energy quantum measurement Hadamard observable approximate implementation stabilizer measurement verification label erasure bounds 2026
~~~

# 73A · Can a successful energy transfer reveal a ladder in a receiver of unknown structure?

1 January 2027 UTC · [Source 33e48b93](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/33e48b9378d7b6ffe830cfd8b1b205f0a7b2faeb) · [Plan](../RESEARCH_PLAN.md)

## Narrow question and literature screen

[72Z](onealarm.md) started with an oscillator, its spectator and a known number-dependent rotation. Drop all three. Use a thermally prepared receiver of unspecified spectrum and a single calibrated two-level probe with an unknown but repeatable unitary U and an accessible adjoint. Inspect both the atomic endpoint and a coarse joint energy change. Test whether nearly certain de-excitation at the right cost forces a ladder in the receiver and predicts a run of consecutive reverse extractions. Keep a mathematical enlargement of a system separate from the original system. Check whether an energy alarm alone identifies any exchange amplitude.

* [Lostaglio, Alhambra and Perry, Eq. (4) and §§2.2, 3.1](https://arxiv.org/pdf/1607.00394#page=3), [Quantum](https://doi.org/10.22331/q-2018-02-08-52), and [Alhambra et al., Eq. (5)](https://arxiv.org/pdf/1807.07974#page=4), [Quantum](https://doi.org/10.22331/q-2019-09-23-188), supply thermal swaps, the shift realization and comparisons with Jaynes–Cummings. The possibility of reusing a bath is also established. [Oi et al., Eq. (4)](https://arxiv.org/pdf/1207.3011#page=3), [APS summary](https://physics.aps.org/articles/v6/s76), distinguish bare photon shifts from the oscillator's square-root factors. No novelty for these mechanisms.
* [Scharlau and Müller, Lemma 8, Eq. (10) and Theorem 9](https://arxiv.org/pdf/1605.06092#page=8), [Quantum](https://doi.org/10.22331/q-2018-02-22-54), give finite-bath bounds including the top-level obstruction. [Vom Ende, Theorem 10](https://arxiv.org/pdf/2207.11189#page=17), [JMP](https://doi.org/10.1063/5.0117534), characterizes the qubit operations and the role of bath multiplicity. [Recent finite complexity work](https://arxiv.org/abs/2505.10054), [published](https://doi.org/10.1103/r3jn-1z54), restricts successive ancillas. See earlier project work on [thermal shell counts](shells.md) and [activation capacity](pricedport.md). Treat exact energy-preserving level counts as prior work.
* [Invariant states, Theorem 7](https://arxiv.org/abs/1408.6162) and [quantum birth and death chains, §4](https://arxiv.org/abs/1306.3776), preprint versions consulted, start with a chain. Compare [72Y's maser screen](atomcheck-protocol.md). [Wold decomposition, Theorem 1.1](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/on-the-speed-of-convergence-in-the-ergodic-theorem-for-shift-operators/29800FD6250070C1E1387960756AF179), [contraction extensions, §1](https://doi.org/10.3390/axioms12020202) and [the earlier shift argument](../OpticalStates/foldcopies-proof.md) supply the mathematical tools.
* Remaining comparison — seek a dimension-independent estimate in trace distance on an explicitly defined extension fixed by the contact, with a held-out **operational prediction for the original receiver**. Include coherence, finite resolution, a failed transfer, termination and a cost for truncating the readout. No claim that no such estimate exists. Some later articles were available only as abstracts or excerpts.

## Register before computing

Use natural units with $\beta=1$, probe gap $s=\log 4$. On independent launches choose an excited probe with its Gibbs probability and apply U, otherwise start in the ground state and apply its adjoint. Flag any forward failure to de-excite. Flag either direction of the selected exchange if the absolute measured change of combined dimensionless energy exceeds .02. Do not flag a reverse non-flip. Error in the difference is at most .005 except for probability .00002 including losses. Hold the bin size and reference fixed. Require a .1 joint state distance limit at .999 one-sided confidence after 100,000 trials with zero flags or report the necessary precision.

Primary controls use a complete adjacent swap on a ladder of length 12 versus a Jaynes–Cummings rotation of area $\pi/2$ with the same Gibbs weights. Both conserve energy. Compare their combined flags at the ideal midpoint, using the stated exceptional probability and a Chebyshev target of .001 per direction. Use lengths 4, 8, 12 and 20. Include zero coupling, hidden multiplicity, a rotation mixing energies, a subthreshold change, and a wrong energy. For held-out runs use fresh ground probes with the adjoint, same receiver within a run, no receiver reset or energy measurement inside a run. Compare the distribution through the first failure with geometric weights $(1-e^{-s})e^{-sn}$ and report the tail at eight. Include the cost of unfinished runs. Do not select the test using these controls.

Use direct unitary matrix exponentials and independently constructed amplitude blocks. Compare a Hilbert–Schmidt residual from energy transitions with an isometric embedding calculation. Verify a state and count bound at small sizes to $10^{-9}$. Change the diagnostic truncation separately. Simulate 5,000 and 100,000 trials with seed 73001, five standard errors plus .0001. Use independent uniform read errors inside tolerance. Compare an ordinary energy-preserving stochastic exchange separately. Do not infer the oscillator force, universal spacing, physical field modes or a detection rule from a successful test.

## Search log

~~~text
"one-atom maser" arbitrary coupling functions birth death chain invariant geometric state Jaynes Cummings intensity dependent thermal reservoir
site:arxiv.org "quantum birth and death" invariant state geometric shift polar decomposition generalized micromaser chains transition rates theorem
site:arxiv.org micromaser geometric invariant state arbitrary weights infinite-dimensional weighted shifts "quantum birth and death"
site:arxiv.org generalized Jaynes Cummings stationary thermal state deformed oscillator "intensity-dependent" thermal collision detailed balance
site:arxiv.org quantum detailed balance eigenoperator polar decomposition KMS "partial isometry" lowering operator thermal state ladder modular polar isometry
"eigenoperator" "isometry" Gibbs KMS ladder Wold decomposition harmonic oscillator thermal shift modular Hamiltonian thermofield
site:arxiv.org "Wold decomposition" "KMS" state Toeplitz isometries shift thermal power finite rank Gibbs
site:arxiv.org "Wold decomposition" bosonic ladder quantum oscillator coisometry thermal Gibbs quasi-free harmonic weighted shift
"Toeplitz algebra" "KMS states" unilateral shift Gibbs unique isometry one generator equilibrium state explicit form
"eigenoperators" "modular" polar decomposition partial isometry modular eigenvector centralizer almost periodic states operator algebra Connes
site:arxiv.org "Wold decomposition" isometry "KMS states" Toeplitz Pimsner geometric Gibbs equilibrium unique state Toeplitz Cuntz
site:arxiv.org "KMS state" isometry Toeplitz algebra partition function ladder gauge time Gibbs thermal states equilibrium
site:arxiv.org "polar decomposition" "modular" eigenoperators isometry eigenoperator KMS faithful centralizer factor
site:arxiv.org "quantum birth" "spectral gap" stationary Poincare inequality quantum oscillator thermal shift Markov semigroup Gibbs
site:arxiv.org Wold decomposition quantum ladder operator uncertainty Susskind Glogower semibounded isometry partial phase oscillator
"approximate" "modular eigenoperator" quantum energy-entropy balance inequality approximate KMS detailed balance state certification thermal equilibrium Gibbs Hamiltonian
quantum thermal state certification interactions "thermal operations" passive unknown coupling resonant exchange Hamiltonian learning ancilla atom tomography
"beta-swap" harmonic oscillator bath thermal operations optimal qubit thermalization ladder bath infinite-dimensional gap unique implementation
"beta swap" "harmonic oscillator" thermal operations battery necessary condition bath degeneracy ladder infinite bath deterministic cooling
site:arxiv.org "β-swap" "Jaynes-Cummings" thermal operations finite bath energy degeneracy qubit thermalization truncated oscillator phase operators
site:arxiv.org elementary thermal operations perfect thermalization ladder bath beta permutations energy conserving unitaries thermomajorization qubit full excitation transfer
site:arxiv.org "cooling" bounded bath density of states finite perfect swap temperature Gibbs ladder thermal operations constraints infinite levels
site:arxiv.org "thermal operations" bath structure inverse problem extreme qubit thermalization ground full de-excitation spectrum environment dimension van Ende
site:arxiv.org "thermal operations" self-testing heat bath quantum reference certify oscillator thermal ladder environment bath from qubit partial swap
site:arxiv.org "Wold" "Toeplitz" Gibbs KMS shift representations isometric covariant phase number quantum states
site:arxiv.org "Wold" oscillator creation annihilation polar decomposition ladder photon phase operator Susskind Glogower isometries
site:arxiv.org bath thermal operations finite resource "beta-swaps" optimum degeneracy spectrum bath size third law Scharlau Muller
site:arxiv.org thermal operations "β-swaps" dimension Gibbs ladder optimal attained finite bath spectrum necessary 2026
site:arxiv.org "thermal operations" "infinite baths" generalized operations infinite bath beta swaps closure exact qubit operations
site:arxiv.org "beta-swap" "infinite" bath structure necessary harmonic oscillator realization full deexcitation qubit spectral norms self test
site:arxiv.org "Thermal operations" qubit infinite bath dilation necessary condition Gibbs states ladder optimal cooling inverse heat bath dimension lower bound 2025
site:arxiv.org "extract" "two-mode squeezed" self-testing infinite-dimensional isometry geometric coefficients tilted CHSH two mode squeezed state certification
site:arxiv.org robust self-testing harmonic oscillator number shift infinite dimensional entanglement thermal two-mode squeezed state geometric coefficients
site:arxiv.org "Toeplitz algebra" isometric dilation shift Wold defect operator minimal proof theorem
site:arxiv.org quantum thermodynamics battery "ladder" catalytic coherence "isometry" half infinite ladder energy-conserving unitary Gibbs shift Aberg
"Scharlau" "thermal operations" finite baths third law Theorem lemma Scharlau Muller optimal two-level resonance
site:arxiv.org "thermal operations" "third law" two-level bath harmonic Scharlau Muller finite size degeneracies unbounded spectrum
site:arxiv.org "Wold decomposition" "Schäffer" dilation contraction explicit isometric defect operator formula Hilbert space
site:arxiv.org "Wold decomposition" unilateral shift isometry wandering subspace theorem equation
site:arxiv.org harmonic oscillator heat bath "β-swap" qubit self testing cooling thermal operations approximation resources 2026
site:arxiv.org "thermalization" "finite complexity" optimal cooling harmonic oscillator bath length Lemma geometric
site:arxiv.org rigidity ladder structure bath from extremal thermal processes self-test work distributions certification resource theory quantum Gibbs thermometers
site:arxiv.org collision unknown unitary probe "self-testing" thermal state Hilbert space dimension battery heat bath energy measurement
site:arxiv.org "photon number" vacuum projection adiabatic passage one atom photon subtraction number resolving deterministic lowering Susskind Glogower thermal light
site:arxiv.org repeated deterministic single photon subtraction cavity atom count until vacuum photon number nondestructive phase operator
site:arxiv.org "photon subtraction" "Susskind" measurement ground atom adiabatic number shifting deterministic Fock state reconstruction repeated absorption
site:arxiv.org unknown thermal reservoir qubit beta swap consecutive excitations heat bath number distribution geometric Gibbs collision first passage sequential probes
site:arxiv.org thermal bath thermometry inverse unknown equilibrium collisions repeated qubits no resetting heat Hamiltonian testing bath certification 2026
site:arxiv.org "Wold decomposition" "defect" minimal isometric dilation Schaffer explicit expression Sz Nagy geometric sequences
"Measuring nothing" adiabatic passage removing a single photon Oi number resolving E Susskind Glogower cavity
deterministic photon extraction number shift arbitrary cavity photon number measurements subtraction vacuum repeated atom photon number resolving energy parity Rosenblum
"bare lowering" "photon" Oi measurement ground counting superposition subtracted number resolving
"Schäffer" dilation contraction defect operator formula isometric dilation Wold decomposition Hilbert theorem unilateral shift https
Wold von Neumann decomposition isometry theorem wandering subspace unilateral shift operator theory notes theorem unitary decomposition
"geometric" distribution qubit thermal state beta swap first passage optical photon counting adiabatic number selective heat bath atom
"β-swap" "harmonic" optimal thermalization heat bath algorithmic cooling self-testing unknown environment exact energy preserving unitary repeated discharge cavity
~~~

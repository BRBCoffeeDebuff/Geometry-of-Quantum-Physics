# 69B · How accurately can an outside reader guess all the interior routes?

31 December 2026 UTC · [Source 8870cf0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8870cf0e1f0fabb0ae0d15f6db476365ad3087c4) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Use the interval of [69A](outlet.md) with m consecutive interior Z bits and two extra pulses at either end, measured in a separate setting from the sign tests. The reader has an arbitrary outside system and must commit a complete word. Seek the maximum correct probability at fixed upper bound on the mean negative rate of a uniformly random neighboring XZX test. Also require an attainable example with an exactly uniform route marginal. No emitter structure, Markov approximation or independence within the block. Try to improve the square-root estimate and find the long-interval limit at fixed error rate.

## Closest tools and bounds

* [Bagan et al., Theorem 2, (13)–(17)](https://arxiv.org/pdf/1708.03968#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.120.050402), give tight multipath discrimination and phase duality, including an asymptotic linear region. [Coles, multipath entropic framework](https://doi.org/10.1103/PhysRevA.93.062111) compares path and interference games. Our complementary score is a **mean of local signs**, not a success probability for identifying a global phase. [69A](outlet-protocol.md) covers the usual projection and stabilizer argument.
* [A note on the spectrum of the folded hypercube, Theorem 3.1](https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/download/1988/1001/#page=3), journal PDF, gives the relevant discrete spectrum after a basis change. The [spectral analysis of search on graphs](https://doi.org/10.1103/PhysRevA.102.032214) uses related inverse spectral sums for a single distinguished vertex. The present optimization concerns a static probability at fixed sign error. Searches included subsequent work on coherence, measurements, expectation constraints, graph states and local witnesses. Indexed sources only. No priority assertion.

## Protocol

Defer any readout of the block until after the outside guess. Resolve each guessed ensemble into amplitudes indexed by interior routes. Try reducing the signs to translations on binary strings, then use one weighted Cauchy inequality. Check for phase frustration when lifting a scalar optimum back to the physical Hilbert space. Compare directly with the full sign and projector matrices for small lengths, random mixed preparations and outsider measurements, and coherent and incoherent controls. Refine the continuous multiplier independently. Hold out the four-bit example at .0015, odd lengths and larger sizes. Reuse exactly the six-triple calibration of 69A for the primary certificate, with no new threshold or second test. Include one simulated control in which access to a visible buffer or basis breaks an assumption. Numerical tolerance $10^{-9}$, positive root in logarithmic coordinates, seed 69002, five standard errors.

## Search log

~~~text
site:arxiv.org sharp guessing probability stabilizer checks ground state energy graph states quantum side information interference complementarity min entropy random Pauli generator
site:arxiv.org quantum random number generation stabilizer test uncertainty relation graph states cluster guessing probability individual syndrome weights
site:arxiv.org entropic uncertainty smooth min entropy phase error Hamming weight guessing all bits quantum side information tight average X error complementary basis
site:arxiv.org optimization guessing probability coherence expectation complementary observable hypercube quantum walk mean energy Hamming distance predictability visibility guessing string
site:arxiv.org wave particle complementarity multi path Hamming graph adjacency partial coherence distinguishability average visibility tight guess many-path
site:arxiv.org quantum walk marked vertex Cartesian product folded hypercube weighted resolvent search spectrum optimal success energy
site:arxiv.org transverse field Ising hypercube adjacency marked state projector local perturbation rank one ground state spectral search Cauchy Schwarz overlaps
site:arxiv.org quantum error correction stabilizer CSS weight enumerator max overlap projected wave function energy constraint min entropy phase conjugate measurement complementary guessing
site:arxiv.org maximize Renyi 1/2 entropy under mean energy constraint discrete Tsallis power law optimum distribution collision coherence
site:arxiv.org cluster state graph stabilizer generator average error fidelity bound guessing maximum predictability measurement computational basis subsystem 2026
site:arxiv.org projective measurements two observables fine-grained uncertainty largest eigenvalue sum weighted guessing probabilities multiple projectors expectation values Landau Pollak Deutsch
site:arxiv.org "wave-particle" minimum error discrimination "visibility" coherence optimal tradeoff Coles Bagan path distinguishability cyclic ensemble
site:arxiv.org "tight" "which-path" guessing probability visibility interference pattern discrimination paths complementary measurements fidelity
site:arxiv.org "folded hypercube" adjacency spectrum even eigenvalues quantum state transfer quotient distance regular graph repetition code
site:arxiv.org "energy" "guessing probability" quantum side information under expectation values state discrimination coherence measurement trusted based randomness witness linear SDP
site:arxiv.org "Hamiltonian" trusted source independent measurement guessing probability expectation observable projective basis maximum SDP min entropy coherent states witness
site:arxiv.org "adjacency" "folded cube" spectral measure quantum perfect state transfer graph products eigenvalues
site:arxiv.org "rank-one" "hypercube" spectral sum continuous-time quantum search adjacency child goldstone resolvent localized perturbation
site:arxiv.org "Quantum coherence" "path distinguishability" multiport visibility sum weighted incomplete complementarity 2025 2026
site:arxiv.org guessing probability "mean" "phase error rate" strong converse non i.i.d. random bits average error optimal complementarity entropic uncertainty Hamming bound
site:arxiv.org "dimension" predictability visibility distinguishability linear wave particle duality guessing probability asymptotic many paths coherence fixed visibility
site:arxiv.org "quantum search" spectral sum Laplacian reciprocal amplitude graph vertex Green's function energy overlap optimal probability state constraints continuous time Chakraborty
site:arxiv.org "guessing probability" "stabilizer" "energy" trusted local Pauli measurements SDP imperfect graph state state-independent fidelity min entropy
site:arxiv.org "maximum Rényi entropy" order alpha discrete inverse power constraint energies inverse square Tsallis Renyi maximizing distribution
"folded hypercube" "spectrum" even eigenvalues hypercube adjacency multiplicities Brouwer graph distance regular
~~~

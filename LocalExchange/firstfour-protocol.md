# 68Y · How many outgoing pulses are needed to exclude fluctuating phases or arbitrary mixtures of product states?

31 December 2026 UTC · [Source 63f9eb02](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63f9eb029ae4227e1e92dad57d961a576a0147fd) · [Plan](../RESEARCH_PLAN.md)

## Narrow claim

Start with independently prepared balanced route qubits and a memory that is uniform inside each conserved sector. On a route bit the memory undergoes a controlled unitary within each sector. No pulse returns. The memory is never read. For a universal lower limit allow time-dependent gates. Compare the density matrix of a train with (i) a mixture of independently acting phase gates drawn from **any joint distribution** and (ii) any mixture of product states. Seek the first possible failure length of each description, with one stationary device demonstrating both. The classes mean trusted qubit preparations and measurements. They do not include all classical theories.

## Prior observations and proofs

* [Su et al., Table I, Fig. 3, Eqs. (5)–(6)](https://arxiv.org/pdf/2403.03820#page=5), [Reports on Progress in Physics](https://doi.org/10.1088/1361-6633/ad4c93), already compare two, three and four successive photons from a spin source including a mixed initial spin, and study the inner pair conditioned on the outer detections. [Schwartz et al., process tomography](https://arxiv.org/pdf/1606.07492#page=4) and [68W](trainpurity-protocol.md) cover the repeated emitter circuit. We have no new laboratory data. The four-photon example is a prior phenomenon.
* [Tóth and Gühne, (35)–(37)](https://arxiv.org/pdf/quant-ph/0501020#page=6), [PRA](https://doi.org/10.1103/PhysRevA.72.022340), give the neighboring stabilizer witness. [Long-range entanglement, (1)–(2)](https://arxiv.org/pdf/1702.01958#page=1), [APL Photonics](https://doi.org/10.1063/1.4983822), connects three-site correlations to a longer chain. Use these known tests up to exchange of the X and Z axes. [Fink and Bluhm, abstract and proposed sequences](https://arxiv.org/abs/1402.0235), preprint, and [measurement statistics, 68R survey](thirdaxis-protocol.md) address bath backaction and classicality. [Lonigro and Chruściński](https://arxiv.org/abs/2211.02014) use consistency of multitime statistics, a distinct definition.
* Remaining question is the universal short-train decomposition for arbitrary sector dimension and drift, and what an unconditional comparison can test for this memory. Searches covered decoherence, classical noise, entanglement mediation, emission and subsequent cluster-state experiments. Accessible indexed versions only, no priority claim.

## Test before proof

Try diagonalizing the first and last relative unitaries in separate bases, expanding the endpoint amplitudes and studying the middle. Use the one-cell device of 68W for the possible separation, score XZX on a triple, then randomly score one of the two adjacent triples on a four-pulse train. Compare with ordinary cluster-state propagation, a fluctuating phase source and a deliberately biased middle pulse. Use all launches and test what removing input uniformity changes. Check random complex gates, including drift, basis changes, independent endpoint decompositions, and separate refinement of the product-state optimization. One primary four-pulse comparison with .01 absolute bias and up to .03 of launches erased on the ideal alternative, .001 risks. Fix sample size before draws. Seed 68025, algebra $10^{-9}$, five standard errors.

## Search log

~~~text
site:arxiv.org dephasing bath repeated probes sequential entangle nonclassical noise classical correlated phases mimicking quantum environment minimal number qubits time steps witness
site:arxiv.org quantum memory interaction environment "pure dephasing" classically simulable multi-time statistics Hamiltonian ensemble multi qubit entanglement witnesses correlated phase
site:arxiv.org controlled unitary bus entangling two qubits mediator maximally mixed initial state sequential interaction each once no-go entanglement
site:arxiv.org emitter maximally mixed spin entangled photon pair minimum number photons four cluster generated traced spin qubit localizable entanglement unpolarized
site:arxiv.org noisy spin generation cluster state witness entanglement four consecutive photons spin uninitialized deterministic emission
site:arxiv.org "cluster states" "unpolarized" emitter entanglement without measuring spin first last photons localizable
site:arxiv.org cluster state localizable entanglement photon "first and last" trace emitter mixed stabilizer sequential generation Lindner Rudolph 4
site:arxiv.org minimal number of probes witness nonclassicality of environment qubit interactions non-commuting unitary thermal state temporal entanglement spin bath classical random noise
site:arxiv.org multipartite entanglement correlated dephasing "classical" "environment" diagonal random unitary matrices Gram Schur channels qubit dephasing probes
site:arxiv.org "environment" entangles two qubits "pure dephasing" bosonic mediated classical noise sequential interactions four pulses controlled unitary qubits no go
site:arxiv.org pure dephasing "Kolmogorov consistency" witness quantum noise classical simulable three time spin qubit statistics controls environment commutativity
site:arxiv.org "classical noise" "three" qubit dephasing qubit noise spectroscopy commutator witness three measurements system bath back action infinite temperature Sakuldee Cywinski
site:arxiv.org distinguish quantum noise classical random field probe backaction qubit high temperature mixed bath sequential phase Kick measurement time asymmetric
site:arxiv.org "fully mixed" "back-action" qubit bath sensing sequential measurements classical noise Fink Bluhm
site:arxiv.org "single photon emitter" witness "three" "four" photon cluster state entanglement linearly generated stabilizers unpolarized qubit first last
site:arxiv.org three photon correlator memory measurement "cluster" "XZX" spin photon stabilizer first last
site:arxiv.org "classical noise" "dephasing" "multi-time" quantum bath measurement simulable stochastic model quantum process tensor minimal witnesses entanglement 2026
site:arxiv.org "entanglement witness" four qubit mixed state linear cluster state "stabilizers" product two measurement settings separable sum stabilizer Toth
"photons" "fully mixed" "four" classical separable any sequential "cluster states" unpolarized spin state necessary 4 photons entanglement conditioned outer photons
"minimum" "photons" "initial" spin maximally mixed four necessary cluster entanglement emitted measurement sequential generator
site:arxiv.org minimal length entanglement generation "classical" repeated dephasing probes full separability stationary interaction no entanglement two consecutive photons quantum memory matrix product states
site:arxiv.org "fully separable" controlled unitary "three" maximally mixed ancilla mediated entanglement sequential collisional model
"pure dephasing" "nonclassicality" Hamiltonian ensembles correlated noise quantum process 2026
"Distinguishing Quantum and Classical Baths via Correlation Measurements"  DOI Fink Bluhm
~~~

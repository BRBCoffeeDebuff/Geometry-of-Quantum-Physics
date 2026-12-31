# 28F · A test for a whole train including forbidden histories

28 December 2026 UTC · [Source 303a297](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/303a297a375c12e3733122d5bc0d85e28f4f4465) · [Original questions and search](train-protocol.md) · [Previous calculation](train.md)

**Small claim.** For fixed initial number, symmetric ports and fully coherent given pulse amplitudes, decide full separability of arbitrary finite retained output trains, including exact zeros. Specify when measured data actually establish the hypotheses. Use a separate check of the proposed decision on small states.

**Before extending the claim.** The [preceding screen](train-protocol.md) was saved before the extension, including the zero-support and Hankel queries below. Yu Theorem 1 applies to symmetric qubit weights, Quesada et al. Theorem 1 handles their nontrivial full rank, and Zalar Theorem 2.2 gives the standard generalized Schur complement. Horodecki's support test and the Augusiak et al. symmetry lemma are the relevant structural results. Apply them after checking the assumptions for the time labels and for an unknown common internal direction. A history-dependent state is generally not permutation symmetric. The remaining question is how product-vector supports can meet more than one number sector and share an endpoint. The search concerned known criteria, sparse states, diagonal symmetry, moments and sequential physics. No novelty inference from nonretrieval.

**Checks fixed before implementation.** Use exact arithmetic with real or complex rational amplitudes on binary strings up to length six. Independently compare constructed separable products and mixtures, missing endpoint, missing interior, incompatible ratios, two adjacent intervals, singular Hankel completion and a phase-only change. For three sites enumerate all binary support patterns with uniform nonzero amplitudes and compare against the partial transposes computed directly. A negative partial transpose below $-10^{-8}$ on an alleged separable case or any missed explicitly separable fixture is a failure. Positivity is not assumed sufficient. Include a longer unequal-weight held-out input and a counterexample to extending the rule to a mixed block. Do not round small entries to zero. The [earlier numerical and certified examples](train.md) test the mapping from the conventional quantum apparatus to these scalars.

The comparator is the same joint state from ordinary propagation. Classical recorded histories always admit a mixture of products of basis registers. A material claim requires phase-sensitive readings. This is a structural calculation with no new independent experimental test. Use the already fixed 28E witness, error bound and sample calculation where it applies. Do not infer a robust laboratory claim from exact zeros or add a new threshold.

## Targeted searches from the prior ledger

~~~text
m4008  "separability" "Dicke" states arbitrary subset single rank-one excitation sectors support with zero amplitudes diagonal locally filtered symmetric states
m4009  qubits decomposing Dicke-diagonal states rank-one excitation sectors arbitrary computational support interval Boolean cube product vectors separability Hankel moment cone
m4010  full separability sparse multipartite qubit states with holes in support product vector range criterion face hypercube orthogonal decomposition
m4011  "separability" mixtures zero patterns multipartite product vectors support rectangle rank one slices symmetric excitation preserving states invariant U(1)
m4012  separability qubit mixed states "Dicke" local diagonal filter arbitrary support subcube pure blocks excitation number phases range criterion
m4013  "separability" "product vectors" support graph zero patterns bipartite multipartite states Boolean lattice PSD moment criterion separability face of separable states
m4014  criterion rank one block diagonal with respect to Hamming weight quantum state decomposition coherent state product diagonal symmetry spin orbit filter zero amplitude
m4015  "diagonal symmetric" states sparseness full rank separability trivial zeros only moment cones decomposition across faces n qubits 2026
m4016  quantum information product state support local symmetry number preserving states tensor completely positive rank-1 reductions invariant cone power sums Dicke states 2026
m4017  "multipartite" "Hankel" separability criterion symmetric diagonal states N-qubits 2026 sequential excitation weighted mixtures time pulse product rank one matrices
m4018  Hankel positive semidefinite completion shared endpoint diagonal moment problem Schur complement minimal extension truncated moment sequence pseudoinverse
m4019  separability Dicke qubits "Hankel" PSD Schur complement truncated moment problem boundary extension generalized moment cone pseudoinverse flat matrix
m4020  "separability" rank one U(1) invariant block zeros product separable weights entanglement moment sequence intervals Schur complement constrained subspace qubits
m4021  "orthogonal" "product vectors" separability multiqubit excitation-number diagonal arbitrary holes support patterns faces fixed products zero support
m4022  Dicke diagonal "positive" "Schur complement" entanglement criterion Hankel shifted matrix moments separability arbitrary initial weights
~~~

## Identical pulses, additional screen

After the arbitrary-support checks and before extending to a short equal-pulse rule, screened q-deformed states, superradiance and moments. **Closest identity.** [Berg and Christiansen](https://doi.org/10.1016/j.jat.2011.05.002), published Journal of Approximation Theory 2011, [Sec. 3, Eqs. (11)–(12)](https://arxiv.org/abs/1102.2723) already gives the generalized Stieltjes–Wigert sequence $(p;q)_n q^{-(n+1)^2/2}$ and a positive measure. [Boelen and Van Assche](https://doi.org/10.1016/j.jat.2014.06.012), [Eqs. (1.2)–(1.3)](https://arxiv.org/abs/1310.3960), discusses related weights. The moment representation is known and need not be rediscovered.

Compare [Bassler](https://doi.org/10.1103/qxx1-xr44), published, [p. 3, steps 1–4](https://arxiv.org/abs/2504.13646), and [Bostan](https://arxiv.org/abs/2611.41890), 2026 preprint, Eq. (11), on atomic separability in Dicke superradiance from an excited ensemble. Here fresh retained probes interact in succession and need not be exchangeable. A moment test cannot be applied to their populations alone. Remaining question for nonzero histories and L identical pulses is whether the relevant survival amplitudes need a particular ratio, and whether that ratio suffices. Check complex phases and reverse the proposed magnitude condition. Compare with the general exact procedure for lengths 2–6.

~~~text
m4033  "(a;q)_n" log-normal moments q-Pochhammer Stieltjes-Wigert representing measure geometric random variable Jackson q probability
m4034  "generalized Stieltjes-Wigert" moment problem q-Pochhammer lognormal discrete moments q^-n(n+1)/2 explicit density Christiansen
m4035  "q-Pochhammer" log-normal distribution moment sequence q Stieltjes Wigert q-geometric mixture functional equation probability independent
m4036  superradiance separability proof Dicke state geometric population transition probabilities q deformed bosonic master equation diagonal collective qubit moment measure 2026
m4037  "separability" Dicke geometric sequence weighted moments q-Pochhammer q deformed spin coherent state entanglement pulse trains emitted qubits
m4038  "sequential" bosonic stimulation "q-deformed" qubit entanglement Jaynes Cummings no emission probability geometric progression micromaser
m4039  "q-deformed" Dicke mixtures entanglement separability lognormal moments q factorial spin coherent states resolution identity
m4040  "Stieltjes-Wigert" polynomials Dicke states Hankel entanglement witness separability q-cavity
m4041  quantum "sequential" generation "q-Dicke" states cavity photons commutation deformation repeated qubit emission symmetry
m4042  "q-binomial" "moment sequence" infinite product geometric random variable mixing distribution q-Pochhammer operator moment problem
m4043  "generalized Stieltjes-Wigert" "moment sequence" Berg Christiansen generalized Stieltjes Wigert polynomials q p q sequence Hankel
m4044  generalized Stieltjes-Wigert polynomials moment sequence Christiansen Berg kernel polynomials q^(n+1)^2 p moments inversion
~~~

## Weak resonant pulse follow-up

Screened the elementary small-pulse application of the equal-ratio rule before computing it. [Daryanoosh et al.](https://doi.org/10.1103/PhysRevA.98.062104), PRA 2018, [abstract and Sec. II](https://arxiv.org/abs/1807.02169), derives reduced-system dynamics from repeated quantum interactions with qubit environments. The output retained here is the complementary train. [The single-mode exact trigonometric amplitudes](when-protocol.md) already occur in Ghosh et al. (10)–(12). Test the full three-register criterion on the weak resonant branch, comparing a geometric survival amplitude matching the leading transfer rate. Verify the leading power of the determinant with independent high-precision evaluation of the actual strings and compare to the two-register criterion. This checks one mathematical consequence of the earlier proof, without claims about a continuous monitoring limit or priority.

~~~text
m4045  quantum micromaser "weak coupling" sequential atoms superradiance weak pulse entangled output atoms absence entanglement expansion Markovian limit three pulses
m4046  "micromaser" "tripartite entanglement" atomic beam short interaction time entangled output consecutive three qubits weak excitation
m4047  "weak interaction" repeated interaction cavity bosonic mode output qubits entanglement separable superradiance quantum trajectories exponential no jump temporal mode
m4048  "no-jump" conditional survival amplitude log concavity cos sqrt geometric progression entanglement weak Jaynes Cummings repeated collision model time
m4049  "ln cos" sqrt x log concavity cosine tan sqrt x inequality power series monotonicity concave function
m4050  "sequential" "weak" identical pulses micromaser Jaynes-Cummings entanglement without pair correlations weak continuous limit three atoms
m4051  repeated interactions amplifier pure birth linear process emitted photons output temporal modes separable thermal stimulated excitation quantum-limited amplifier vacuum idler
m4052  "weak" "micromaser" atoms entanglement three cavity passing Fock state short time behavior single excitation photon-number statistics
m4053  separability output pure birth Lindblad bosonic stimulation vacuum random phase mode quantum limited amplifier superradiance temporal entanglement wavepacket 2026
~~~

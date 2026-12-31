# 68Z · Can one perfect correlation force the visible part of a hidden interaction?

31 December 2026 UTC · [Source 9e7d249c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9e7d249c40bfe149b01aee392cd93906654f1abb) · [Plan](../RESEARCH_PLAN.md)

## Target and assumptions

Seek a converse to the [one-cell construction](firstfour.md). With a fixed finite-dimensional isometry emitting one binary system per step and no other outlet, assume one trusted expectation $\langle X_1 Z_2 X_3\rangle=1$ from a faithful initial memory. Start with controlled gates, then try removing even the assumption of unitaries conditional on the two routes. Does a two-dimensional factor have to be present? Can we determine the operation on it and which residual memory is invisible? Separate the process from the initial state, and test longer outputs when the preparation is stationary. An exact implication is not a finite-precision claim.

## Prior work

* [Else et al., Theorem 1, Lemma 2 and (3)–(4),(8)](https://arxiv.org/pdf/1201.4877#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.108.240505), obtain a protected factor and a residual factor for projective symmetries of matrix product states. [Haegeman and Verstraete, Theorem 1](https://arxiv.org/pdf/1611.08519#page=7), [Annual Review](https://doi.org/10.1146/annurev-conmatphys-031016-025507), give uniqueness up to a change of basis for injective tensors.
* [Guţă and Kiukas, Definition 2 and Theorem 2](https://arxiv.org/pdf/1402.3535#page=6), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-014-2253-0), identify equivalence of **primitive** isometries from the full stationary output. [Earlier experiments and neighboring stabilizers](firstfour-protocol.md) already establish the example and use these correlators. [Navascués and Vértesi, Eq. (5)](oddlevels-protocol.md) gives the matrix-word method. Searches included later hidden-process identification, sequential emitters, stabilizer learning and symmetry-protected wires. Indexed material only. No claim of priority. The smaller implication worth checking uses a single expectation, permits nonminimal memory and asks exactly how much of a generator it fixes.

## Predeclared checks

Turn saturation into identities of length-three matrix words. Try to derive equal singular values by summing over later labels, then look for anticommuting operators. Check real and complex cases, signs, multiple copies with unrelated spectator dynamics, a memory with unused subspace, changing gates and noise. Verify the prediction on later trains independently by repeating the isometry and by direct cluster preparation. Include a finite-data falsifier of a necessary consequence with .01 absolute bias and .001 risks, and make explicit which inference would require an exact equality. Seed 68026, algebra $10^{-9}$ and five standard errors. Conventional comparator is the isometry itself with quantum readout.

## Search log

~~~text
site:arxiv.org translation invariant sequential cluster state generation matrices unique representation spin 1/2 virtual Pauli tensor product junk self testing stabilizer
site:arxiv.org "fundamental theorem" matrix product states noninjective canonical form uniqueness cluster state finite length virtual unitary primitive span blocked
site:arxiv.org certify sequential photon source cluster state stabilizers reconstruct hidden spin operations photons only transfer matrix self testing
site:arxiv.org stabilizer "rigidity" translational invariant matrix product states quantum emitter exact cluster state Pauli operators virtual qubit
site:arxiv.org cluster "identity gate" quantum computational wire protected subspace junk system projective representation virtual symmetries 1D cluster state Else Bartlett
site:arxiv.org MPS cluster SPT Pauli factorization symmetry nontrivial projective representation virtual junk wire tensor Else Browne gate
site:arxiv.org sequential cluster generation spin photon robust self-testing memory hidden isometry unitary characterization 2026 Lindner machine gun correlation transfer operator
site:arxiv.org maximally entangled quantum memory witness sequential measurement dimension minimal rigidity Pauli anti-commuting star algebra self testing temporal correlations
site:arxiv.org qubit algebra anticommutation rigidity Clifford irreducible representations factorization split self test Pauli projective stabilizer 2025
site:arxiv.org local reconstruction of matrix product operators virtual algebra uniqueness Pauli symmetry stabilizer cluster propagation Hamiltonian ground state hidden automaton
site:arxiv.org "generating" "cluster state" "sequential" uniqueness emitter Hadamard spin single generator photon stabilizer only reconstruction process selftesting
site:arxiv.org cluster "matrix product" stabilizer transfer matrix MPS reconstruction spin emitter process tomography minimum memory quantum Markov
site:arxiv.org "cluster state" sequential "equivalent" "ancilla" controlled gate Hadamard generation "unique" emitter graph state fixed repeat unitary
site:arxiv.org robust "cluster state" short-range correlations near perfect stabilizer sequential "photonic" characterization self calibrating unknown emitter
site:arxiv.org "cluster state" injective matrix product state stabilizer constraints "Pauli" matrices fundamental theorem physical symmetries
site:arxiv.org exact rigidity tensor factor syndrome algebra Pauli "anchored" controlled unitary "temporal correlations" certification qubit dimension transfer operator
site:arxiv.org "cluster" photonic generation transfer operator "reconstruction" entanglement characterization emitter 2025 2026
"matrix product states" symmetry protected quantum computational wire junk space cluster state theorem Else "cluster phase" 2025 2026
site:arxiv.org "cluster state" stabilizer unique translation invariant ground state "mixed" MPS bulk stabilizers local constraints boundary degenerate canonical tensors Kraus operators
site:arxiv.org hidden quantum Markov models stationary faithful state uniqueness minimal "pure" output finitely correlated states cluster algebra generated matrices
site:arxiv.org cluster state local constraints exact rigidity selftest directed generation photonic measurement register mixed ancilla stationary MPS representation
site:arxiv.org "matrix product" "relations" "algebra" exact ground states stabilizer spin Hamiltonian Fannes Nachtergaele Werner transition operator Pauli Clifford algebra
site:arxiv.org reconstruction of quantum Markov chain parameters output equivalent isometry ergodic stationary state Guta Kiukas unitary gauge
site:arxiv.org cluster state stabilizer algebra self-testing perfect correlation quantum Markov chain Clifford operator unique virtual symmetry Kraus dim 2026
~~~

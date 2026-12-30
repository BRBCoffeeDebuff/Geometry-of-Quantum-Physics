# 54Q · Does each energy edge have to carry a balanced reference?

30 December 2026 UTC · [Source f1788f3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f1788f32b23c5e90d96453af94837a33fb51c405) · [Plan](../RESEARCH_PLAN.md)

### Test to run

Keep [54P's two carrier energies](levelcycle-proof.md) with three ticks per photon, two ticks per qubit and exact recovery and resource return. Ask when tracing both internal labels and the carrier on a single move must leave the external reference maximally mixed. Compare the smallest nine-label scalar candidate with higher ranks up to two per energy, uniform weights within each energy, arbitrary finite widths. Examine the roles of one versus two optical modes and try to attain a smallest viable shift design. Hold separate the claim about the number of modes when more than one photon is allowed.

### Prior checks

* [Kovačević, Stanojević and Šenk, §2 first paragraph](https://arxiv.org/pdf/1402.3175#page=2), [published](https://doi.org/10.1134/S0032946015020027), give the familiar forest criterion for fixed row and column marginals, citing earlier work. Cancelling a traceless matrix on a leaf is an entrywise application. [Chen and Yang, Theorem 1](https://arxiv.org/pdf/quant-ph/0006051#page=1), preprint version, bound the entanglement increase due to a transmitted qubit. Ordinary subadditivity gives the relevant dimension bound.
* [Baguette et al., discussion after Eq. (28)](https://arxiv.org/pdf/1407.1738#page=5), [published](https://doi.org/10.1103/PhysRevA.90.032314), describe the symmetric four-qubit state with maximally mixed symmetric pair reductions. [Four-photon tetrahedron experiment, Eq. (21)](https://arxiv.org/pdf/2310.17150#page=5), [published](https://doi.org/10.1364/OPTICAQ.510125), supplies explicit coefficients. Use this known state for its pair geometry, with different physical index assignments. Four photons are not required by the algebra.
* [The last marginal comparison](levelcycle-protocol.md) covers compatible symmetric states. The target is the consequence of these ingredients for the dimension and exact return of a specific communication task. Searches by conservation, marginal compatibility and optical realizations were selective. No priority claim.

### Predeclared checks

Test ordinary edge probabilities against the stronger reference constraint, including a loop after allowing another photon number. Verify simultaneous fixed marginals, energy and local isometry, test four uses and a held-out longer sequence with a complex entangled input, and retain a phase-corrupted control. Repeat the finite rank relaxation including the new necessary constraint on the same grid, with $10^{-8}$ decision and $10^{-9}$ tensor tolerances. Check the small result analytically. Identify what makes an apparatus measurement distinguish two implementations with the same field and deposit histograms.

## Queries

~~~text
1 tetrahedron spin two maximally mixed symmetric two-qubit reductions four qubit symmetric Dicke state exact coefficients pair entanglement
2 site:arxiv.org maximally mixed symmetric 2 qubit reduction 4 qubits tetrahedral state anticoherent Dicke explicit tetrahedron state second order entanglement
3 site:arxiv.org pure symmetric four-qubit state maximally mixed reduced triplet symmetric subspace two anticoherent state tetrahedron Klyachko spin two
4 site:arxiv.org quantum channel quantum error correction fixed instrument branch effect scalar partial annilation exact nondisturbance paths energy current quantum conservation flow network hidden measurement
5 site:arxiv.org quantum flow conservation positive operator valued network measure marginals stationary exact coherent path energy conservation bipartite state quantum walk currents
6 site:arxiv.org qubit sequential transmission through constrained energy conservation catalyst fixed entry quantum information no information without disturbance probabilities quantum effect operator scalar branch
7 site:arxiv.org tetrahedron state anticoherent Dicke maximally mixed symmetric t-design tetrahedron spin 2 Baguette Martin 4 qubits measure rotations
8 site:arxiv.org maximally mixed symmetric subspace reduced density matrices spin tetrahedron second order anticoherent tetrahedral Majorana spin states explicit 2024 2025
9 site:arxiv.org transportation polytope fixed marginals acyclic support forest vertex characterization bipartite tree uniqueness coupling fixed margins extreme point Klee Witzgall
10 site:arxiv.org quantum coupling marginal transportation polytope tree extreme POVM scalar matrix valued unique positive couplings commuting effects
11 site:arxiv.org quantum error correction bipartite graph pure-state conditional independence scalar quantum marginals no hiding quantum erasure codes edge constraints
12 site:arxiv.org quantum communication cost entanglement generation qubit transmission increase entanglement at most one ebit entropy subadditivity noiseless channel dimension
13 site:arxiv.org quantum information theory communication cost entanglement increase bounded by entropy of transmitted system entanglement capacity channel pure state subadditivity catalyst
~~~

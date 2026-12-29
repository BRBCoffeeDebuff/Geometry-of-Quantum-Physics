# 41O · Is the nearest free state the fastest starting point?

29 December 2026 UTC · [Source b83a37b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b83a37b2c66e9de1c357c7d23115dde645736fec) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Take three fermions in exactly six orthogonal orbitals and the [wave of 41M](six-proof.md). Allow an arbitrarily chosen starting determinant. Charge for the time integral of **half the instantaneous spectral range** in the whole three-particle sector, divided by $\hbar$. Which shortest projective paths are available when the generator contains only one- and two-body terms? Seek a uniform lower bound strictly above the unconstrained angle and compare the nearest determinant to one already promoted particle.

* [Zhang and Mauser, PRA 94, 032513, Eqs. (59)–(63)](https://arxiv.org/pdf/1510.05634#page=7) give $4/9$ as maximum squared overlap and the optimal orbital rotation. Compare [configuration interaction expansions, Lemma 1](https://arxiv.org/pdf/1602.00578#page=5) for the missing singles at a closest determinant. The familiar [Slater–Condon rules, §6.6](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Advanced_Theoretical_Chemistry_%28Simons%29/06%3A_Electronic_Structure/6.06%3A_The_Slater-Condon_Rules) exclude a direct matrix element to a complementary determinant differing in all three occupied orbitals.
* Closest dynamical comparison, [The fastest generation of multipartite entanglement with natural interactions, NJP, Eqs. (7)–(8), Fig. 3 and Appendix on optimal W creation](https://arxiv.org/pdf/2303.09238#page=3) ([journal](https://doi.org/10.1088/1367-2630/acf953)). A fixed all-zero input, orthogonal to W, reaches its speed limit under a two-body Hamiltonian. Here the starting determinant is a choice. Include time-dependent controls without permutation symmetry. Do not assume one particle per pair during the evolution.
* See also [Optimal preparation of the W state for qubits with XY coupling, Eq. (1) and protocols](https://doi.org/10.1209/0295-5075/ae5c32), [entangled brachistochrone, §III](https://arxiv.org/pdf/0912.3120#page=3) and [a recent control preprint](https://arxiv.org/abs/2612.43992). Fixed spin hardware and unrestricted fastest paths respectively address parts of the comparison. Access to the XY article was via excerpts.
* [Boscain et al., three-level synthesis](https://arxiv.org/abs/quant-ph/0409022) and [the control tutorial, §8, Eqs. (30)–(31), Propositions 6 onward](https://arxiv.org/pdf/2010.09368#page=27) treat a forbidden direct link and the Grushin sphere. Attribute this control geometry to prior work. We need a bound valid uniformly over terminal overlaps of a Slater determinant and its complement, including trajectories leaving the spin encoding.
* Search included geometric entanglement, speed limits with few-body terms, earlier state-transfer geometry, later W protocols, charging and fermionic selection rules. Public manuscripts, journal excerpts and abstracts accessed. Priority is unestablished.

## Fixed comparison

1. Compare unrestricted ray rotation, pairwise motion from a closest determinant, motion from a single promoted orbital, and the optimum over **all** determinants. Use fixed particle number, closed evolution, no ancilla, no controls of zero cost during the run other than scalar phases. The free initial choice has zero preparation cost by definition. Seek quantitative lower and upper bounds. Mere failure of an exact geodesic leaves a possible arbitrarily small penalty.
2. Check extremal and random complex determinants, a deliberately allowed three-body shortcut, a bounded pairwise construction and random nonsymmetric Hamiltonians varying in time. Work with all 20 amplitudes. Compare a matrix exponential, an independent time stepper with refinement, and analytic motion where available. Check the exclusion of a direct matrix element separately. Use $10^{-9}$ algebra tolerance and $10^{-8}$ refined state tolerance, frozen seeds 4117 and 4118. Hold out complex orbitals and piecewise controls from analytic examples.
3. Predeclare one primary discrimination test if a gap survives, a known closest preparation versus the pairwise ceiling at the cost of the explicit single-promotion route. Use the calibrated whole-register target test, all triggers, midpoint of the gap in success probability, absolute bias at most one tenth of that gap per hypothesis and one-sided risks .01. Compare the standard quantum Hamiltonian and an ordinary network of 20 complex amplitudes with matched links. Label the premise actually tested. Retain failure of any claim of optimality without proof.

## Queries

~~~text
1 minimum time generation W states few-body interactions two-body Hamiltonian quantum speed limit time optimal Dicke states entanglement
2 Fubini Study geodesic closest product state W three qubits two body Hamiltonian time optimal minimum energy quantum brachistochrone entangled W state
3 Slater determinant fermionic entanglement quantum speed limit nearest Slater determinant two-body Hamiltonian preparation quantum battery geodesic
4 time optimal generation W states three spin two-body interactions speed limit geodesic three-qubit unitary minimum time collective spins optimal control W entanglement
5 quantum speed limit W state preparation two body experimental measurement time optimal two-body interaction K-local Borras Lieb-Robinson entangling capability
6 geodesic saturation quantum speed limit Hamiltonian few-body interaction charging batteries W states multipartite geometric measure entanglement arbitrary unitary controls k-local speed limits
7 minimum time W 3 qubits generation nearest product state geometric measure k local 2 local Hamiltonian optimal controls brachistochrone W entanglement operator norm
8 W states fastest generation multipartite entanglement with natural interactions 2-body constraints state preparation time dependent control speed limit three qubits product state
9 three-level quantum optimal control Boscain sub Riemannian distance sphere three level transfer arbitrary initial final state two controls no direct coupling Grushin spherical metric
10 Speed limits three level Lambda bounded spectral width Hamiltonian forbidden coupling maximal transition amplitude qutrit quantum distance
11 nearest slater three fermion six orbital W state canonical form overlap complemented determinant occupation Zhang Mauser Brueckner
12 quantum speed limit fermion determinant Slater-Condon one two body 3 excitation ground state pair hopping fermionic state time to prepare triple excitation W
13 sharp Grushin hemisphere distance explicit formula sub Riemannian Boscain sphere time optimal state three level minimum energy metric
14 'Fastest generation' W states from arbitrary product initial state two-body interactions time geometric speed limit three qubits symmetric Dicke state 2026
15 Boscain Charlot Gauthier complete optimal synthesis three-level 2 lasers SU(3) Grushin sphere sub Riemannian minimal time quantum control arxiv
16 Slater Condon rule matrix elements determinants differ by 3 orbitals two body interaction Slater determinant chapter
17 geometric measure W product quantum entanglement generation geometric lower bounds for interacting spin time optimal states speed limits k-local Hamiltonian W state
18 minimum time efficient entanglement generation product initial state geometric measure W state maximum overlap three qubit arbitrary product state time-optimal energy range
19 arXiv W state XY coupling optimal preparation single excitation minimum time rotation star networks maximum eigenvalue one excitation
20 site:chem.libretexts.org Slater-Condon rules "three" mismatches one two electron operators
21 "The fastest generation" W state alternative initial states k-local brachistochrone bounded energy range GHZ Dicke geometric optimization 2026
~~~

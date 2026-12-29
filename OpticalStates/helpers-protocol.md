# 41P · Can hidden orbitals shorten the route?

29 December 2026 UTC · [Source 3077c16](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3077c16193109bd2f57db8a50dda235f60d9bea1) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Keep the [41O](detour-proof.md) three-pair target but allow any finite set of other fermion orbitals. Start with any **global** Slater determinant, even with particles shared across the measured and unmeasured orbitals. End with the target locally. No restriction on the remaining state. Charge the spectral half-width on the whole fixed-number sector during closed one- and two-body evolution. Compare the minimum integrated cost to $\arccos(1/\sqrt3)$.

* [Klich, Eqs. (5)–(7)](https://arxiv.org/pdf/quant-ph/0406068#page=2) gives the paired decomposition for a split Fermi sea. [Peschel, Eqs. (8)–(12)](https://arxiv.org/pdf/cond-mat/0212631#page=2) gives the diagonal reduced state. [Full counting statistics, Eqs. (10)–(11)](https://arxiv.org/pdf/cond-mat/0701620#page=2) gives the product structure of the counting law. The parity product and independence of the natural occupations are prior work. The original [optimal Slater bound, Eqs. (59)–(63)](https://arxiv.org/pdf/1510.05634#page=7) still limits the local weight to $4/9$ by [41M](six-proof.md).
* [Albeverio and Motovilov, Theorem 2](https://arxiv.org/pdf/2011.02778#page=5) relates the angle of an evolving subspace to a coupling block. [Speed limits and locality, review](https://doi.org/10.1088/1361-6633/acfaae) surveys other assumptions including spatial locality. The [three-level geometry and direct link exclusion](detour-protocol.md) motivate tracking the weight of the **entire** sector differing by at least three substitutions from the start.
* [Recent single-occupancy swapping preprint, introduction and setup](https://arxiv.org/pdf/2608.29933#page=1) uses measurements on a Gaussian input. Conditioning is a different resource. [The W generation paper following Eq. (6)](https://arxiv.org/pdf/2303.09238#page=2) fixes the initial qubit state. Neither fixes this cost for a local target and a delocalized initial state.
* Screen included earlier free-fermion partitions, later work on Gaussian marginal states, number parity, subspace speed limits, auxiliary systems, measurement assistance, and geometric costs. Journal articles, public manuscripts, abstracts and excerpts were available. No priority conclusion. The open step is a uniform **joint** constraint on initial overlap and final weight in inaccessible configurations when the final auxiliary state is arbitrary.

## Comparison

1. Test both a factorized free input and completely delocalized ones. Try to extend the squared overlap inequality of [41O](detour-proof.md) to a local pure target times any pure auxiliary state. Check all possible final auxiliary superpositions where numerically practical. Permit temporary excursions, including changes of local particle number. Include an initially correlated resource and a conditional projection as broken controls.
2. Check by exterior minors in the original register and by counting substitutions in a rotated basis. Compare against a second calculation from the projected count operator or probabilities on principal orbital pairs. Use $10^{-9}$ tolerance, seeds 4119 and 4120, vary the coupling to hidden modes, and hold out generic complex frames with a multidimensional target subspace. Verify the attaining generator across all local particle counts. Keep sampling separate from the finite matrix comparison.
3. At budget $\arccos(2/3)$ seek a conservative, input-independent ceiling on local fidelity for any allowed free start. Compare to a direct unrestricted rotation reaching certainty. If a gap survives, use a midpoint rule with bias one tenth of the gap on each prediction and .01 one-sided error. Keep all triggers. Compare against ordinary fermionic dynamics and a classical matched amplitude network. Account for the cost of calibrating unmeasured modes.

## Queries

~~~text
1 fermionic quantum speed limit ancilla assisted time to generate entanglement W state two body ancillas arbitrary spectators optimal generation energy spectral range
2 conditional Slater determinant projections spectator ancillary orbitals state preparation distance Grassmannian exterior powers fermionic linear optics contraction pure target local fidelity
3 fermionic linear optics number measurement Slater determinants Bravyi projection conditional Gaussian occupancy Slater determinant sampling marginal Schur complement
4 quantum speed limits subsystem entanglement generation with ancillary systems global arbitrary pure state ancilla Hamiltonian norm k local interaction bound assisted product initial minimal time
5 fermionic entanglement spectrum Slater decomposition pairing modes bipartition independent pairs mixed states natural orbital overlap correlation matrix Peschel Klich
6 quantum speed limit for local preparation of multipartite W states two body interaction ancillas auxiliary systems fermions Slater-Condon
7 Klich free fermion decomposition modes Fermi sea particle number fluctuations Bernoulli generating function independent subsystem entanglement Peschel parity eigenvalues
8 fermion counting statistics particle number parity detector correlation product determinant Klich Levitov Bernoulli eigenvalues mean particle number Slater determinant distribution variance
9 fermionic gaussian Slater maximal overlap with non-Gaussian target ancilla multiplicative fidelity marginal free fermionic ancilla non Gaussian state extent
10 preparation time quantum speed limit entangled states Hamiltonian norm energy spread ancilla assisted speeding up process k local initial states ancillary degrees shortcuts reduced state
11 ancillas preparation fermionic states with two-body interactions localized speed limit geometry W state fidelity ancillary catalyst integrated energy cost control
12 quantum speed limit subspace coupling probability leakage bound orthogonal subspaces forbidden transition Hamiltonian integrated interaction norm Albeverio Motovilov
~~~

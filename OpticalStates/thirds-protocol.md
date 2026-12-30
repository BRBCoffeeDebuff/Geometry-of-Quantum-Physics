# 54O · Can a reusable receiver take two thirds of the carrier gap?

30 December 2026 UTC · [Source 2d8c1be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2d8c1be3146260b13f1f18b3321177c8aa5d1e55) · [Plan](../RESEARCH_PLAN.md)

### Small claim and budget

Use [54N's assumptions](smallerstep-proof.md) for a single unknown qubit with exactly restored pure shared state and zero initial receiver charge outside that state. Allow arbitrary finite internal degeneracies but no spare signal. One packet costs three ticks. The only fresh supply is two ticks on every use. Test whether the negative entry in the earlier three-position attempt is necessary. A counterexample must have orthonormal local columns on the sender side, orthonormal inverse rows on the receiver side, and the same joint state returned including every relative phase. Compare with independent transmission in two one-photon modes, the quarter-step device, and a failed equal-dimension design. No claim of a new energy scale.

### Prior work

* [Bryan et al., §2, Eqs. (2.8)–(2.13) and Appendix A](https://arxiv.org/pdf/1801.03508#page=13), [published](https://doi.org/10.22331/q-2019-01-06-115), already classify pure states with all three single-system reductions maximally mixed in dimensions $2,B,C$. Eq. (2.10) gives explicit unequal-dimensional amplitudes. Compare [tripartite constructions](https://arxiv.org/abs/2001.08821). Use that known geometry as a component. The present problem requires *two pairs* of fixed marginals in the presence of vacuum and a one-photon complement at prescribed energies, plus compatibility around the cycle.
* [Lipka-Bartosik, Wilming and Ng, Fig. 7 and the discussion starting at Eq. (80)](https://arxiv.org/pdf/2306.00798#page=20), [published review](https://doi.org/10.1103/RevModPhys.96.025005), covers cyclic label changes in strict catalysis. [Catalytic teleportation after Eq. (10)](https://arxiv.org/pdf/2102.11846#page=3), [published](https://doi.org/10.1103/PhysRevLett.127.080502), permits classical communication. Our labels remain coherent, there is no side message and each use must deliver its own qubit.
* [Quantum Channel Capacities Per Unit Cost, Eqs. (177)–(178)](https://arxiv.org/pdf/1705.08878#page=14), [published](https://doi.org/10.1109/TIT.2018.2854747), permits unbounded asymptotic information per photon. That limit does not impose a fixed payment after each use. See also the [one-step result](commonstore-proof.md) and [earlier exact-return screen](smallerstep-protocol.md). Search and citation coverage selective. No priority inference.

### Before testing

Try three pairs of levels with the previous probabilities first. Test small unequal ranks in both directions, zeros, failure of positivity, an extra spectator multiplicity and shuffled phases. Test more ranks than used to choose the construction. Verify without using an imposed winner or count law. Compare an analytic rank bound, direct complex matrix contractions over at least two uses and an independent test of the full isometry on a reference input. Require errors below $10^{-9}$. Resolve all mode labels. A receiver flag outside its intended support is a failure, including on dephased runs. Measure joint return in a separate arm from field number. Provide a finite test and distinguish an existence construction from optimality.

## Queries

~~~text
1 exact catalytic transmission qubit frequency photon gap two thirds emission fixed work shared pure catalyst vacuum superselection resource returned minimum one shot energy cost quantum information
2 site:arxiv.org exact catalytic entanglement aided zero error channel conserved energy qubit energy gaps vacuum cost noiseless state superposition return
3 site:arxiv.org reversible exact catalytic quantum information transmission quantum state transfer communication noiseless coherent shared reference charge superselection resource cyclic shift direct sum catalyst
4 site:arxiv.org quantum marginal problem isometry maximally mixed two marginals qubit subspace tripartite heterogeneous AME existence dimensions 2 k k+1 tensor
5 site:arxiv.org exact catalysis quantum coherence gap rational transition nonclassical catalyst clock cycle quasienergy coherent superselection charge transfer rational fractional energy shifts
6 site:arxiv.org one-shot quantum communication resource carried by vacuum zero error finite-dimensional energy conserving exact state transmission shared energy coherence reference frame
7 site:arxiv.org maximal entanglement tripartite locally maximally entangled 2 b c SU(2) representation integer c multiple difference Bryan Clebsch Gordan
8 site:arxiv.org multi copy transformation catalysis exact cyclic shifting catalyst increasing dimension entanglement pure correlated direct sum resource conversion clock multipartite
9 site:arxiv.org quantum communication vacuum mean photon shared entanglement energy conservative channel physical optimization capacity cost preserving entanglement catalyst quantum noiseless basis modes superselection exact return
10 site:arxiv.org entanglement thermal operations energy-preserving catalyst energy transfer clock shared catalysts nonlocal reference frame shift energy conservation quantized 2026
11 site:arxiv.org constructing pure state three maximally mixed marginals 2 times m times m+1 Clebsch Gordan decomposition qubit bases explicit coefficients
12 citation 'Locally Maximally Entangled States of Multipart Quantum Systems' 2 m m+1 example tensor coefficients heterogeneous 2024 2025 2026 tripartite entanglement quantum marginal existence
13 site:arxiv.org heterogeneous AME tripartite 2 dimension explicit coefficients qubit 2 n n+1 spin representation locally maximally entangled 2025 2026
14 site:arxiv.org quantum marginal compatibility tripartite two marginal pure isometric subspace state tensor entanglement catalyst qubit cyclic dimension 2 3 4
~~~

# 54P · Can the two-thirds receiver be built out of simpler energy shifts?

30 December 2026 UTC · [Source 9b37832](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b378325f37d2ecf0f9c16f4c6b72aa774d02b37) · [Plan](../RESEARCH_PLAN.md)

### Comparison

Use [54O](thirds.md) under the same assumptions, with total prearranged energy allowed to vary. Minimize the largest occupied multiplicity at any level first, then count joint labels, optical modes, and the highest occupied level separately. Target one or two internal states per level, exact transfer for arbitrary input qubit, a consumed two-tick source, an exact two-tick receipt and a returned reserve. One field excitation costs three ticks. Test whether two simple moves suffice, with vacuum raising the source by two ticks and one photon lowering it by one. No field measurement or classical protocol at runtime. Test if a count of paths supplies both required marginals or leaves a boundary problem.

### Literature

* The [preceding screen](thirds-protocol.md) covers the cyclic catalyst and tripartite state ingredients. The [two fixed marginals](commonstore-proof.md) and [vacuum rank bounds](thirds-proof.md) constrain local flows. The stationarity equation for a finite Markov chain and conservation of probability across a cut are elementary. A solution only supplies the diagonal data.
* [Compatible quantum correlations, Theorems III.1–III.2](https://arxiv.org/pdf/1305.1342#page=8), [published](https://doi.org/10.1103/PhysRevA.88.032323), characterize simultaneous extensions of certain symmetric two-particle states. Compare [work on entanglement transitivity, Fig. 2](https://arxiv.org/pdf/2203.08023#page=3), [published](https://doi.org/10.1038/s41534-022-00616-1). Here one marginal can be diagonal and another a mixed state excluding a Bell direction. Both are prescribed by an energy sweep across the same internal labels. Need an explicit purification satisfying both and reusing the same field modes at different energies.
* Catalysis searches include [entropy and reversible catalysis](https://doi.org/10.1103/PhysRevLett.127.260402) and [the earlier exact-return comparison](repaid-protocol.md). Searches are selective, with no priority claim.

### Tests

Use the shortest nondegenerate obstruction, a symmetric ladder and a deliberately incompatible boundary or phase control. Solve the necessary flow conditions before completing amplitudes. Scan widths up to twelve, verify normalized probabilities by an independent stationary calculation, and reconstruct both ends as local isometries. Check an unknown entangled message, several repetitions and complete dephasing. Hold out additional widths or phases. Tolerance $10^{-9}$ in normalized units. Compare explicitly with the 18-label, 15-mode, five-tick reserve. Do not infer global minimum dimension from one construction.

## Queries

~~~text
1 catalytic exact transmission qubit vacuum low energy zero error deterministic shift returned resource Markov stationary flow phase reference energy nonlocal catalyst cyclic
2 site:arxiv.org pure entanglement catalyst exact return energy transfer quantum communication catalytic clock stationary distribution charges qubit superselection catalyst finite size
3 site:arxiv.org thermodynamics catalytic transformations cyclic permutations probability flows catalyst exact energy conservation qubit transition finite bath shift Gibbs stochastic coupling
4 site:arxiv.org locally maximally entangled subspace complement kernel conditional quantum marginal constraints qubit 2 k symmetric subspace extension spin Werner isotropic singlet monogamy
5 site:arxiv.org quantum marginal problem isotropic states star qubits compatible tripartite simultaneously Werner maximal entanglement compatible Schur Weyl cloning regions
6 site:arxiv.org quantum state isometry conserved charge message opposite energy shifts finite catalyst vacuum exact communication quantum marginal flow charge reference resource
7 site:arxiv.org joint extension isotropic Werner state marginal qubit quantum cloning asymmetric universal compatibility trapezoid correlations sharable Werner tripartite
8 site:arxiv.org quantum marginal problem compatibility of separable states with same classical correlations commuting conditional independent quantum Markov chain
9 site:arxiv.org quantum information energy conservation discrete ladder battery defect triangle phases coherent transmission qubits vacuum state two uncorrelated marginal maximally entangled states
10 site:arxiv.org nonlocal quantum state transfer resource energy exact noiseless energy constraints information transfer with catalysts one shot optical capacity cyclic stationary Markov chain
~~~

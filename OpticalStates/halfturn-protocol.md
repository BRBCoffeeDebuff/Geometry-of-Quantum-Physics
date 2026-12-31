# 51Y · Can an intermediate record with just half-turn symmetry reproduce the three-mode optimum?

30 December 2026 UTC · [Source 797f8bc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/797f8bc4112b0166fa623ce9d264fccfc84e51e3) · [Plan](../RESEARCH_PLAN.md)

## Exceptional symmetry

Retain [51X](polyclock-proof.md) with $q=2$. Ask whether a record with an involution (a map that undoes itself) under a half-turn, passed through an arbitrary three-symbol channel, attains the direct optimum. Allow degeneracies, mixed states, arbitrary outcomes and any decoder. Require at least a strict separation or a matching simulation. Try to reduce the sharp constant to a small optimization. Include both the fixed $(3,\sqrt6,1)/4$ and the energy-constrained preparation. No outcomes available at decision time besides the three symbols and the late opposite pair.

## Prior comparison

* [Heinosaari, Reitzner and Stano](https://doi.org/10.1007/s10701-008-9256-7), introduction, give the standard compatibility obstruction for sharp observables. [Guerini et al., section on simulation by a single measurement](https://doi.org/10.1063/1.4994303) gives the joint-measurement interpretation of post-processing. [Carmeli, Heinosaari and Toigo, Thm 2](https://arxiv.org/pdf/1812.02985#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.122.130402), characterize incompatibility by a discrimination game with prior or posterior information. Here the game and orbit are restricted.
* [Bae and Hwang](https://doi.org/10.1103/PhysRevA.87.012334) treat optimal qubit discrimination by geometry. Use ordinary positive matrix duality and the two-state Helstrom formula if the parity blocks allow it. [51V](anglebins-protocol.md) records the standard optimality conditions. The three effects here share the geometry of edges of one triangle. Available texts only, no priority inference.

## Checks before calculation

Test whether requiring all three edges to be active is consistent with complementarity. Check a repeated vertex, zero upper-mode amplitude, zero mean, and the known two-column alias. Compare the optimum to independent searches over nonregular triangles, an explicit joint measurement at the claimed value, and every previously solved cyclic subgroup where relevant. Absolute target $10^{-8}$ for independently computed optimal scores, including refined finite-angle quadrature. Distinguish an exact expression from a numerical optimization.

## Queries

~~~text
1 joint measurability trine POVM antitrine qubit covariant phase measurement 3-outcome compatibility inversion opposite phase rotation binary measurements
2 site:arxiv.org joint measurability two ternary measurements rotated trine antitrine effects covariance mirror conjugation quantum random access codes simulability threshold three output
3 site:arxiv.org Helstrom optimum of three qubit states weighted Bloch sphere minimum enclosing ball unnormalized states discrimination cyclic group geometrically uniform
4 site:arxiv.org joint measurement compatibility qutrit Fourier bases half turn phase shifts monomial discrimination postmeasurement information two outcomes incompatible receiver time phase
5 site:arxiv.org phase covariant measurement orbit cyclic two group nonorthogonal discrimination triangle disk Fourier direct three outcomes phase estimation compatibility confidence
6 site:arxiv.org two projective measurements rank one joint measurability sharp commuting measurement theorem Heinosaari qutrit incompatibility robustness discrimination
7 site:arxiv.org postmeasurement information guessing observables trine Fourier basis mutually unbiased two qutrit Carmeli Heinosaari Toigo closed form nonuniform priors discrimination
8 site:arxiv.org three pure qubit states optimal measurement minimum trace dual geometrical method constraints unequal priori probabilities analytic 2026
~~~

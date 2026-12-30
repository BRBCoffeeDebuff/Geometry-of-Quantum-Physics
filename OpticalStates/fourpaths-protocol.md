# 52X · When does the surface cost choose the ordinary pair?

30 December 2026 UTC · [Source 85f5080](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/85f5080e29d73bf386425133d239513be7d36aad) · [Plan](../RESEARCH_PLAN.md)

## Frozen statement to test

Keep [52W](zerocost-proof.md), including signed generators, the covering group, and the sum of the $m$ absolute-order costs after a uniformly random passive orientation. The only input label is now $Q_1-Q_i=2$ for every $i>1$. No total charge, positivity, invariant extra paths, spectral cutoff or known blank is to be imposed. Compare all allowed representations and mixtures. Does increasing the number of interchangeable paths remove the wrong minimum? Classify $m=3$ separately, then prove or break a finite-path threshold for the ordinary pair. Test the claim under changes of the orientation law. Conditional minimization is not a physical mechanism for choosing a state.

Standard optics supplies $\mathrm{Sym}^2$ with $(2,0,\ldots,0)$, cost two and return amplitude $V_{11}^2$. A common phase scan detects a shifted total against bypass. A passive relative test alone cannot. A possible parallel classical control is a fundamental wave with phase response $V_{11}$, but its relative input order is one. Compare only matching input labels in the minimum.

## Prior mathematics

* [52W](zerocost-protocol.md) records the twisted surface formula. [52J](onearm-proof.md) identifies the passive orbit under a missing order and a stabilizer. Both hypotheses need attention when orders can be negative. [Molev, Thms. 2.1 and 2.3](https://arxiv.org/pdf/math/0211289#page=11) gives the branching and diagonal weight formulas used to check the three-path case. See also [weight diagrams §3.2](https://arxiv.org/pdf/1511.02015#page=16), [journal](https://doi.org/10.1016/j.aop.2016.03.014).
* [Sra, Theorem 2](https://arxiv.org/pdf/1502.04753#page=1), [published](https://doi.org/10.1016/j.ejc.2015.07.005), orders normalized Schur polynomials on positive variables. Ordering exponential moments does not by itself order absolute deviations. [Complex spherical harmonics](https://doi.org/10.1112/jlms/jdq067), [p. 2](https://arxiv.org/pdf/0811.3087#page=2), describe a class of orbits. Avoid limiting the argument to this class without justification.
* The searches did not exhaust representation theory. The target is an explicit minimizer under the input and cost above. No claim of priority.

## Independent checks

Compare exact interlacing weights with direct passive propagation in the ordinary sector and a signed counterexample. Hold out $m=7,11$, a nonintegral shift, a biased law and settings with no mixing. Use seed 5224. Check exact identities to $10^{-9}$, report randomized errors separately. A finite enumeration cannot prove a uniform minimum. For the pure alternatives use a calibrated common phase with opposite bright predictions, 20 launches and .01 bias as in 52W. If a change of array would imply incompatible preparations, make that a failure of the unsupplemented principle.

## Queries

~~~text
1 unitary group normalized weight distribution convex dominance majorization convex order characters Schur polynomials highest weights inequality convex function min
2 site:arxiv.org Schur character majorization increasing convex order weights normalized Schur polynomials Cuttler Greaves Sra inequalities exponential
3 site:arxiv.org SU(n) convex order random weight representation convex hull highest weight majorization Schur normalized monomial
4 site:arxiv.org complex sphere spherical harmonics bidegree restriction U(n-1) disk polynomials character dimension monomials generating function bihomogeneous representation
5 site:arxiv.org bidegree harmonic polynomials complex unit sphere spin p q zonal functions U(n) spherical representations Fourier harmonic weight U(1) restriction complex spherical harmonics 2026
6 site:arxiv.org Schur representation occupation distribution symmetric modes uniform compositions bosons marginal probability median energy angular momentum absolute
7 site:arxiv.org U(n) compact Lie group weight lattices convex function minimize sum of absolute weight energy highest weight symmetric tensor representation equality total spin orbit generator
8 site:arxiv.org unitaries U(n) representations harmonic extension energy boundary minimum time circle phase order shift bosonic states Haar
9 site:arxiv.org minimal absolute value energy fixed conserved charges quantum spin compact U(n) shifted weights occupation number photon phase optical passive group representation
10 site:arxiv.org convex order weights highest weight Lie algebra characters Schur inequality majorization partition normalized Schur function dominance 2026
11 site:arxiv.org branching Gelfand Tsetlin pattern weight multiplicities gl(n) unitary representation U(n-1) inequalities distribution
12 site:arxiv.org sum absolute deviations integer vector fixed sum median minimizing shifted lattice A_n convex majorization
13 site:arxiv.org SU(3) weight multiplicity min(p,q)+1 Gelfand Tsetlin patterns dimension irreducible representation branching SU3 quantum numbers
14 site:arxiv.org SU(3) weight diagram multiplicities dimension formula p q central highest weights min weight multiplicity semistandard SU3 Gelfand Tsetlin
15 site:arxiv.org Gelfand Tsetlin basis gln interlacing weight formula diagonal generators Theorem Molev branching weight dimension U(n)
~~~

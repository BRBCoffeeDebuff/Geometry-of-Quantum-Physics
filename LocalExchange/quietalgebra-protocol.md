# 71C · Can a local apparatus respond to excitations at unchanged scale?

31 December 2026 UTC · [Source c98a8c38](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c98a8c388689a4c2c6d8f2a46459f2c5690fb6eb) · [Plan](../RESEARCH_PLAN.md)

## Proposed boundary

Keep [70W](onecenter.md). Test the consequences of a failed weighted criterion in [70Z](sharpcriterion.md) for bounded effects on ordinary field excitations. Isolate a **stronger domain premise** if necessary. Specifically ask that B and its adjoint commute with the closure S of the central polynomial V on its domain. Also keep weak form locality with remote linear fields. Can B then do anything other than distinguish a zero field from its complement? Do not infer domain preservation from weak commutation.

## Literature

[Transitivity of Locality and Duality in Quantum Field Theory, Rev. Math. Phys. (1994)](https://doi.org/10.1142/S0129055X94000201), abstract and modular duality discussion, concerns relative locality under additional duality conditions. [Martin, Complex Anal. Oper. Theory 5 (2011), pp. 545–577](https://doi.org/10.1007/s11785-009-0039-8), abstract and introduction, treats simple regular symmetric operators and reproducing kernels. [Berg and Szwarc, Definition 1.1 and (28)](https://arxiv.org/pdf/2301.00586), [published](https://doi.org/10.7900/jot.2023ian02.2404), give the Jacobi deficiency dichotomy and entire function spaces. The [weighted ideal results](sharpcriterion-protocol.md) and [projection test](onebit.md) supply context. Looked at interacting local nets, weak commutants, extensions preserving symmetries and weighted Jacobi equivalence. Several sources were abstract only. No priority claim. The specific proposed step is to exclude bounded maps between different weighted polynomial spaces intertwining the **minimal closed** multiplication operators in both directions.

## Tests fixed before calculation

Try the entire-function bounds on each shifted moment space, then test whether remote creation and annihilation operations force the remaining constant operators to be scalar on symmetric tensors. Check two and three ordinary oscillator modes by the rank of the commutant of number-preserving bilinears up to three particles (held out). Compare a missing mode. Expect nullity one with all modes and larger with a missing mode, SVD tolerance $10^{-9}$, test stability. Simulate the neighboring lognormal norms using moment Gram matrices at two cutoffs and check a nonconstant polynomial multiplier.

Physical comparator for **fixed scale** ordinary oscillators. One real unit vacuum quadrature vs the same quadrature in a one-particle state, threshold $|x|<1$. Evaluate exact and quadrature probabilities and independent simulated frequencies at two sizes, seed 71003. Compare with a meter giving equal rates. Reject equality when the vacuum minus excited rate exceeds .24 at 1,000 independent launches per arm with absolute bias .02 per arm including misses, require both Hoeffding risks below .001 and samples within five standard errors. Calibrate source purity, phase reference, gain, background and loss independently. A fixed-scale successful detector supplies an allowed case. It cannot by itself verify a domain property of any unbounded operator.

## Search log

~~~text
"weak commutant" "weakly local" field algebra commuting bounded local operators Wightman polynomial domain unbounded field projection local cyclicity
"weak commutant" "irreducibility" algebraic quantum field theory extremal field Borchers canonical commutation relations bounded weak commutant polynomial
"weak commutant" "field" affiliation Wightman field algebras pathologies no bounded local observables self adjoint generalized Borchers Summers
"local algebras" "weak commutant" field algebra decomposition Wightman generated von Neumann algebras strong locality self-adjointness affiliation
site:arxiv.org "weak commutant" locality "Wightman fields" strong locality net nontrivial weakly local fields affiliated extension selfadjointness
site:arxiv.org "weak commutant" projection weak versus strong commutant unbounded symmetric representation dense polynomials field algebra
site:arxiv.org "local algebras" "trivial" fields local nets no localized observables triviality temperate polarization free generators
site:arxiv.org "weak commutation" "strong commutation" local quantum field theories observable algebra weakly local fields energy bounds weak commutant operator algebra extension
"weak commutant" "Borchers" algebra locality Wightman unbounded effects "strong commutant" algebraic quantum field theory effect
site:arxiv.org "Wightman fields" "strong commutativity" nontrivial algebra extension self-adjoint fields local nets 2026
"Transitivity of Locality and Duality" modular aspects DOI theorem locality operators field Wightman
"weak commutant" "Friedrichs extension" O* algebra symmetric operator weakly commuting projections extensions reduction domain general representation Schmüdgen
"indeterminate" "Krein extension" Jacobi N extremal support interlacing Christoffel transform kernel at zero multiplying measure by x Berg Szwarc
"weak commutant" "symmetric operators" projection extension domain affiliation induced reduction proof unbounded representations extension algebras
"von Neumann" "weak commutation" "Friedrichs extension" unbounded multiplication commutant oper algebra extension bounded localization field
"simple symmetric operator" deficiency indices (1,1) irreducible unitary equivalence reproducing kernel model multiplication Martin Garcia Ross theorem
site:arxiv.org "simple symmetric operators" "unitary equivalence" reproducing kernel deficiency indices (1,1) multiplication Livsic
"simple symmetric" "reducing subspaces" deficiency (1,1) bounded commutant unbounded operators Stone kernel
"unitary equivalence" "indeterminate" Jacobi operators orthogonal polynomials Berg Szwarc weights equivalent index determinacy de Branges
"weak commutant" "strong commutant" closed unbounded *-algebras field local observables domain invariant bounded graph commutation
site:arxiv.org "Wightman" weak commutation local operators "strong commutation" Lorentz invariance selfadjoint affiliation "domain" 2026
~~~

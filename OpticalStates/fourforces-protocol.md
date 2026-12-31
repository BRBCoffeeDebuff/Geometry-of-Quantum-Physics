# 57M · What would an extremal four-point obstruction have to look like?

31 December 2026 UTC · [Source 0ac869e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ac869e8c62b91e792b3a042f636148da27efaf1) · [Plan](../RESEARCH_PLAN.md)

## Prior checks

Continue the precise [57L inequality](shadowmedian-proof.md), at most four weighted locations for the ratio of the mean projected median to the geometric median cost. Seek analytic restrictions on any counterexample in genuine dimension three.

* Weighted geometric median force balance is standard. [Zachos, arXiv:2005.02222, Theorem 1](https://arxiv.org/pdf/2005.02222) quotes the interior and absorbed cases. The [classical Schläfli differential formula](https://mathworld.wolfram.com/SchlaefliDifferentialFormula.html) is relevant because angular weights multiply tetrahedron edge lengths. Prefer direct differentiation of the projected optimum at fixed weights, which also handles weight ties.
* [57L protocol](shadowmedian-protocol.md) screened projection, qubit and facility-location formulations. Here searched for tetrahedral extremizers, mean widths, force balance and dihedral-edge calculus. Several results unrelated or unavailable in full. No literature claim beyond the consulted sources. No priority inference.

## Decision and checks before calculating

Try force balance at a noncoplanar minimum. Require proof for endpoints before claiming a global inequality, including vanishing weights, affinely dependent sites, a minimizer at a site, and the possibility that sites recede at fixed weighted cost. Compare a fixed-weight variation against independent finite differences and a truly nonsymmetric tetrahedron. Look for stronger universal bounds even if equality with the trine remains open. Reject a sufficient condition as a complete solution if it fails already inside the allowed geometric domain.

If using numerical exploration, take seed 55713. Check resolved gradients to $10^{-6}$ absolute and compare values on symmetric families with [57L](shadowmedian-data.csv). Use analytical reductions for any universal conclusions. No raw statistical inference rests on these diagnostic calculations.

## Subsequent checks

Queries 12–15 followed the reduction to a projected triangle at the pole, after the force calculations suggested a different route. They gave no reliable match for the full comparison. The proof uses a weight perturbation at fixed locations. The earlier experiment with location gradients is retained as a check of the formulas, with no dependence on it in the conclusion. Check strict angular hypotheses and the transition to coinciding directions separately.

## Queries

~~~text
1 theorem lower bound average one dimensional projections median length weighted star geometric median Euclidean tetrahedron projection constants four sites tight trine
2 site:arxiv.org four points average weighted median geometric median projection inequality tetrahedron Steiner point four Fermat points 1-median
3 site:arxiv.org tetrahedron geometric median minimal weighted distance force equilibrium gradient four points Fermat problem derivation angles tetrahedron volume Schläfli
4 site:arxiv.org projection cost lower bound one dimensional average median facility location sum star distance 4 points qubit dimension projection Euclidean absolute sum distance
5 site:arxiv.org mean width octahedron sphere Neumann projection tetrahedron mean width comparison medial tetrahedron parallelogram edges Fermat median
6 site:arxiv.org 'geometric median' hessian eigenvalue gradients uniqueness total distances planar tetrahedron gradient force method tetrahedral angles sum pairwise
7 site:arxiv.org zonoid projection constant l1 hyperplane lambda 2-summing Euclidean mean width sphere projection rank 3 weighted geometric median 2026
8 tetrahedron Schläfli formula Hessian dihedral angle matrix signature Euclidean 3 simplex discrete conformal edge variation vertices solid angles Bobenko Izmestiev rigidity curvature
9 site:arxiv.org conformal variation Euclidean tetrahedron Neumann Schlaefli angle derivative matrix dual volumes signature edge length formula
10 site:arxiv.org weighted Euclidean Fermat torricelli points tetrahedra gradient vertices vector equilibrium weights Zachos
11 site:arxiv.org qubit Werner spherical average 'median' weighted simulation geometry convex inequalities convex partition optimization response 2025 2026
12 site:arxiv.org stereographic projection weighted median points circle triangle touches disk half sine inequality median of three projections angular force qubit hidden variables
13 site:arxiv.org projected median tetrahedron sphere angular median sign second maximum projection mean width Kochen Specker qubit simulation noisy measurements trine sqrt3/2
14 site:arxiv.org simulation qubit Werner proof threshold geometric lemma hemisphere triangle projections disk median sign dual average projection absolute 2026
15 site:arxiv.org  qubit POVM 'Kochen-Specker model' all qubit measurement 'visibility' simulation uniform 0.866 universal cosine model receiver spherical 2026
~~~

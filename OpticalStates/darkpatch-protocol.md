# 49L · Can one countable law reproduce the whole neighborhood?

30 December 2026 UTC · [Source 16f21ee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/16f21ee2480e85fbc42a6416996d1c22852d0b64) · [Plan](../RESEARCH_PLAN.md)

## Problem and controls

Keep the third dial fixed at zero. At the other two dials use $u=\pi/3+a,\ v=-\pi/3+b$ with independent offsets from a nonempty interval about zero. Extend [49K](manyturns-proof.md) to **all eight signs on an open set**, with one common distribution chosen before the settings. Try to achieve countable support, finite expected information and a common modulus of continuity near the limit forced by the dark event. A positive factorization for the single triple is only the first step. Normalization and the remaining marginals must be proved.

## Overlap

[Li and El Gamal, Theorem 1 and dyadic construction](https://arxiv.org/pdf/1601.05875#page=6), [publication record](https://www.itsoc.org/honors/wolf-award/distributed-simulation-of-continuous-random-variables), already give countable decompositions and entropy bounds for shared samples of continuous variables. [Yu and Tan, discussion of dyadic residuals](https://arxiv.org/pdf/1810.00295#page=33), develop exact common information. Our independent dial choices are external inputs. The weights cannot depend on them. Conditional local responses must be probabilities for every setting. [Possibilistic locality](https://doi.org/10.1007/s10701-012-9640-1) addresses forbidden events, which omit quantitative curvature.

[Hamadneh et al., p. 6461, Tensorial certificates of positivity](https://vbn.aau.dk/ws/portalfiles/portal/428422885/Control_design_and_Lyapunov_Functions_via_Bernstein_Approximations.pdf#page=4), IFAC PapersOnLine 53 (2020), explain positive polynomial coefficients by elevation or subdivision. Use ordinary Bernstein coefficients for the quadratic in one half-angle tangent on each of a sequence of annuli. The classical identity and partition methods are prior work. The unresolved step here is a bounded local simulation of the specific zero and all its companion probabilities. Searched cited predecessors and later simulation work. The Leroy slide file did not open directly. No exhaustive search or priority claim.

## Before implementation

Prove a conservative explicit interval, keep the third setting fixed and include both signs of the other offsets. Test the exact dark point, boundaries, unequal offsets, equal magnitudes, very small steps, arc transitions, random interior settings and independent local erasure. Compare with complex channel propagation to absolute $10^{-10}$, plus direct cancellation-safe relative checks on small nonzero triples. Vary the number of scales retained and include a broken finite truncation. Separate finite support, expected entropy and pointwise regularity from uniform sensitivity. Identical records give no laboratory discrimination on that interval. If successful test the dependence on the fixed third setting next.

## Queries

~~~text
1 exact countable shared randomness nonnegative factorization smooth probability kernel continuous settings Bell simulation local neighborhoods all probabilities positive mixture rectangles dyadic
2 site:arxiv.org exact simulation correlations common randomness continuous settings countably infinite entropy positive product mixtures Wyner distributed simulation dyadic decomposition bounded variation Li El Gamal
3 site:arxiv.org exact common information continuous probability density channel conditional independence dyadic decomposition shared randomness exact simulation countable support joint distributions
4 site:arxiv.org Bell correlations smooth probability local behavior near single measurement local hidden variable nonnegative decomposition Hardy Zeno continuous set locality neighborhoods shared randomness
5 site:arxiv.org nonnegative kernels countable nonnegative rank dyadic partition subordination positive polynomial Bernstein coefficients Handelman positivity subdivision box multivariate polynomial intervals
6 site:arxiv.org positivity Bernstein coefficients polynomials positive subdivision polytopes positive boxes Handelman tensor basis interpolation smooth partitions unity dyadic cubes Whitney decomposition
7 site:arxiv.org exact common information continuous random variables log concave dyadic decomposition entropy Yu Tan followup simulation distributions 2025
8 site:arxiv.org local polytope fine locality correlations boundary probability zero local neighborhood product model continuous inputs local nonsignaling Bell locality finite shared randomness analytic variables
9 "Bernstein" positive coefficients subdivision positivity polynomial box tensor product Bernstein expansion positive multivariate polynomials subdivision theorem Handelman Leroy pdf
10 "dyadic decomposition" distributed simulation Li El Gamal exact common entropy countable see 2024 Yu density mixture products
11 site:arxiv.org multiparty exact classical shared information finite entropy continuous density mixture of product distributions Renyi Yu Tan dyadic scheme Countable exact common information
12 Whitney decomposition smooth partition of unity dyadic cubes theorem derivative estimates Euclidean space proof pdf
13 site:arxiv.org univariate quadratic Bernstein form polynomial blossoming coefficients control points Bezier interpolation theorem multiaffine blossom
14 site:arxiv.org local hidden variable distributions a neighborhood of rectangle all angles discrete dyadic smooth conditioning entropy common information Bell boxes 2026
~~~

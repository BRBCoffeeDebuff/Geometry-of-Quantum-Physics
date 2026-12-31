# 44M · Is every minimizing record a cosine hemisphere?

30 December 2026 UTC · [Source 293d9a6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/293d9a6e93e3eacbdebe46bcdd95c84b58fb85fa) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Assume the table and record model of [44L](bias-proof.md) on the circle or sphere. At fixed uniform input ask if **all** minimum-information mechanisms reduce to a hemisphere decision and a cosine conditional law after ignoring redundant labels. Demand a quantitative bound for nearly optimal mechanisms with the exact same data. Do not assume the response is sharp, the record is itself a direction, the encoder is symmetric, or the distributions are bounded.

## Prior work

* [32F](../Receivers/hemisphere-proof.md) derives uniqueness of the ensemble **given** a hemisphere decision in a different cost problem. It includes the odd sign transform inversion on the sphere. [Leifer, Example 4.6 and Appendix B](https://arxiv.org/pdf/1409.1570), [Quanta](https://doi.org/10.12743/quanta.v3i1.22), treats the qubit model. [Aaronson et al., introductory assumptions and symmetry discussion](https://arxiv.org/pdf/1303.2834), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.88.032111), concern other assumptions especially in dimension at least three. A two-level quantum system has a two-sphere of directions.
* The benchmark information values and simulation screen are in [44L](bias-protocol.md). Compare [Burchard and Hajaiej, Theorem 2](https://arxiv.org/pdf/math/0506336#page=4) for rearrangement. [O'Neill](https://arxiv.org/abs/1810.06813) treats quantitative rearrangement on the sphere, abstract consulted, full manuscript unavailable via the search tool. We seek an elementary estimate using only the linear harmonic, entropy and truncation. Treat Pinsker, the Hellinger affinity bound and maximizing a first moment by a cap as known.
* Searched simulation, symmetry, equality, moment methods and quantitative rearrangement. Some sources limited to abstracts or preprints. No priority claim. The specific target is an estimate for the unreplaced **original** randomized response and the posterior on the same axis.

## Frozen challenges

1. Attempt to deduce joint concentration from the two gaps in 44L. Check zeros of the comparison density, arbitrary refinements of a record and whether answer symmetrization hides a different minimizing rule. Seek the marginal law of any derived pole. Test a statement uniform over all records or all directions. Separate pointwise and integrated error.
2. Verify the underlying inequalities with independent discrete rearrangement and integration, increasing resolution and a deliberate decorrelation of response and preparation. Include a source-dependent extra flag and an independent redundant bit. Use multiple perturbation strengths and compare all probability averages before and after the flag. Aim at $10^{-8}$ on analytic low-order comparisons. These concern hypothetical classical simulators, with no new observed signal proposed.
3. Keep the optimality premise separate from the probability table. Do not turn a proof about an inaccessible record into a laboratory measurement.

## Queries

~~~text
1 site:arxiv.org classical simulation arbitrary dimension inner product sphere probability 1+x dot y spin factor GPT communication hyperbit entropy lower bound generalized bit
2 site:arxiv.org Montina classical simulation qubit asymptotic 1.28 projective distinct entropy minimization lower bound 2026 hidden variables geometry mutual information generalized probabilistic theories hypersphere
3 site:arxiv.org classical simulation hyperbit vector dot product communication correlated sampling higher dimensional sphere nonlinear classical cost 1.2786 qubit extremal
4 site:arxiv.org Kochen Specker model higher dimensions real ball Bloch vector dot product prepare measure simulation spherical caps probability cosine hemispheres higher dimensional vectors projection
5 site:arxiv.org hyperspherical bits ball state space classical communication hyperbits shared randomness simulate binary measurements uniform direction expected communication complexity
6 site:arxiv.org Kochen Specker hemisphere model uniqueness classical hidden variables qubit covariant maximal epistemic Kochen Specker projective measures measurement noncontextual
7 site:arxiv.org cosine transform sphere injectivity sign transform hemispherical transform uniqueness even odd measures spherical rearrangement equality Burchard
8 site:arxiv.org classical information cost of simulating projective measurements equatorial 1.2088 Montina capacity 'hidden' variable qubit lower bound entropic approximation 2026
9 site:arxiv.org stability spherical rearrangement inequalities sharpened convolution eigenvalue Baernstein Taylor near equality sphere caps O Neill hemisphere
10 site:arxiv.org Pinsker inequality stability relative entropy variation variational principle Gibbs constant two inequalities stability
11 site:arxiv.org uniqueness qubit hidden variable models uniqueness Kochen Specker maximally epistemic qubit hemisphere projective noncontextual preparation symmetric
12 site:arxiv.org uniqueness symmetric maximally nontrivial psi epistemic models qubit hemisphere Aaronson Bouland Chua Lowther
13 site:arxiv.org quantitative stability bathtub principle rearrangement increasing moments superlevel set extremal functions energy stability centroid
~~~

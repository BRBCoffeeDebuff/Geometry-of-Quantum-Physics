# 54B · Additional question after the sparse test

30 December 2026 UTC · At local commit 5c4ce97 with the main calculation already run. [Original design](tworeadings-protocol.md) · [Result](tworeadings-proof.md)

After the initial reconstruction, ask whether 582 fixed scalar settings are necessary to identify **all nearby tables**, under the same affine dimension bound. This is a secondary mathematical question. It does not change the prospective test.

[Savostyanov, Theorems 4–5](https://arxiv.org/pdf/1305.1818#page=12), [published](https://doi.org/10.1016/j.laa.2014.06.006), already counts the independent entries and interpolates at that count for unrestricted tensor trains with invertible nested reference blocks. An ordinary unconstrained rank-three train with ten axes of length twelve has $2(12)(3)+8(12)(9)-9(9)=855$ free parameters. Our normalized states and affine transformations restrict that class. [Near-minimal gate set tomography, introduction and design criteria](https://arxiv.org/pdf/2308.08781#page=1), [published](https://doi.org/10.1109/QCE57702.2023.00161), also counts sensitivity to independent gate parameters. [Recent identifiability study, p. 1](https://arxiv.org/pdf/2609.13584), manuscript, examines quantum models. No priority claim. The remaining point is to check whether the **physical inequalities** on convex state sets allow an open neighborhood in the proposed coordinates around this particular table.

Try strict inclusions of regular polygons to leave room for perturbations. Check the boundaries and count independent parameters after fixing the reference measurements. Test independent random perturbations of all 582 scalar means for valid reconstruction within $10^{-10}$ and strict feasibility by checking every vertex. A dimension count alone is insufficient. No conclusion about the number of settings needed merely to falsify one exact target.

## Search queries

~~~text
1 minimal sampling entries tensor train cross approximation number of degrees freedom exact interpolation minimal positions TT manifold dimension maximum rank fixed cores
2 site:arxiv.org tensor train interpolation minimal number of entries degrees of freedom nested cross interpolation Oseledets Savostyanov exact
3 site:arxiv.org minimal number fiducial gate circuits calibration gauge free parameters minimal gate set tomography local rank estimation circuit count
4 site:arxiv.org normalized affine stochastic weighted automata system identification gauge number minimal entries nonuniform quantum process reconstruction affine composition chain minimal dimension
5 site:arxiv.org quantum comb tensor network tomography informational completeness minimal number measurements independent parameters process tensor affine rank validation
~~~

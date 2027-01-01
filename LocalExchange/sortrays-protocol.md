# 77R · How many optical directions are enough if we compare sorted fractions directly?

1 January 2027 UTC · [Source 2dcd6947](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2dcd6947a231aed5f71d29015ca4d90cf6d1c810) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Replace the 131,072 combined settings in [77Q](finiteaxes.md) by between 256 and 2,048 approximately uniform axes. For each incident direction sort the combined fractions. Ask whether the range of each **rank** over the whole input sphere allows a fixed single splitter fraction to fit both outputs. Find necessary and sufficient conditions for pairing sorted fractions at a common transmission ratio. Respect the same errors, response class and per-gate design. Avoid assuming that a finite set of tested directions is exhaustive.

## Originality screen

* [Heitsch and Henrion, Theorem 1, p. 9](https://www.wias-berlin.de/people/henrion/spher-cap-disc-online.pdf#page=9), [J. Computational and Applied Mathematics 390, 2021](https://www.sciencedirect.com/science/article/pii/S0377042721000285), give exact enumeration of spherical cap discrepancy. The [authors' implementation page](https://www.wias-berlin.de/people/heitsch/capdiscrepancy/) links numerical studies. Here use a covering and rank intervals rather than computing the exact extremum of each cap.
* [Aistleitner et al., pp. 1–2 and §4](https://arxiv.org/pdf/1109.3265), [DCG](https://doi.org/10.1007/s00454-012-9451-3), consider Fibonacci lattices on the sphere. Use a related midpoint golden-angle spiral as a deterministic source of axes, no new discrepancy rate claimed. Compare [optimal polarization frames, abstract](https://arxiv.org/abs/1506.06625), [PRL](https://doi.org/10.1103/PhysRevLett.115.263901). Exactness on polynomials does not control the angular jumps here.
* The [77Q stochastic-order screen](finiteaxes-protocol.md) applies. Sorting to remove crossing matches is standard. The target is an auditable sufficient finite optical design with a bound for almost dark ports. Searched quantile, cubature, discrepancy and optical literature including recent numerical work. No priority claim.

## Fixed checks

Use the [77Q design](finiteaxes-protocol.md) with exactly the same efficiencies, bias and calibration limits. Choose the **first** passing size in 256, 512, 1024, 2048, requiring a maximum contribution to success bias from dark-port failures of .001, minimum separation .05 in Euclidean chord, and rigorously controlled ranks at $s/b,s/(2h)\le.982$. Keep the axis tolerance .0008 radians and single fraction tolerance .0001. Use a cube-face grid and integer arithmetic with an explicit direction error. Vary the net spacing separately from the number of analyzers. Distinguish a failed sufficient certificate from a proven failure. Keep all failed sizes. No settings derived from the launched wave.

Check extreme and random incident states by direct complex projection. Compare a brute-force matching on small inputs to the rank rule, and compare quantum probabilities to 77Q using the new angular moments. Keep the original 30,000 gates, one-sided sampling risk .001 and calibration risk .001. Seek .95 power. This replaces 77Q for a prospective run, with no second chance on the same data. Seed 77018.

## Search log

~~~text
sphere projection order statistics maximum kth projection all directions cap discrepancy certified covering finite point set bounds spherical Fibonacci low discrepancy 2025
spherical cap discrepancy numerical guarantee certified bounds finite directions eigenvectors directional discrepancy Lipschitz nets ranks Heitsch Henrion discrepancy rotations 2025
site:arxiv.org "spherical cap discrepancy" certified upper bounds algorithm non-asymptotic sphere Fibonacci lattice point set
site:arxiv.org order statistics Lipschitz max-min projection quantile directional Tukey depth regions sphere sorted projections coupling quantile stochastic order
sphere antipodal equal area best known small point set spherical cap discrepancy optimized 2026
site:arxiv.org finite spherical designs optics polarization tomography minimax analyser small number polarization axes uniform illumination
spherical cap discrepancy covering radius verified error calculation projection order statistics dyadic sphere cells deterministic upper bound in dimension 3 2026
~~~

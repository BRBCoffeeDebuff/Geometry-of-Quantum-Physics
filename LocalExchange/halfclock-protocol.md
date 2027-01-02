# 64U · How much can the time window hide if every phase is tested?

31 December 2026 UTC · [Source 4473f094](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4473f094870f4bd3cbf231b918dc1dfdbb683e6d) · [Plan](../RESEARCH_PLAN.md)

## Narrow target and closest prior results

Assume the same normalized reference clock up to translation on the beat circle, with neutral splitting and uniformly distributed pure colors. Require only the [64S](dimclock.md) partial inequality for every shift and every window at equal powers. At 1% symmetric label error, maximize one prescribed half-circle mass. Is the standard filter extremal? Aim for matching upper and lower bounds or a rigorous gap. Test irregular impostors against the *full* balance requirement separately.

* [Ahmad, Kim and McCann, pp. 15–16, cosine example](https://arxiv.org/pdf/1004.4147#page=15), published under [Optimal transportation, topology and uniqueness](https://doi.org/10.1007/s13373-011-0002-7), consider the very same circular cost $1-\cos(x-y)$ for prescribed marginals. Rotating the destination by half a turn interchanges minimization and maximization up to a constant. They study uniqueness and how the map can split. [Delon, Salomon and Sobolevski, Theorem 4.6](https://arxiv.org/pdf/0902.3527#page=8), [SIAM](https://doi.org/10.1137/090772708), characterize shifts in cumulative mass on the line for periodic Monge costs. The cosine does not have that curvature on the full circle. A candidate transport requires a global proof.
* [64T](oddclock-protocol.md) covers chained marginal bounds, [64S](dimclock-protocol.md) the joint measurement limit. The optimization here fixes the clock mass, varies the readout and uses only a lower bound on two partial rates. It does not assume positive quantum effects. Search included later work, multiple spellings and mathematical equivalents. Several searches had no indexed hits. This is a problem-specific application with no priority assertion.

## Compare before computing

Use $H=[-\pi/2,\pi/2)$ at source phase zero, no misses, separation one. At error .01 a quantum or classical joint filter gives .563343 in $H$, an independently drawn ideal time .818310. Compare a half-mass shift in cumulative coordinates with a global linear program on at least three successively finer phase grids. Target agreement within .001 at the finest resolution, and check a continuous example over all phase pairs analytically. Include perfect labels, a smaller error and larger confusion as controls. If a positive gap remains, design a fixed test separating the extremal rule from the sinusoidal filter, with 100,000 independent launches, seed 64021, rejection at .576 for the filter and total adverse calibration budget .003. This tests specified responses only.

## Search log

~~~text
site:arxiv.org optimal transport circle optimal coupling cosine cost two marginals semicircle uniform bounds trigonometric moment phase shift
site:arxiv.org uncertainty principle time measurement complementarity phase angular smearing joint measurement probability interval covariant phase contrast inequality
site:arxiv.org quantum chained inequality geodesic probability arbitrary phases optimal chained bounds finite cycle randomness chained correlations parity
site:arxiv.org optimal coupling "chained inequalities" phase operational bias no signalling approximate continuity visibility
site:arxiv.org Lipschitz function extrema half circle average symmetric periodic function sharp integral bound translations total variation sine metric modulus of continuity
site:arxiv.org "Kantorovich" sharp modulus continuity optimal recovery quadrature sharp inequality integral function modulus continuity Lipschitz classes
site:arxiv.org "circle" repulsive costs optimal transport opposite shift half measure maximizing distance two marginals squared distance cosine
site:arxiv.org repulsive transport circle countermonotone maximizing average Euclidean distance circle antipodal probability optimal sphere
site:arxiv.org "optimal transport" "circle" repulsive two marginals "half" antipodal map chord length cost shift optimal matching
site:arxiv.org "arcs" "circle" optimal transport nonconvex costs cosine minimizing repulsive cost cyclic monotone maps distance probability 2026
site:arxiv.org "Kantorovich" optimal transport duality quantum uncertainty measures joint uncertainty relations complementarity POVM lower bounds phase
site:arxiv.org "repulsive" "circle" optimal transport "Di Marino" Coulomb push forward cyclic map circle decreasing
site:arxiv.org optimal transport maximization distance "circle" Coulomb cost optimal map repulsive antipodal cyclic shift marginal half mass quantile
site:arxiv.org "repulsive costs" "unit circle" rotation "transport" multimarginal transport two particles
site:arxiv.org "repulsive cost" "circle" mass "Colombo" transport cyclic maps
site:arxiv.org optimal couplings circle energy maximizing distance functions unit circle squared chord quantile maximal matching 2026
site:arxiv.org "optimal transportation" "subtwist" sphere two graphs uniqueness transport cosine circle Gangbo McCann
site:arxiv.org optimal transportation cosine on the circle example two graphs subtwist extremal doubly stochastic circle example densities
"Extremal doubly stochastic measures and optimal transportation" journal doi Ahmad original publication
site:arxiv.org "Optimal transportation, topology" subtwist cost examples circle transport cosine gangbo McCann two graphs theorem sphere
site:arxiv.org "subtwist" "circle" optimal transport cos cost 2025 2026
~~~

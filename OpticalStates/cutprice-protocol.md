# 49S · Can a pair of random cuts cover the dark regions?

30 December 2026 UTC · [Source c3e2a3c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c3e2a3c0fc1988b6e42aa4898ed0700b01eb1aa6) · [Plan](../RESEARCH_PLAN.md)

## Target

Supply [49R](realends-proof.md) with a setting-independent countable positive decomposition of the physical three-minus probability on a full six-degree box. Minimize a sufficient **total weight** with every local factor in $[0,1]$. Use squared differences of two local coordinates, dyadic rectangles off a diagonal and nonnegative factorizations of the remaining polynomial. Check a reserve with fixed outside signs, varying them if necessary while preserving the observed table. A conditional construction is enough here. Test compatibility separately.

## Literature checkpoint

* [Li and El Gamal, Definition 1 and the three steps following it](https://arxiv.org/pdf/1601.05875#page=3), [IEEE Transactions on Information Theory, 2017](https://ieeexplore.ieee.org/document/8000644/), partition a set into dyadic cubes. Conditional independence inside each cube is the key known idea. Their input is a prescribed joint distribution. Here continuous private **settings** must all work with one choice of cube distribution. The quantity to bound is a sum of coefficients of products of bounded probabilities.
* [Kumar, Li and El Gamal, Eq. 1](https://arxiv.org/pdf/1402.0062#page=1), preprint consulted, minimize common entropy for a given pair of sources. Finite entropy and finite alphabet are distinct requirements. No minimum-entropy claim here.
* [Shitov, Theorem 1](https://arxiv.org/pdf/1607.08097#page=2), preprint consulted, gives a nonnegative rank lower bound for finite Euclidean distance matrices with algebraically independent coordinates. The cited Hrubeš problem concerns rank. We allow countably many factors and need an upper bound on mass. [49F](localdial-zero.md) and [49L](darkpatch-protocol.md) cover related kernel and local factorization work.

Searched by exact model, rank, norm, communication and distributed simulation including subsequent indexed results. Full citation coverage and priority are unverified.

## Frozen checks

Use the [49M polynomial](darkcube-proof.md) for a coefficient comparison and independent complex projections for all eight signs. Include zero, faces and sign reversals. Compare a dyadic product sum with a direct square and check separately the residual at finite depth. Require every weight nonnegative and local factors bounded, with $10^{-10}$ numerical tolerance. Keep the reserve .0016 as a first test. If it fails, report the gap and test a larger reserve with different outside answers within the [49R search range](realends-protocol.md). The equivalent quantum and classical predictions are evaluated at identical settings. Reject any factorization that fails a coefficient or positivity check, even if the sampled errors are small.

## Queries

~~~text
1 continuous nonnegative factorization squared Euclidean distance kernels (x-y)^2 uniform exact product decomposition dyadic rectangles nonnegative rank Shitov Hrubes
2 site:arxiv.org Euclidean distance matrices nonnegative rank Hrubes Shitov extension complexity squared distance product 2025
3 site:arxiv.org common entropy distributed simulation Li El Gamal exact dyadic decomposition finite Shannon entropy continuous joint densities probability
4 site:arxiv.org Bell local models continuous measurements countable shared randomness exact finite communication common entropy simulation equatorial qubits local hidden variable 2026
5 nonnegative projective tensor norm positive rank-one decomposition rectangular covering bound fractional biclique partition nonnegative matrices bounded l infinity factorization
6 site:arxiv.org Bell violation local correlations tensor norm positive rectangle partition bound classical simulation measurements local hidden variables sharp decomposition
7 "Distributed Simulation of Continuous Random Variables" Li El Gamal DOI dyadic 2017 extensions exact synthesis kernel
8 "Euclidean distance matrices and separations" nonnegative rank theorem Shitov counterexample positive decomposition 2026
9 site:arxiv.org nonnegative rank of Euclidean distance matrix squared difference Hrubes rank one summands 2025 extensions distance matrices Hrubes decomposition simplices upper bounds
10 site:arxiv.org dyadic rectangles distributed simulation exact common information recent entropy sampling continuous variable Yu Tan 2024 2026
~~~

# 46O · Can better delays keep a misplaced deposit visible?

30 December 2026 UTC · [Source a1fc5e9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a1fc5e9aaa2f4db66c349e6aaccd173fc0e92f14) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Keep the [46N](arcaddress-proof.md) receiver, including the reference, untrusted common retrieval, spill and bounded phase arrays with named endpoints. Target the largest **mean wrong fraction over path inputs**. Can the best design with two patterns avoid nearly invisible whole-path failures? Does adding a logarithmic number of settings pay for itself at a fixed total launch count?

* The distance of a vertex to the convex hull of the other vertices is an established robustness parameter. See [Awasthi et al., abstract and §3](https://arxiv.org/pdf/1802.01515#page=1), [AISTATS](https://proceedings.mlr.press/v84/awasthi18a.html). The [polygon approximation theorem, Thm 3 and Lemma 11](https://arxiv.org/pdf/cs/0702090#page=10) ([Discrete Comput. Geom.](https://doi.org/10.1007/s00454-007-9039-5)) gives a sharp perimeter-dependent Hausdorff bound by deleting vertices. The spill vertex here is protected. One may apply the theorem to the named convex polygon alone. Do not claim novelty of the inverse-square rate.
* [Optimal Area-Sensitive Bounds, §1 and Thm 1](https://arxiv.org/pdf/2306.15648#page=2) ([Discrete Comput. Geom.](https://doi.org/10.1007/s00454-025-00815-5)) traces the fixed-dimensional approximation exponents to Dudley and Bronshteyn–Ivanov. [Jiang and Vardy, Eq. (1)](https://arxiv.org/pdf/math/0404325#page=1) ([IEEE TIT](https://doi.org/10.1109/TIT.2004.831751)) review the Gilbert bound. Constant relative distance codes of logarithmic length are prior work. We must also keep both endpoint phases in each row.
* [Gate verification, §I A](https://arxiv.org/pdf/1911.06855#page=2) ([Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.2.023306)), [Wallman, Thm 1, Eq. (5)](https://arxiv.org/pdf/1511.00727#page=3) and [2026 preprint on worst coherent gate error, Thm 1](https://arxiv.org/pdf/2603.07495#page=5) treat externally observed operations and dimension costs. Their metrics do not directly bound where energy sat inside an arbitrary storage device. Some searches reached abstracts only. No priority claim. Test the complete conversion of internal mean errors to randomized optical failures and its converse.

## Frozen comparisons

* Launch the same reference and optical input as in 46N. Independently choose baseline with probability half, otherwise a uniform row. Failures pooled over all settings are the single readout. Bound the minimum possible failure probability for any device with a specified wrong fraction on some path. Seek matching devices using physical fractions and a coherent tag. Compare at fixed pattern count, then at logarithmic count. Count launches and calibrations separately. The result need not cover coherent superpositions with small individual path errors.
* Compare circles, a fixed three-coordinate design, plain binary labels and redundant binary patterns with both endpoints. Check sizes 4, 8, 16, 32 and held-out 5, 17, 64. For the worst vertex compute closest mixtures and check by a supporting plane or independent bound. Test the optical failure by complex propagation and an analytic formula to absolute $10^{-9}$. Allow $10^{-6}$ in convex optimization certificates and label larger residuals. Include duplicated labels, hidden spill and mixtures. Do not estimate a worst case by finite random samples alone.
* At 17 paths, compare the largest basis error of at least one half with ideal behavior for the redundant design. Include calibration bias .0002 and .000001 as separate precision scenarios. Require directional errors at most .01 in each feasible scenario. Report overlap of conservative bounds when there is no decision. Give an adversarial two-pattern example under the same budget. No experiment or claim of fundamental deviation.

## Queries

~~~text
1 convex polygon removal vertex minimum distance convex hull rest perimeter approximation n^-2 Hausdorff largest error vertex deletion
2 site:arxiv.org polygon distance vertex convex hull remaining vertices Hausdorff distance optimal convex curve approximation polygon worst case epsilon kernel
3 site:arxiv.org robust convex hull vertex simplicial constants maximum bounded diameter large number vertices distance O(n^-2) minimax planar points
4 site:arxiv.org maximal polynomial vertex distance approximation by smaller convex polygon order sharp perimeter Hausdorff distance Dudley Bronshtein Ivanov
5 site:arxiv.org hyperspectral unmixing robust simplicial constants vertices conditioning vertex distance convex hull detectability
6 site:arxiv.org codewords minimum relative distance logarithmic number of tests random binary separating systems group signatures noise error correcting pooling
7 site:arxiv.org gate verification optimal Choi infidelity single faulty basis state dimension average worst error coherent phase flips
8 site:arxiv.org simultaneous phase patterns energy shift worst probability address multipath optical system unknown recovery multiple phase masks entangled projection hidden observables error correcting codes
9 site:arxiv.org quantum gates process verification random unitary probes partially unknown measurement quantum property testing dimension sensitivity worst case infidelity phase oracle
10 site:arxiv.org polygon vertex heights distance straight line smallest altitude vertex theorem Dowker approximating polygons convex approximation n-1 vertices 2026
11 "Aperture-Angle and Hausdorff-Approximation" DOI later convex polygon approximation Ahn Gudmundsson
12 "Robust Vertex Enumeration for Convex Hulls" DOI Kalantari
13 site:arxiv.org approximate polytope vertices epsilon approximating convex body inner approximation O Dudley Bronshtein uniform optimal size arbitrary dimension
14 site:arxiv.org approximation convex body Hausdorff distance inscribed polytope vertices epsilon greedy Jones approximation optimal 2026
15 site:arxiv.org Gilbert Varshamov binary random linear codes relative minimum distance entropy high probability theorem union bound
16 site:arxiv.org quantum gate verification unknown conjugation or isometry optimal sample complexity Choi fidelity average case least worst 2026
17 site:arxiv.org error correcting output codes length logarithmic class labels robust Hamming multiclass classification 2025
18 site:arxiv.org simplex condition number NMF dependence dimension Gibbs maximum minimal distance vertices convex hull polytope d points robustness
19 site:arxiv.org convex position set large minimal vertex height vertex peeling epsilon convex independent epsilon kernel n-to-the-two Hausdorff
20 site:arxiv.org quantum coherent phase verification testing unknown gate worst case error Choi fidelity entanglement infidelity certification 2026 follow up Zhu Zhang
21 "Bounding experimental quantum error rates" Wallman average infidelity theorem 1 DOI
22 site:arxiv.org quantum gate verification sample optimality Zhu Zhang 2026 worst-case errors entanglement infidelity fidelity 2603.07495
~~~

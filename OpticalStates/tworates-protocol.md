# 41Z · Which pairs can verify a pure wave against any mixture?

29 December 2026 UTC · [Source 12c826f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/12c826f42c00be2950d46683a40017d434ce59fa) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Take the one-channel positive-frequency model, fixed common time, known equal input trace, two positive decays and arbitrary open pitch intervals. Compare one pure wave against **every** density matrix. [41Y](rankrow-proof.md) proves sufficiency at ratio two and gives a counterexample at four. The question here is whether any other ratio can work for every pure source.

* [Mallat and Waldspurger, Theorem 2.1](https://arxiv.org/pdf/1404.1183#page=7) settles scalar against scalar for any two distinct heights. [Arithmetic progressions and holomorphic phase retrieval, §3 and Theorem 3.1](https://arxiv.org/pdf/2308.05722#page=10) gives related uniqueness methods using zero distributions. Matching the norm of a vector-valued transform with a scalar on both lines is different.
* The [strict completeness criterion after Definition 2](https://arxiv.org/pdf/1605.02109#page=3) and [41Y](rankrow-protocol.md) motivate a Hermitian difference with exactly one negative eigenvalue. [Bounding the rank of Hermitian forms, Theorem 1.2](https://arxiv.org/pdf/1110.4082#page=2) and [Hermitian rank in ideal powers, §3](https://arxiv.org/pdf/2503.05976#page=7) concern other restrictions and factorizations. The trace condition here is an integral over a physical frequency interval. It need not follow from a formal Hermitian polynomial identity.
* Searched analytic retrieval, two-scale wavelets, strict rank-one completeness, Hermitian polynomial signatures and rational maps to spheres. Followed the analytic wavelet and inertia arguments to adjacent work using public versions and search excerpts. No priority conclusion. No physical mechanism for quantization follows from purity certification.

## Fixed comparison

1. Scale the lower decay to one and let $c$ be the higher. Try polynomial multipliers of the two-row null kernel with zero trace and inertia $(3,1)$. Test $1<c<2$ separately from $c>2$, including the limit of equality. Keep both the successful and unsuccessful families. Test an independently scaled frequency axis. Explicitly assess what happens when the ratio is only known to finite precision.
2. Use a Legendre factor of degree four centered at frequency 2 in a band of half-width $.1\sqrt{\min(1,|c-2|)}$ with a separate nonzero width at $c=2$. Sample ratios 1.1, 1.5, 1.9, 1.99, 2, 2.01, 2.1, 3, 4 and 8. Compute inertia by exact elimination and by spectral discretization. Check the two scans from explicit pure and mixed modes by independent quadrature and retain loss of numerical rank near two. Rank tolerance $10^{-10}$ relative to the largest magnitude, scan mismatch $10^{-8}$ absolute. Inspect width and pitch refinement separately. Check the identity at a third rate. Retain parity and support failures.
3. Primary comparison $c=1.5$ using its successful candidate if one exists. Compare an ideal projection onto the pure input against the other mixture with additive probability bias .01 and one-sided bound .01. Calibration of both decays must be independent of the unknown pulse. Synthetic sampling seed 4134. No other confirmatory variant. Compare maximum error over the ideal storage scans to the total variation of direct spectral readout.

## Queries

~~~text
1 pure state ambiguity mixed competitor magnitude data two parallel lines analytic Cauchy Hardy vector norm ratio two phase retrieval uniqueness
2 Cauchy transform Hardy vector-valued equality squared norms two lines pure mixed analytic reproducing kernel negative square rank one Schur class
3 quantum pure state informational completeness versus mixed state strict completeness measurements rank one measurements finite quadratures lines analytic wavelets
4 two wavelet scales ratio two Cauchy wavelets phase retrieval mixed states rank one strictly complete recovery analytic filters optics
5 Hermitian polynomials difference of squares rank signature mapping two parallel lines unit sphere meromorphic maps indefinite kernel holomorphic norm equality
6 sum of squared moduli lines into sphere proper holomorphic maps two parallel lines inner vector-valued rational functions positivity Hermitian forms D'Angelo signature
7 harmonic function bounded phase retrieval intensity comparison analytic density operators orthogonal mixed states two parallel lines ratio 2 restricted energy Cauchy transform
8 Cauchy transform normalized one-particle density mixed pure negative squares low rank Hermitian kernel two horizontal lines scalar vector ratio half planes
~~~

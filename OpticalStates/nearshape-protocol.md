# 41L · Does a small preparation error force a nearby traveling pulse?

29 December 2026 UTC · [Source 9fdcd82](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9fdcd8226b182dd1f92f42352e8927876d0850dd) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Use the exact global one-wave target and arbitrary number-preserving free preparation of [41K](whichwave-proof.md). Define the error in preparing the target and the error of its best single-stream template **both** by one minus squared overlap. Test whether the latter is at most three times the former near certainty, uniformly in the number of streams, allowing any time and width. A bound on a conditional in-band score is a separate question.

* [Kulikov, Theorem 3.1, Eq. (3.1)](https://arxiv.org/pdf/2203.12349#page=6) bounds the hyperbolic area above a level of the squared Hardy evaluation. This implies the coarse fourth-moment estimate of [41C §3](almost-proof.md). [Gómez, Kalaj, Melentijević and Ramos, Theorem 1.4](https://arxiv.org/pdf/2411.16010#page=5) consider concentration on a region of prescribed area.
* The closest result on the analytic side is [Melentijević, Theorem 5, preprint](https://arxiv.org/pdf/2508.01939#page=4), a deficit proportional to $1-T$ for the Hardy functional of a normalized analytic function with maximum normalized evaluation $T$. Its square-function instance gives linear stability for the fourth moment with a function-dependent constant. Compare the [Hardy endpoint discussion and Theorem 3.9 in the later Bergman-ball work](https://arxiv.org/pdf/2603.22524#page=2). We need an explicit coefficient transferred to the **two-particle kernel** and the best traveling-wave fidelity. No credit is claimed for the fact of analytic stability.
* [Knirsch, Petz and Plonka, Theorems 3.1 and 3.4](https://arxiv.org/pdf/2004.11099#page=7) optimize rank-one Hankel approximation in finite matrices. A finite section can lose a moving pulse. Here a continuous spectrum is represented by an infinite Hilbert–Schmidt Hankel operator. [41K](whichwave-protocol.md) records the Laguerre transformation, rank-one theorem and single-excitation Slater overlaps. We use those ingredients as prior work.
* Literature searches included structured and unrestricted rank-one approximation, Carleman and Burbea inequalities, Wehrl functionals, coherent-state concentration, inverse exponential equations, fermionic fidelity and later papers citing the same ingredients. Access to public manuscripts, selected journal links and abstracts. No proof of priority.

## Fixed comparison

1. For full fidelity at least .96 seek a uniform template error bound $3\epsilon$. Test optimality as $\epsilon\downarrow0$. Distinguish the stability of a target from the stability of the unknown preparation, and a chosen clock from a freely aligned clock. Keep any restriction on the error range explicit. No assumed drive cost or time locality.
2. Benchmark coherent mixtures of the first and third Laguerre shapes, including both relative signs. Compute singular values by continuous quadrature and finite coefficients. Compare template overlaps from direct integrals and maximization over the disk. Include wrong widths, two streams, complex coefficients, higher shapes and translations. Refine search and quadrature independently, target absolute agreement $10^{-8}$ on resolved cases, keep failed variants. Try to defeat the bound using a small observed band.
3. One illustrative consistency test for a specified known target whose maximum template fidelity is .88 against a claimed .99 global projection. Use the theorem only within its range. Independent absolute probability bias .005 for each hypothesis, midpoint cut, size and miss at most .01, no postselection. Include what establishing the template limit requires. The other cases are diagnostics.

## Queries

~~~text
1 stability rank one Hankel operators Hilbert Schmidt norm distance rank one Hankel exponentials frequency Hardy space sharp stability constant
2 quantitative stability Carleman inequality Hardy space Bergman disk sharp concentration coherent states reproducing kernel Kulikov Frank Lieb stability Cauchy transform
3 stability of maximizers Burbea inequality Hardy quantitative Carleman disk Hardy space distance coherent kernels best constants hypercontractivity
4 stability rank one Hankel structured low rank approximation exponential distance rank one sequences Frobenius norm geometric sequence matrix Cadzow rank-one Hankel approximation
5 stability Hankel integral operators distance rank one analytic geometric exponential anti diagonal Hankel near product solutions Cauchy functional equation stability
6 fermion bosonization single current pulse leviton Slater determinant overlap fidelity stability wave profile fractionalization quantum channel finite bandwidth reconstruction
7 sharp stability constant quantitative product form SU(1,1) coherent state Wehrl inequality Hardy Carleman Kulikov hyperbolic disk 2026
8 Kulikov 2026 stability Carleman inequality Hardy Bergman hyperbolic disk H^2 norm defect optimal stability constant quartic norm near optimizers Theorem Gómez
9 "rank-one Hankel" "optimal" stability approximation unstructured geometric convergence distance structured rank 1 projection tangent angle Friedrichs angle Cadzow Hankel
10 Stability of convex functionals Bergman 2508.01939 Hardy inequality later work Carleman sharp deficit exponent Hardy H2
11 Carleman inequality Hardy space stability squared reproducing kernel sharp remainder quartic H2 2/3 1/3 normalized max disk Burbea second variation
11 sharp stability coherent state Hardy inequality quartic extremizer Hardy Bergman deficit 2/3
12 'Hankel' rank one approximation Frobenius distance structured unstructured factor 3 ratio rank one optimal structured low-rank approximations anti-diagonal
12 stability Carleman quartic Hardy sharp inequality stability Wigner SU(1,1) 2/3 deficit
13 stability Carleman's inequality sharp Sobolev inequality Hardy spaces improved coefficients Hardy Hilbert disk weighted analytic equivalent spherical harmonics stability conjecture 2026
~~~

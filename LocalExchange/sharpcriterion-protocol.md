# 70Z · Which random scales allow a sharp local field theory?

31 December 2026 UTC · [Source b6eb8b34](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b6eb8b344c4139384c865325173be065de472205) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Within [70W](onecenter.md), seek a criterion in terms of the moments of V equivalent to existence of the sharp family in [70Y](sharpfields.md). Check whether existence forces essential self-adjointness on the polynomial domain. A single self-adjoint extension for an isolated operator need not settle this question.

## Literature screen

[Berg, Simanek and Wellman, Analysis Mathematica 51 (2025)](https://doi.org/10.1007/s10476-025-00120-6), [Theorem 4.1 and the Riesz statement immediately below on p. 7](https://arxiv.org/pdf/2502.12229#page=7), prove density for polynomial ideals when a determinate measure has infinite index and no mass at the zeros. They trace the weighted index to Berg and Durán and the nonreal linear case to Riesz. The [entire kernel from 70Y](sharpfields-protocol.md) handles the other direction. For more general Fock criteria see [Falconi, Theorem 3.1](https://arxiv.org/pdf/1405.6570), [Math. Phys. Anal. Geom. 2015](https://doi.org/10.1007/s11040-015-9173-x). Here the free linear field has elementary analytic vectors, but the scale multiplying it may be unbounded. We need to justify the smaller polynomial domain.

Search looked backward and forward at density, weighted moment determinacy, free-field closures and strong commutation. Abstracts where full papers unavailable. No claim that a new moment theorem is needed. The question here concerns simultaneous sharp field extensions, including a possible atom at zero scale.

## Design

Try testing all nonnegative integer weights $v^k d\mu$. Use an unbounded exponential gain of mean one with ordinary oscillators, discrete gains including zero and the [failed lognormal](sharpfields-data.csv). Numerically check a graph approximation with exact factorial moments against independent Gauss–Laguerre integration and held-out points. Project $e^{-v}$ in weight $(1+v)v^k e^{-v}$ at degrees 0, 2, 5, 9 and held-out 14 for k=0,1,4,10. Require monotonically decreasing integrated errors and agreement within $10^{-8}$ relative to the target squared norm. A far-tail point need not improve. Numerical approximation is illustrative only.

Observable comparator for independently resampled gains: fixed unit-normal quadrature vs exponential scale mixture, both Gaussian wave and quantum field meter. At $s=2$ test the mean cosine of [70X](samepowers.md) against .235 with 5,000 trials, total absolute bias .01 including misses (score zero). Require both Hoeffding bounds below .001. Verify direct samples at two sizes within five standard errors, seed 70026. Calibrate response and scale drift separately with test waveforms. No finite trial certifies density or exact sharp commutation.

## Search log

~~~text
site:arxiv.org Hamburger moment problem polynomial density graph norm L2(1+x^2) M Riesz essential self-adjointness multiplication polynomial criterion
"polynomial" "ultradeterminate" multidimensional moment problem Petersen strictly determinate polynomial weighted graph norms
"strongly determinate" moment problem "ultradeterminate" orthogonal polynomials Putinar Schmüdgen operators
site:arxiv.org infinite index determinacy Hankel measure x^k moment problem polynomials dense powers Berg Duran index determinacy M Riesz
site:arxiv.org "index of determinacy" "polynomials" Berg Durán non-discrete measures multiple weights
site:arxiv.org "self-adjointness" "Wightman fields" local algebras strong commutativity quasi analytic vectors uniqueness real smear
site:arxiv.org "essential self-adjointness" Fock space Segal field finite particle vectors analytic core creation annihilation operators theorem
"essentially selfadjoint" "direct integrals" "Fock" vacuum mixtures scale quantum field powers polynomials densities moment problem
site:arxiv.org quantum fields polynomial core non unique scale mixtures strong commutation locality sharp unbounded Fock fields moment problems
"index of determinacy" "infinite" Berg Duran subtract points add point determinate 2025
site:arxiv.org "M. Riesz" "density" moment problem graph norm equivalence polynomial Hamburger Berg Simon
site:arxiv.org "strong commutativity" "operator bounds" free field polynomials selfadjointness Driessler Frohlich 2025
"The Classical Moment Problem as a Self-Adjoint Finite Difference Operator" Barry Simon arxiv Theorem 2 dense
site:arxiv.org "graph norm" "Hamburger" determinate multiplication operator polynomials density Berg Szwarc Riesz theorem moments Simon
site:arxiv.org "M. Riesz" "determinate" "density" L2 polynomials determinate moment problem Schmüdgen proof Berg
"Riesz" "determinate" "polynomials are dense" Theorem L2(1+x2)dmu Hamburger moment problem theorem putinar 2026
"Analytic Versus Algebraic Density of Polynomials" doi Berg published polynomials 2026
"analytic versus algebraic density" "polynomials" index determinacy cited 2026 powers weighted
~~~

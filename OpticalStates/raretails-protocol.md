# 42O · Can rare large contributions restore positivity?

29 December 2026 UTC · [Source 5d6c95d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5d6c95d91106586d68136e13e5a0a4dcc2c972b5) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[42N](bulknoise-proof.md) used ordinary fourth moments. Fix the same homogeneous isotropic independently scattered local gradient noise with **only** the finite second moment of its Lévy measure. This is required by the measured minimum covariance. Does reflection positivity for bounded observables force the Gaussian law in this class?

* [Albeverio, Gottschalk and Wu, Lemma 5.10 and Proposition 5.11](https://arxiv.org/pdf/math-ph/0409056#page=30) choose two probes and use high truncated moments to exclude positivity in a class of Euclidean convolutions. Their non-Gaussian hypothesis there includes existence of all moments. [42N's search](bulknoise-protocol.md) records the other closest exclusions and the distinction from the hyperbolic gradient setting.
* [Generating functional comparison on hyperbolic space, pp. 10–13](https://arxiv.org/pdf/math-ph/0611006#page=11) and [reflection positivity on intervals, Theorem 3.2](https://arxiv.org/pdf/1608.04010#page=5) motivate testing bounded functions directly and comparing decay along dilations. [Casini, p. 9](https://arxiv.org/pdf/1004.4599#page=9) discusses a stronger notion involving arbitrary powers of a reflected kernel. Independent divisibility of the classical noise does not imply reflection positivity of its roots. Test the full kernel.
* The [Bessel representation of characteristic functions of elliptical laws, Theorem 3.1](https://arxiv.org/pdf/2112.06472#page=6) provides context for a heavy-tailed control. Use an elementary scale mixture as well. Searched related indexed texts including later work on generating functionals, wavelets, vanishing moments, conformal positivity and jump processes. No exhaustive coverage or priority claim.

## Fixed comparison

Compare centered cosines of linear readings after the same inversion as 42N. Pair a fixed nonnegative probe with a narrowing test with zero integral and zero first moment. Check whether the different rates of far-field decay permit a negative two by two determinant with only finite second moments. Account for every tail and for a Gaussian background. Check the matched Gaussian and a probe with no cancellations as controls.

Use a compound Poisson intensity of one with an isotropic two-dimensional Student mark with three degrees of freedom rescaled to unit coordinate variance. Its fourth moment does not exist. Use a radius $e^{-.5}$ for the wide test and $e^{-u}$ for $u=1,2,3,4,5,6$, with 7 and 8 held out. Test normalized reflected products above one, with a 1% numerical safety margin. Compare direct and stable evaluations, refine integration and require 1% relative stability in the decisive ratio on held-out cases. Compare the first two probes directly with the physical boundary covariance. Use one local cosine at twice the independently calibrated root-mean-square inverse to compare the broad test's ordinary noise law with a Gaussian on independent launches. Allow .005 total mean bias and one-sided .01 error. Treat other calculations as mathematical checks.

## Queries

~~~text
1 site:arxiv.org reflection positivity characteristic functional infinitely divisible Levy fields heavy tails non Gaussian finite variance without moments bounded exponentials Osterwalder Schrader
1 site:arxiv.org Levy noise infinite fourth moments quantum fields reflection positivity conditionally positive generating functional truncated four point
2 site:arxiv.org Gaussian characterization stationary conformally invariant infinitely divisible fields reflection positivity functional Schoenberg state continuous correlation no moments chiral current
2 site:arxiv.org stochastic positivity Euclidean random field counterexample reflection positivity finite variance characteristic functional derivatives truncated
3 site:arxiv.org reflection positivity infinitely divisible kernels conditionally positive definite log entropy positivity conformal invariance Levy Casini
3 site:arxiv.org reflection positive probability measures on dual group Gaussian non Gaussian white noise reflection positive non local
4 site:arxiv.org Herglotz reflection positivity homogeneous fields one dimensional conformal unitary bound spectrum positive mixtures Laplace transforms 1d CFT
4 site:arxiv.org reflection positivity Schwinger functions exponential functional test functions bounded Euclidean fields tempered non polynomial test
5 site:arxiv.org Levy white noise reflection positivity characteristic functions without moments convolutions Albeverio Gaussianity Euclidean invariance 2025 2026
5 site:arxiv.org moment free characterization GFF conformal invariance heavy tails stable field no second moments domain Markov property Brownian excursion
6 site:arxiv.org positivity Euclidean functional infinitely divisible conditional reflection positivity Poisson Schwinger functional characteristic exponential tests Albeverio Gottschalk Wu
6 site:arxiv.org positivity reflection Levy fields heavy tails Euclidean random generalized functional Schauder white noise convoluted no finite moments
7 site:arxiv.org gaussian divisible fields covariance of bounded functions independent jumps infinitely divisible association codifference central limit stable tails generalized white noise Poisson integration Levy measure
7 site:arxiv.org Lévy measure tail regular variation codifference dependence characteristic functions symmetric stable non Gaussian covariation
8 site:arxiv.org reflection positivity interval scale invariant Laplace characterization unitary complementary series positive definite functions Hankel matrices Widder Neeb
8 site:arxiv.org reflection positive representations Euclidean random fields regularity OS axioms generating function reflection kernel exponential
9 site:arxiv.org vanishing moments test functions reflection positivity failure Poisson Schwinger functions convolutions negative metric Cauchy Schwarz two point unequal scaling Euclidean fields
9 site:arxiv.org wavelets non Gaussian reflection positivity harmonic Poisson functionals violations moment cancellation derivative high multipoles AdS CFT
10 site:arxiv.org positivity conformal field theory reflection Cauchy-Schwarz multipole scaling dimension correlation smeared operators conformal bootstrap shadow positive norm
10 site:arxiv.org characterization Euclidean Gaussian field independently scattered noise non Gaussian OS positivity infinite divisible correlation cosine characteristic exponent Lévy functional
11 site:arxiv.org infinitely divisible codifference independently scattered random measure characteristic function cosine covariance kernel bound Levy mixing two functions
11 site:arxiv.org Levy measures cosine trigonometric function covariance joint characteristic exponent codifference random integrals jump dependency
12 site:arxiv.org multivariate Student t three degrees characteristic function Bessel K (1+z) exponential infinitely divisible heavy tails isotropic multivariate Student mixture
~~~

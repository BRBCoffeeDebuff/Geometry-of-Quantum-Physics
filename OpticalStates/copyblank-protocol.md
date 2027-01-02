# 57A · Can independently prepared copies cancel a hidden random signal?

31 December 2026 UTC · [Source 34d6fc0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/34d6fc0e49d4f13db59f4c2282671da9fb3e9a10) · [Plan](../RESEARCH_PLAN.md)

## Question

A single fixed known-phase pulse is presented either to the reader of [56U](counttail-proof.md) or in two independently prepared copies to a passive balanced mixer with a difference monitor. Use a shared phase reference, independent conditional fluctuations, orthogonal mixing of **all informative coordinates**, no shared source seed, and the same pulse law in both configurations. Blank noise is whitened and Gaussian. Ask whether exact blank statistics in the difference channel force the single pulse back to a deterministic shift. For finite precision, assume an independent random displacement on top of blank noise. Given the measured mean signal vector and the excess fluctuation power in the difference port, what can any fixed reader report? Try to bound a single event sharply, including arbitrary orientations of the added shifts.

## Prior results

* [Andersson, Curty and Jex, p. 2](https://arxiv.org/pdf/quant-ph/0601130#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.74.022304)) use exactly the sum and difference of two coherent states in a balanced comparator. [Cuesta, Theorems 4 and 9](https://arxiv.org/pdf/1902.05298#page=7) ([JMP](https://doi.org/10.1063/1.5122955)) studies factorization of both outputs. Our exact premise is equality of one marginal to a known Gaussian. The classical decomposition step is Cramér's theorem, used already in [37B](pairing-proof.md). [Bobkov, Chistyakov and Götze, Theorem 1.1 and discussion](https://arxiv.org/pdf/1512.03571#page=2) treat regularized stability in information distances. The finite-variance argument here must not infer a general stability result from exact Cramér.
* [Dulek, Gezici and Arikan, IEEE TSP 61, 3303 (2013), Propositions 1–2](https://repository.bilkent.edu.tr/bitstreams/7682dd85-dfd6-4092-9b11-172a5529c3ae/download#page=3) classifies detection probability curvature versus power and two-power time sharing at fixed false alarm and average power. The power-only improvement is prior. The proposed comparison also fixes the vector mean independently, so the variance paid at a dark port can differ from total power. [56V](radialnoise.md) permits fluctuations to carry the signal, and [56W](manymarks.md) permits unbounded sporadic shifts.
* Search included Gaussian decomposition, stability, optics, two-copy comparison, distributional distances, stochastic signaling and moment bounds. Public full texts and indexed matches only. There is no priority inference.

## Predeclared comparison

Use the 0.04 and 0.84 mean counts of 56U as the primary case with two-count threshold and expected field norm two in blank noise units. Compare a direct Poisson law, a known Gaussian displacement, random displacements, and the consequences of an independent dark-port monitor. Keep one other threshold and a different signal strength as controls. Test shared noise, changes of the deterministic mean, missing coordinates and imperfect cancellation. If using a moment optimization, verify global inequalities, compare to an independent discretization and simulate the actual vector records. Tolerance $10^{-7}$ on resolved continuous constraints, separate grid error and sampling error. No inference from an uncalibrated dark click or postselected trials.

## Queries

~~~text
1 Characterization coherent states by measuring dark output beam splitter independent copies vacuum Gaussian quantum Darmois Skitovich theorem Gaussian closeness optical
2 site:arxiv.org beam splitter identical coherent state copies antisymmetric mode vacuum test coherent state comparison Gaussian states Cramer theorem
3 site:arxiv.org quantum Cramer theorem independent sum Gaussian convolution beam splitter Darmois stability Gaussian states optical characterization
4 site:arxiv.org robust stability Cramer theorem gaussian sum independent random variables convolution Kolmogorov total variation smoothed vectors
5 site:arxiv.org independent copies classical fields detector clicks difference port balanced splitter dark optical heterodyne coherent states hidden variable stochastic optics counting
6 Cramer Gaussian decompositions identically distributed differences independence phase retrieval autocorrelation absolute value characteristic functions Gaussian sum difference theorem
7 site:arxiv.org two copies non Gaussian input states beam splitter one gaussian output Cramer theorem phase-space gaussian states bosonic
8 site:arxiv.org Andersson Curty Jex coherent states comparison beam splitter universal dark port comparing pure states
9 site:arxiv.org Cramer theorem stability adding Gaussian noise smoothed distributions Bobkov Chistyakov Gotze entropy distance
10 site:arxiv.org Cramér theorem decomposition Gaussian independent vector differences Gaussian black box assumptions only marginal variance gaussian normalized inverse detection
11 site:arxiv.org quantum non-Gaussianity beam splitter one output gaussian Cramer theorem stinespring identical copies quantum central limit theorem
12 site:arxiv.org Gaussian location mixtures total variation bound via covariance excess trace second order Taylor Gaussian shift total variation Jensen Pinsker randomized signal
13 site:arxiv.org total variation two Gaussian mixtures matching moments Hermite expansion Gaussian convolution centered small shifts optimal coefficient
14 site:arxiv.org Husimi Q dark port purity two identical copies balanced beam splitter vacuum probability Gaussian comparison coherent state purity phase space classical mixture
15 site:arxiv.org Cramer Rao normal distribution if X-Y gaussian Cramer levy theorem independent decomposition Gaussian stability theorem noise
16 site:arxiv.org Gaussian smoothing mean zero additive perturbation variation norm Taylor remainder covariance trace TV bound Gaussian mixtures kernel L1
17 optimal stochastic signaling in Gaussian noise detector Neyman Pearson fixed average power optimal randomization two signals Gaussian tail probability maximize detection Cagri Goken Gezici
18 site:arxiv.org optimal randomization signal amplitudes Neyman Pearson detector AWGN fixed mean variance two mass points optimal detection power constraints
19 sharp Jensen inequality second derivative variance fixed mean Gaussian CDF two point extremal probability Chebyshev Markov problem
20 optimal stochastic signaling fixed average amplitude and energy AWGN Neyman Pearson Gaussian CDF concave envelope Onur Dulek
21 site:arxiv.org quadratic majorants of logistic sigmoid Gaussian distribution function optimal moments variance mean bound probability detection
22 "Convexity Properties of Detection Probability" doi Dulek 2013 average power and mean amplitude constraints two levels
23 site:arxiv.org moment problems mean variance sigmoidal function quadratic majorant two point extremal support Pinelis nonnegative variables
24 site:arxiv.org probability of Gaussian CDF given mean and variance unimodal derivative two point optimizer sharp quadratic upper bounds
25 site:arxiv.org independent coherent optical copies difference port blank classical random signal Gaussian Cramer dark test additive noise mixed Gaussian optical moment constraints
~~~

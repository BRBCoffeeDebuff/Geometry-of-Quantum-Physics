# 56U · Can a finite Gaussian signal give the entire coherent-state count distribution?

31 December 2026 UTC · [Source 8b972e9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8b972e9e67c7e43c181ece9ccd3bdaba9d59b995) · [Plan](../RESEARCH_PLAN.md)

## Claim under test

Use two fixed incident preparations and **one** classical reader, allowed arbitrary postprocessing of all observed sheet coordinates. Blank and pulse have the same Gaussian covariance and any finite squared whitened mean separation $d^2$, including nonlinear writing and a fixed known pulse direction. Given a standard photon counter with Poisson numbers of means $0<\lambda_0<\lambda_1$ (dark and dark plus pulse), can all counts be reproduced at finite $d$? Replace counts by a report saturating at $K$. Find the least possible $d$ and its large-$K$ behavior or identify a loophole. No unit-efficiency assumption. Distinguish between single-pair simulation and a common response for an arbitrary input family.

## Overlap

* The [Gaussian testing curve and Theorem 2.10](https://arxiv.org/pdf/1905.02383#page=12) ([JRSS B](https://doi.org/10.1111/rssb.12454)) give the normal tradeoff and Blackwell's comparison of binary experiments. [Optimal Conversion, §2](https://arxiv.org/pdf/2611.01218#page=5) (preprint) explicitly uses differences of normal quantiles of test probabilities. [Infinitely divisible privacy, Theorems 13 and 22 as described on p. 3](https://arxiv.org/pdf/2512.00734#page=3) (preprint) includes Poisson tradeoffs and coarsening. Treat the criterion for exact comparison as established prior work. [Ray and Schmidt-Hieber, p. 1](https://arxiv.org/pdf/1608.01824) ([published](https://doi.org/10.4171/MSL/1-2-1)) concern asymptotic comparison in a different regime.
* [56R's optical review](extralight-protocol.md) concerns a single threshold. [56S](writtenpower-proof.md) gives freedom to write a finite nonlinear mean and [56T](lateefficiency-proof.md) compares different binary readers. The new application asks how much **one** record resolved into more count outcomes costs in sheet units, including finite saturation and the large-threshold scaling. Searched exact simulation, Gaussian and Poisson comparisons, likelihood ratio moments, count cutoff and optical detector negativity. Public literature and selected citations, no priority assertion.

## Checks fixed in advance

Compare a direct photon counter, independent Bernoulli thinning, Poisson dark counts, and Gaussian thresholds. Include an ordinary classical wave with a stochastic Poisson emission rule having access to the input intensity. Test saturation and no dark events separately. Use arbitrary positive means in the argument and include a higher-background held-out example. Check the tradeoff by a second numerical method, an explicit finite simulation channel or optimization and independent trials. Use $10^{-8}$ deterministic tolerance on resolved probabilities. Give one implementable, finite decision with sample count, bias budget, recovery, coincidences and a narrow null. Avoid turning an unreachable rare tail into an experimental claim.

## Queries

~~~text
1 Blackwell comparison poisson family versus Gaussian experiment exact Markov kernel Gaussian domination Poisson likelihood ratio tail testing curve Gaussian differential privacy counting processes
2 site:arxiv.org Gaussian differential privacy Poisson distributions tradeoff function not Gaussian differential privacy Poisson mechanism zCDP unbounded counts privacy profile tail binomial truncated poisson
3 site:arxiv.org Gaussian differential privacy finite discrete distributions minimal mu Poisson CDF tradeoff f-DP Blackwell exact tight privacy curves hypothesis testing
4 site:arxiv.org statistical comparison Gaussian Poisson law Blackwell dominance experiment convex order impossibility garbling Poisson experiment Gaussian exact deficiency photon counting zero noise
5 site:arxiv.org Gaussian positive Wigner function classical representation photon counting poisson photon number POVM negativity photodetection dark background no-go Gaussian stochastic phase space field model reproducing count distributions
6 site:arxiv.org asymptotic equivalence Poisson and Gaussian experiments Le Cam deficiencies exact simulation Blackwell likelihood ratio randomization criterion nonasymptotic means count noisy
7 site:arxiv.org Gaussian differential privacy reverse engineering privacy parameters finite output trade-off distributions GDP threshold sup Phi inverse cumulative likelihood ROC conversion
8 site:arxiv.org 'Poisson' 'GDP' characteristic function privacy loss distribution compound Poisson infinitely divisible 2026 Gaussian domination nonzero tails privacy parameter lower bound
9 site:arxiv.org 'Poisson mechanism' zCDP zero concentrated differential privacy Poisson distribution Renyi divergence data processing Gaussian histogram two poisson laws
10 site:arxiv.org zCDP Renyi divergence Poisson Gaussian power distributions explicit formula Blackwell binary experiments curve testing tails Proposition van Erven Harremoes
11 site:arxiv.org logarithmic Gaussian quantile gamma poisson tails monotonic probit link ordered gamma distribution quantile contraction asymptotics sqrt log Mills ratio
12 site:arxiv.org photon-counting measurement device dark counts Wigner negativity positive coherent states measurement POVM photon number resolving classical phase-space exact reproduction counter noise 2026
13 site:arxiv.org 'Optimal Conversion from Zero-Concentrated' GDP Poisson Gaussian curve tradeoff 2026
14 site:arxiv.org GDP guarantees 'Poisson differential privacy' Blackwell comparison Gaussian ROC 2026 Neyman Pearson
15 site:arxiv.org photon number detector Wigner function arbitrary Fock outcomes negativity dark counts measurement simultaneous nonclassicality noisy detector click truncation PNRD 2026
16 site:arxiv.org 'Poisson distribution' Rényi divergence order alpha exponential family Poisson formula Markov transformation divergence log Gaussian comparison
17 site:arxiv.org Gaussian tradeoff function probability mass functions discrete Gaussian mechanism Poisson output f-DP curve normal inverse quantile Neyman Pearson threshold tests
~~~

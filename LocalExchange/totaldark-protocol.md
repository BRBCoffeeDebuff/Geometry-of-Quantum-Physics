# 92S · When do accidental marks restore compatibility?

2 January 2027 UTC · [Source 0be9e56f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0be9e56f7d9439852f21226e291f7e930a2832e2) · [Plan](../RESEARCH_PLAN.md)

## Dark events at fixed total rate

Keep [92R's fixed fraction experiment](activeshare.md). Independently add a Poisson background of mean $b$ across the selected gates before thresholding, with uniform positions. Each gate has probability $1-\exp(-b/k)$ of at least one such event. The candidate initially has arbitrary active answers. Then require the candidate to suffer the same independently tested addition of background after those answers. Distinguish exact equality, convergence and statistical separation.

Ask whether any finite background restores compatibility. For finite-support number distributions, seek a criterion in terms of the generating polynomial after formal inverse thinning. Test the fair vacuum or two-photon case at efficiency .75, selected fraction one half, against pure one, pure two and a mixture with nonzero vacuum. Try a signed polynomial whose coefficient at zero gives a misleading answer. Do not extrapolate from a numerical cutoff.

## Originality checkpoint

[The loss index and inversion screen](activeshare-protocol.md) includes [Kella and Löpker, Examples 3 and 4](https://arxiv.org/pdf/2202.10296#page=17) on support gaps and Poisson laws. The [inverse photocount problem, Phys. Rev. A 107, 043710](https://doi.org/10.1103/PhysRevA.107.043710) concerns reconstruction and convergence. The finite-support case permits entire generating functions. [DLMF 18.23.5](https://dlmf.nist.gov/18.23.E5) is the Charlier generating identity. [Pólya's positivity theorem as stated in arXiv:2610.14535, Theorem 1.1](https://arxiv.org/pdf/2610.14535#page=2) concerns multiplication by a power of a sum. Here the relevant multiplier is the Poisson generating function. These ingredients are established. Searches covered the available texts and neighboring work on positivity, optical deconvolution and classical limits. No claim of priority or comprehensive access.

## Comparison

Compare exact ordinary optical probabilities and fixed shared instructions with and without a separate independent dark channel. Test the earlier finite triple score at the same six stations including $b=0,.01,.1,.3,.6,1$. Keep [the primary design and .002 allowance](threeslips-protocol.md) as an existing sensitivity baseline only. Use direct occupancy, convex optimization, signed coefficient convolution and a positive parent-law check. Seed 92019. Tolerance $10^{-8}$. Record how to calibrate background independently and why an unobserved reset can invalidate the comparison. Do not turn exact incompatibility into a finite-sample rejection.

## Search log

~~~text
inverse Bernoulli thinning Poisson noise added zero two photon mixture maximum possible loss deconvolution Kella Loepker photon number nonclassical depth dark counts
nonclassicality depth photon statistics added Poissonian noise mixed coherent Fock states positive inverse Bernoulli transformation quantum efficiency loss  vacuum two photon state Charlier polynomials
factorial cumulants Poisson Charlier polynomial positivity binomial thinning mixed Poisson plus finite distribution extractable convolution p-thickening Kella finite support gap
photon number statistics nonclassical light independent Poisson background two photon mixture loss inverse Bernoulli transform Klyshko inequalities maximal efficiency Lee depth
inverse binomial thinning addition Poisson plus random variable thickening positivity photon number distribution deconvolution signed measures Charlier polynomial Kella
inverse Bernoulli transform applicability criterion photocount statistics convergence formula arxiv 2023 additional noise photocount distribution inversion Poisson
positive coefficients exponential polynomial e^x eventual coefficients nonnegative polynomial positive half-line Polya theorem generating function Poisson smoothing Charlier
Poisson smoothing signed measure polynomial positive necessary sufficient eventual nonnegative coefficients exponential multiple probability generating function convolution positive polynomials Pólya
positive polynomial positive coefficients eventually convolution binomial Pólya theorem simplex degree bound positive orthant univariate Polya Bernstein coefficients rational functions
~~~

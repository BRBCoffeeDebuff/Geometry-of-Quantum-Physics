# 70X · Can a bounded reading disagree when all polynomial tests agree?

31 December 2026 UTC · [Source f030fe83](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f030fe834c632a1bb8a5ba95d377ee5dc2b5f41e) · [Plan](../RESEARCH_PLAN.md)

## Screen

[Heyde, JRSS B 25 (1963), pp. 392–393](https://doi.org/10.1111/j.2517-6161.1963.tb00521.x) and earlier Stieltjes constructions give different positive laws with the same lognormal moments. See also [Kleiber, §4](https://arxiv.org/pdf/1306.0364#page=8), [published version](https://doi.org/10.1007/s00362-013-0535-9), for perturbation classes, a different base distribution and historical references. [Drago and Moretti, Theorem 23, (35)](https://arxiv.org/pdf/1903.07496#page=23), [Lett. Math. Phys.](https://doi.org/10.1007/s11005-020-01277-x), treat positive operator valued measures and compressions for symmetric observables. A symmetric polynomial observable alone need not specify a unique bounded readout.

Followed the historical and later moment references, searched quadrature and variance-mixture tests and limits of commutativity. Indexed texts, some older papers available only as abstracts. Use established identities. The project-specific issue is how to read the moment conclusion of [70W](onecenter.md) in a detector. Do not assert that all possible extensions of the field satisfy the same local measurement axioms.

## Predeclared check

Choose $V=\exp(2Z-2)$ with standard normal Z tilted by $1\pm\sin(\pi Z/2)$. In an explicit scale-mixture readout take $Q=\sqrt V X$ with X an independent standard normal. Compare ordinary Gaussian waves and quantum quadratures conditioned on V, with the same instrument. Measure $\cos(\sqrt{2s}Q)$ at $s=e^2$ and held-out $s=1$. Test if the two perturbed laws separate despite identical moments. Also test whether for arbitrary scale mixtures a near-Gaussian bounded reading limits fourth moments. Challenge with a very rare large scale.

Compute Laplace integrals by adaptive quadrature and 1,024 and 4,096 subinterval composite integration on [−12,12], tolerance $10^{-9}$ at refinement. Check moments 0 through 8 after exponential tilting to avoid missing tails. Verify with rejection samples at two sizes to five empirical standard errors, seed 70024. For independent trials of the two tilted preparations at $s=e^2$ choose the plus law below a mean cosine of .45, minus otherwise. Require both Hoeffding risks below .001 at 6,000 trials with .01 absolute bias in the mean including gain errors, clipping and unresolved events (score missing as zero). Check references and the full response independently by waveform injection. One classification rule, no claims about untested readout laws.

## Search log

~~~text
site:arxiv.org "lognormal" "Stieltjes class" Heyde same moments sin log examples normal mixtures
site:arxiv.org Laplace variance mixture gaussian scale identifiability "scale mixtures" characteristic function inversion
site:arxiv.org moment indeterminate quantum observable selfadjoint extension moment problem POVM field GNS Moretti Drago
"moment problem" "Wightman" "strong commutativity" self adjoint extensions observable field numbers moment indeterminacy
site:arxiv.org "quantitative" "Jensen" gap Laplace transform exponential mean sharp stability lower bound concentration
site:arxiv.org Laplace transform Jensen gap exponential negative random variable concentration sharp inequality first absolute deviation Pinsker
site:arxiv.org lognormal distribution Laplace transform Stieltjes class exact integral variance mixture all moments
"Gaussian scale mixture" "normality" "characteristic function" Jensen inequality Laplace mean variance test two frequencies
"probability" "characteristic function" strict Jensen Gaussian variance mixture two frequencies scale equality test
"Laplace transform" "scale mixture of normals" identification nonparametric mixing distribution ratios Jensen variance 2026
site:arxiv.org "moment problem" "quantum" "indeterminate" homodyne quadrature solution example
site:arxiv.org "strong commutativity" local quantum fields energy bounds reference Driessler Frohlich weak versus strong commutativity
"On a property of the lognormal distribution" Heyde 1963 DOI proof lognormal sine
"The notion of observable and the moment problem" Drago Moretti journal theorem arxiv DOI observables moment problem
site:arxiv.org "Laplace" "Stieltjes classes" lognormal functions identical moments characteristic functions 2024
site:arxiv.org "strong commutativity" "Wightman" observables moment integrable operators energy bounds self-adjoint exponentiation
site:arxiv.org "A continuous mixture of Gaussian" scale mixtures of normals characteristic function Schoenberg theorem Bernstein
"Normal scale mixtures" "Laplace transform" one-dimensional characteristic function theorem completely monotone Andrews Mallows
~~~

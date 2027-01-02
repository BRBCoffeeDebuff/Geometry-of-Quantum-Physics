# 84L · How rare are simultaneous deposits above a fixed threshold at any number of meters?

2 January 2027 UTC · [Source 3f073fc6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3f073fc631654803fcdcda15ee48787c58ddeae0) · [Plan](../RESEARCH_PLAN.md)

## Scope and priority

Test the leading probability that at least $k$ of $m$ calibrated meters each reach $\alpha$ of the initial action, $2\le k\le m$ and $0<\alpha<1/k$. Keep the [84K](sharingpair.md) star and [84J](twolow.md) simplex. Prior calculations treated a single near tie. Ask whether the power of duration multiplies by $k-1$ and whether the label weights are proportional to products of $k$ gains squared individually. Try to remove any assumption that the limiting response avoids the threshold.

* [84J](twolow-protocol.md) and [84K](sharingpair-protocol.md) cover the pair product, spectral control and power-law pulse sources. [Vitanov and Suominen](https://doi.org/10.1103/PhysRevA.59.4580), [Eqs. (1)–(4)](https://arxiv.org/pdf/quant-ph/9811065#page=1), study nonlinear two-state crossings, including odd powers and constant coupling. [Sinitsyn](https://doi.org/10.1088/0305-4470/37/44/016), [discussion of Eqs. (3)–(4)](https://arxiv.org/pdf/quant-ph/0403113#page=4), uses complex paths for linear multistate crossings. Here the limiting motion goes from large positive argument to zero in a rank-one polynomial field with a repeated leading eigenvalue.
* The analytic principle is prior. [Cotti, Dubrovin and Guzzetti](https://doi.org/10.1215/00127094-2018-0059), [Theorem 2.1, Sibuya, parts ii–iv](https://arxiv.org/pdf/1706.04808#page=14), give sectorial holomorphic block reduction with parameters at an irregular singularity. Use a direct damping argument for this polynomial rank-one case to avoid assuming a nondegenerate dark block or real analyticity of a mere pointwise limit. Searches include analytic continuation, higher crossings, order statistics and later work. Selected papers and abstracts only. No priority claim.

## Registered tests

Use $\alpha=.20$, $k=m=3$, $p=(.60,.30,.10)$ and quadratic links as the main example. Test equal spacing, unequal spacing, coincident frequencies, widely spaced losers, a four-tone profile and a fresh 50/30/20 check. For the reduced equation compare complex direction propagation, two step sizes and direct real integration on finite but increasing intervals. Aim for .002 agreement on checked populations at final cutoffs. Check a two-port boundary at .25 against the certified binary result. Vary scaled volume cutoff 4, 8, 12 separately from refinement. In the physical star target a shrinking central region by change of variables at durations 128, 512 and 2,048. Report the sampled region explicitly, check a larger region and compare with the unstratified [84K grid](sharingpair-data.csv). These are numerical estimates, without claims of verified support or precise finite-duration error. Keep failures and report an illustrative real-trial sensitivity separately.

## Search log

~~~text
site:arxiv.org Sibuya Stokes multiplier analytic parameters polynomial system Schrödinger canonical solution decreasing sector first order matrix ODE
site:arxiv.org holomorphic Stokes matrices parameter dependence irregular singularity polynomial first order systems coalescing eigenvalues Wasow theorem
site:arxiv.org Landau Zener nonadiabatic multilevel power law detuning Stokes sectors counterintuitive transition contour analytic continuation real time
site:arxiv.org "Landau-Zener" nonlinear power sweep polynomial multistate star probabilities higher order level crossing asymptotics Stokes
site:arxiv.org "Gumbel" top k ties probability product softmax zero temperature pair asymptotics triple ties conditional distribution
"multistate" power "sweep" Demkov Osherov polynomial time rank one degenerate band outgoing populations
"adiabatic" many level crossings population analytic parameters Stokes line complex nonlinear sweep degenerate dark levels
~~~

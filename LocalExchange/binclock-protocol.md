# 91E · What can a clock with just a few bins hide?

2 January 2027 UTC · [Source 9b4939cd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b4939cd7bc9a24e01a5d7c15b20743e7d1ea394) · [Plan](../RESEARCH_PLAN.md)

## Claim to try

Can a receiver hide unequal payments when every available early-tag total equals the energy the load has already acquired by that cut? Derive a sharp variance limit under each of three levels of knowledge. Keep a uniform first mark with [91B's complete mean curve](afterthemark.md), keep the uniform mark and only the means at bin edges, or drop both conditions except the full mean of one. In the third case retain a known maximum of one unit available at first response. Allow unknown distributions within each bin. Determine the best placement of cuts before seeing data. Seek a conservative version allowing nonzero measured differences.

## Literature screen

* Ordered transport is established. [Nutz and Wang, Annals of Applied Probability, §2 before Theorem 2.1 and Corollary 2.4, Eq. (2.3)](https://arxiv.org/pdf/2002.08717#page=6) treat measures on $y\ge x$ and an extremal coupling. The mass crossing a cut in any such transport is the difference of the two cumulative distributions. [Chen, Lin and Wang, manuscript §3](https://arxiv.org/pdf/2104.07718#page=7) apply this theory to ordered risks. Our transport is energy weighted, from tag to commitment. The per-receiver jump and power budgets add information about individual trial totals.
* [Banks, Glinnan and Komarova, preprint, Proposition 1](https://arxiv.org/pdf/2512.07709#page=10) obtain endpoint solutions for a grouped linear-fractional problem. They group the outcome itself. Here the grouped variable is when a response started. The useful endpoint, rearrangement and convex-order arguments are standard. See also the closest internal [rate-constrained bound](afterthemark.md) and [lag moment](lagarea.md). The searches covered grouped identification, optical timing, cut flows and partition design. The accessible articles and indexed results cannot establish novelty.

## Before the test

The comparison is to one fully absorbed narrowband excitation in equal-energy segments, or an ordinary receiver able to keep taking energy after the first response. One arm records final heat from launches marked by a randomly selected internal boundary, with zeros for later tags. A second arm stops there and records heat committed by that point. Divide by all scheduled launches. The primary calculation may use no assumed tag law. Use 8 equal bins, a half-unit jump floor, unit rate cap, 4 million independent pulses per arm, upper-tail error .005 and total bias allowance .001 on the **sum** of boundary differences. Require a certified variance below .10. A null result only excludes high variation for the stated receiver class. Use forecast comparisons with a detector that keeps accepting after the mark. Keep late and ambiguous responses.

Simulate unequal and equal bins and discrete linear relaxations. Independently integrate the proposed extremizers, refining the time grid separately. Try to break the stronger bounds with an unresolved distribution of marks, a release after the mark in a burst and unequal partitions. Hold out a .35 minimum at rate .8. Seed 91005. Tolerance $10^{-8}$ for discrete optimality and deterministic integrals, Monte Carlo with separate errors. No additional significance tests.

## Search log

~~~text
bounded rate detector response conditional mean absorbed energy photon time intervals grouped current status data maximum variance late energy
partial identification grouped data conditional means variance within groups bounded support quantile bins sharp bounds
convex order martingale coupling equal marginal finite partition cut no transport barrier theorem one dimensional potentials
optimal scalar quantization uniform partition equal cells convex cost error Jensen grouped data
optimal stopping causal transport nonnegative mass across time windows conditional energy rate limit tags sharp bounds covariance equal bin averages
"directional" optimal transport positive lower bound joint distribution separated support Nutz Wang equation directional couplings
site:arxiv.org directional optimal transport across barrier crossing marginal gap Nutz Wang forward extension
maximal variance fixed mean random upper bound support quantile selection optimal threshold bathtub principle Jensen bound Edmundson Madansky random interval endpoints
directional optimal transport monotone constraints cdf gap Chen Lin Wang risk aggregation ordered risks section
~~~

## Exploratory extension after the original calculation

The first timing calculation in [91D](lagarea.md) fails if stored material can be released suddenly. The original rate-constrained simulations in 91E are complete. For the new check, remove that instantaneous rate limit, keep the available cumulative energy cap at each time after the tag and test whether a buffer can attain the coarser endpoint bound even when every earlier mean is given. Check all prefixes by integration within each cell, include a shutter before the intended release and compare the rate that would be required with the original cap. The original decision and trial counts are unchanged.

The bounded interval variance step is [Bhatia and Davis, The American Mathematical Monthly 107 (2000), pp. 353–357, main inequality](https://doi.org/10.1080/00029890.2000.12005203), also [this direct proof](https://www.fixedpoint.jp/2018/10/10/a-proof-of-the-bhatia-davis-inequality.html). Their support interval has no energy measured across its upper end. The [inventory screen in 90Q](unannounced-protocol.md) treats interval budgets and the [network calculus literature](https://leboudec.github.io/netcal/) treats service and arrival bounds. One upper limit on cumulative stock after first response need not bound every short increment. I checked the indexed statement of the variance result and open resources, without a comprehensive full-text citation index. No priority claim.

~~~text
Bhatia Davis variance inequality bounded random variable mean maximum minimum eq proof support exceedances
network calculus token bucket burst arrival curve deterministic upper bound cumulative first arrival delay backlog source Le Boudec theorem 1
photon detector causal energy conservation cumulative energy cap calorimeter finite gate variance photon trigger pileup time of absorption TES
variance inequality with support violation tail first absolute moment excess Bhatia Davis tail calibration bound
"Bhatia" "Davis" a better bound on the variance 2000 Theorem 1 equality arxiv bound variance Eq
site:arxiv.org excess variance bounds variables support Bhatia Davis inequality mean Sharma
~~~

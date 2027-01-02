# 91C · What does a measured limit on late heat buy?

2 January 2027 UTC · [Source cb8a20ac](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cb8a20ac052fc96476e26b5c74446aafb384b997) · [Plan](../RESEARCH_PLAN.md)

## Claim

Hold [91B](afterthemark.md)'s rate, minimum jump, uniform tag, unit available at the mark and exact mean curve. Add a measured cap on **mean** energy collected after the mark. Find the largest possible terminal spread with those data. Test whether a single process attains all terminal convex objectives. Compare with the shorter mean absolute deviation bound.

## Literature screen

* [Van Eekelen, dissertation, Theorem 2.1, p. 32 of PDF](https://pure.uvt.nl/ws/portalfiles/portal/83993579/Thesis_Wouter_van_Eekelen.pdf#page=32), citing Ben-Tal and Hochman [19], reviews the three-point optimizer for bounded support, mean and mean absolute deviation. I used indexed excerpts for this theorem. It applies to freely chosen endpoint distributions. The optical rate and intermediate means restrict realizability.
* [Gushchin and Borzykh, Modern Stochastics 4, 285–314, Theorem 5](https://doi.org/10.15559/17-VMSTA88) give the [integrated quantile characterization of convex order](https://arxiv.org/pdf/1801.00977#page=10). The order comparison and the combination of pointwise upper bounds are standard. [91B](afterthemark.md) is the unrestricted rate envelope. The remaining question is exact attainability with a measured average of late energy, by one history independent of the shutter. Targeted searches in risk, robustness and partial option pricing are not priority evidence.

## Fixed test

Use two explicit models, the single photon with no further transfer and a receiver that is allowed to fill after the first tag. Solve restricted time-cell flow programs independently of the proposed curve for selected groups of records. Refine the mesh, compare analytic moments and simulate both late and final energy. Include zero, intermediate, inactive and excessive caps, plus a hidden allocation whose post-tag measurement is delayed. Hold out a .35 floor with .8 rate. Tolerance $10^{-8}$ on discrete constraints and quadrature, seed 91003.

For the primary condition $a=.5,\gamma=1$, test whether a terminal variance below .10 can be certified with 20000 independent tagged shots. The only new input is a calibrated post-tag mean with .005 adverse systematic allowance, one-sided risk .005. Keep full-exposure misses. The rate, positivity, common prefix and mean curve are explicit ideal premises. Failure to certify an upper bound is inconclusive.

## Search log

~~~text
bounded random variable maximum variance known mean absolute deviation convex extremum Ben Tal Hochman distribution known tails expected shortfall quantile constrained convex order
site:arxiv.org bounds expectation convex functions mean absolute deviation extremal three points distribution Ben Tal Hochman
site:arxiv.org lattice convex order least upper bound greatest lower bound integrated quantile functions subdistribution integrated joint tails quantile envelopes
site:arxiv.org no arbitrage sharp call price bound given straddle fixed strike convex order martingale optimal transport intermediate option prices
site:arxiv.org "Ben-Tal" "Hochman" "Theorem" three point distribution mean absolute deviation inventory queue expected convex
mean absolute deviation tightest upper bound convex expectation 3 point distribution Ben Tal Hochman theorem van Eekelen Madansky arxiv "MAD"
~~~

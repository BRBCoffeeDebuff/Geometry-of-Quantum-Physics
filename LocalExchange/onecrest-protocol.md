# 75I · Can every pair of stops look right while the whole motion is impossible?

1 January 2027 UTC · [Source 7bd90540](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7bd90540d259a372199141609759048967c71c75) · [Plan](../RESEARCH_PLAN.md)

## Screen and distinction

Check [75H](orderedarc.md) across three or more stops. Seek a witness using only the signed $X$ mean on each stop. Find the exact smallest fraction outside the directed half-turn model if the other histories are still on the same semicircle. The individual sign of a projective outcome is never identified with the underlying mean.

* [Buchheim and Hügging](https://doi.org/10.1016/j.disopt.2023.100776), Discrete Optimization 48 (2023), 100776, [author summary](https://optimization-online.org/2022/03/8811/), study convex hulls of binary sequences with a bound on the number of switches. Two switches with both end bits fixed to zero give exactly the interval indicators including the empty case. See also [The Combinatorics of Interval Vector Polytopes](https://doi.org/10.37236/2997). Public summaries for these works, no theorem numbering verified. Treat the underlying polytope and its variation test as prior.
* [Łochowski, Thm. 2.1](https://arxiv.org/pdf/1106.3199#page=8), [journal version](https://doi.org/10.1112/S1461157016000127), gives variation bounds for uniform approximation. [Abramsky, Barbosa and Mansfield, Thm. 1](https://arxiv.org/pdf/1705.07918#page=3), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.119.050504), relate a minimum exceptional fraction to normalized inequality violations in a different measurement scenario. No contextuality claim here.
* Searches included order-constrained regression, interval and switching polytopes, contamination and subsequent work. Selected texts and index results only. The target is the optical translation, compatibility across separate stops and a sharp count of exceptional trajectories for the restricted readout. No priority claim.

## Test

Fix the real arc, input, orientation, distribution independent of measurement choice and instantaneous projection law of 75H. Include zero-speed segments. Check the three stops with arm populations $4/13,1/2,9/13$ and signed $X$ means $12/13,2/3,12/13$. Test all pairs including both analyzer axes by explicit distributions. For the whole program use the single registered score $Y_1-Y_2+Y_3$ with $Y$ the signed $X$ mean. Derive the bound first. Look for a violation that needs more than three stops and try breaking the sign or the input restriction.

Compare constructive decomposition and independent linear optimization over all binary histories to $10^{-8}$. Check random and adversarial sequences, sampling and calibration separately. Use 8,192 independent launches per stop at the three registered stops, .005 absolute error on each success probability, one-sided level .001, seed 75009 and 20,000 synthetic experiments. Count misses as zero successes, keep flags and times. Any subset selected after seeing the data needs simultaneous uncertainty control.

## Search log

~~~text
isotonic regression arbitrary nonconvex separable losses dynamic programming interval stationary points monotone constraints polynomial time algorithm
nonconvex isotonic regression circle data projection monotonic order phase angles circular isotonic regression least squares chord distance
"isotonic regression" "circular" simple order restricted inference weighted mean consecutive blocks angles least squares Rueda optimal
moment cone partial marginals monotone sequences stochastic order pairwise consistency fails multi marginal support half circle angular moments
phase unwrapping ordered means monotonic circular regression antitonic ordered unit vector phase angles measurement classical stochastic clock
convex hull monotone paths on semicircle dynamic programming block mean support function generalized isotonic median regression arbitrary costs 2026
"circular isotonic regression" circular means block Rueda Fernandez Peddada 2009 method proof constrained angular data theory
"circular isotonic regression" efficient algorithm implementation order restricted inference circular means blocks 2025 2026
"order restricted inference" circular variables cosine discrepancy Rueda solutions 2009 Peddada order pdf
"circular isotonic regression" simple order convex loss criterion unit vectors half circle non convex angles PAVA restrictions arxiv 2025
stochastic monotone functions partial expectations convexification moment problem all pairs suffice missing joint distribution first order partial marginal support
"convex hull" "interval vectors" 0 1 consecutive ones polytope total variation inequalities root polytope
"interval vector polytope" "facets" consecutive ones adjacent difference partial sums minimal inequalities arxiv
"convex hull" "unimodal" sequences mixtures total variation probability coverage function random interval alternating sums theorem interval polytope
stochastic geometry coverage functions random intervals necessary sufficient conditions positive variation random set interval selection
"complete interval vector polytope" "root polytope" facets inequalities alternating sum 2025
arxiv mixtures of ordered threshold response functions nonparametric item response random intervals coverage function
minimum total variation probability of hitting one interval atomic decomposition increase count unimodal function superlevel sets theorem
"root polytope" type A positive roots facets subsets 0 n+1 alternating Gelfand Graev Postnikov 1997 arxiv
"convex hull" binary sequences bounded variation polytope two switches bounded variation 1d control optimal Buchheim Mehlitz
"one block" "consecutive ones" polytope unit commitment start up minimum up-time convex hull interval vector inequalities
"bounded variation" "switching" binary switches convex hull switching constraints alternating inequality 2023 integer control
convex hull one interval graph non stationary treatment switching polytopes alternating sum bounded switches at most two Buchheim
quantify violation mixture minimum fraction contextual fraction linear programming normalized inequalities Abramsky 2017 witness noncontextual weight arbitrary remainder
minimum contamination distance interval sequences envelope bounded variation tubes truncated variation intervals minimal variation Lochowski Miłos
"truncated variation" optimal uniform approximation bounded variation inequality argmin theorem pdf
"interval" bounded variation contamination convex combination arbitrary histories violation positive variation minimum fraction subpolytope
"polytope of binary sequences" "alternating"  Buchheim Hügging 2023 theorem pdf alternating inequalities 2025
site:arxiv.org "Buchheim" "alternating" bounded variation switches polytope binary number sequences theorem
site:arxiv.org "truncated variation" "minimal" approximation uniform norms cadlag functions Lochowski theorem
~~~

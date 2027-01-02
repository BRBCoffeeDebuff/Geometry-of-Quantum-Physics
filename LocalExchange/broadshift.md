# 85T · How much darkness can a broad shift fake?

[Index](README.md) · [Prior work and test design](broadshift-protocol.md) · [Program](broadshift.py) · [Data](broadshift-data.csv) · [Intervals](broadshift-intervals.csv) · [Grid checks](broadshift-trials.csv) · [Replay](README.md#replay)

A continuous spread can imitate a ladder by crowding near the integers. How well can it do if we independently know how high the density can get and how large the average shift can be?

With mean at most **four** and density at most **.25 per unit**, at least **15.59%** of trials must go to the dark output in the calibrated full-turn experiment. This conservative number has an integer-arithmetic check. The sharp numerical estimate is 15.5969%. The earlier [broad imitation](whenturn.md) gives 50%, so testing only that example would greatly overstate what we can exclude.

![A periodic loss curve and the occupied intervals of the optimal continuous fit. Increasing the density cap permits lower dark rates.](broadshift.png)

To hide well, pile as much probability as allowed near whole numbers. Distant whole numbers use more of the budget. The best compromise fills **eleven intervals**, broad near zero and narrower farther out. The [explicit interval table](broadshift-intervals.csv) gives their masses. A high-resolution histogram alone cannot certify the assumed density cap. Narrow peaks can sit inside its bins.

## The optimum

Take $g(x)=\sin^2(\pi x)$, the dark probability at nonnegative shift $x$. Minimize $d=\int gf$ with $0\le f\le D$, $\int f=1$, $\int xf\le\mu$. Here $D>0$ and all integrals are on the positive half-line. The smallest possible mean is $1/(2D)$ by packing from zero at height $D$. At equality only that packing is feasible up to null sets. For any penalty $\lambda>0$ and any threshold $t$,

$$
 d\ \ge\ t-\lambda\mu-D\int_0^\infty [t-g(x)-\lambda x]_+\,dx .
$$

Indeed replace the mean by its upper bound after adding the penalty, then charge the full density only where the bracket is positive. Equality holds when the filled region $g(x)+\lambda x<t$ has length $1/D$ and its uniform law has mean $\mu$. This is a [standard constrained density argument](broadshift-protocol.md).

For fixed positive penalty the sublevel length is continuous in threshold since levels have measure zero, strictly increasing above zero by continuity and unbounded range, and grows without bound. Choose the unique threshold for length $1/D$. It varies continuously with positive penalty by bracketing and dominated convergence on bounded sublevels. So does the resulting mean. The mean is nonincreasing with penalty by adding the two minimizing inequalities for different penalties. At $\lambda\ge\pi$ the cost is increasing and the minimum mean is attained. As $\lambda$ decreases to zero, the threshold tends to zero since any fixed positive threshold would admit unbounded total length in the limit. The occupied length in any fixed bounded interval then vanishes since $g$ is positive almost everywhere. The mean tends to infinity. Thus every feasible finite mean has a solution and the displayed lower bound is sharp. There is no need for a cutoff assumption on the source.

Dropping the density cap allows arbitrarily narrow bands near zero. Dropping the mean constraint allows packing $n$ intervals of width $1/(nD)$ around successive positive integers at height $D$. Their dark rate tends to zero. These are counterexamples to either single restriction giving a positive universal floor.

## Numbers and independent check

| Mean budget | Density cap | Minimum dark rate | Intervals |
|---:|---:|---:|---:|
| 4 | .25 | .155969 | 11 |
| 4 | .5 | .042887 | 11 |
| 4 | 1 | .010967 | 11 |
| 4 | 2 | .002756 | 11 |
| .25 | 2 | .500000 | 1 |
| .25 | 4 | .110136 | 2 |
| .25 | 10 | .015518 | 2 |

The [script](broadshift.py) uses the extrema of the penalized sine squared to bracket all edges. It integrates each interval exactly up to rounding using $x/2-\sin(2\pi x)/(4\pi)$. The [independent grid test](broadshift-trials.csv) optimizes cell masses by linear programming with exact cell averages, using 32, 128 and 512 cells per unit. The finest grid differs by less than .000008 in all cases. The deliberately infeasible mean .25 with cap 1 is rejected. For the primary case the earlier broad fit does meet the cap since its density is at most $.521(1+2\sum |c_k|)/4<.25$.

**Check the primary floor without SciPy.** Run **python3 -B -S LocalExchange/broadshift.py --check**. Set $t=.701$, $\lambda=.0684$. The positive part vanishes after 11. Interpolate $g$ at spacing $h=1/512$. The uniform interpolation error is at most $10 h^2/4$ since $|g''|\le2\pi^2<20$. On each cell the positive part of an affine function is convex, so the trapezoid bounds that integral from above. Increase the integral bound by $11(10 h^2/4)$. The code uses rational lower bounds for the endpoint values of $g$ via distance to the nearest integer, Machin's identity and alternating Taylor bounds, with rounding toward zero before subtraction. This proves $d\ge.15594256$ rounded down and verifies the weaker .1559 threshold by exact comparison.

## Experimental meaning

Use one balanced, referenced probe with a full turn of phase per calibrated shift unit as in [85S](whenturn.md). A continuous competitor needs an **independent physical reason** for the cap, for example a specified dose drawn from an independently controlled uniform interval of width four added to a separate nonnegative shift. Such a convolution has density at most .25. Applying extra noise to the integer source itself would also erase its ideal return, so this example describes a rival source law. Establish the mean budget independently. Neither restriction follows from continuity.

One primary test with 2,000 independent trials uses dark fraction .078 as a threshold. Require at most .002 turn error and .014 other absolute probability bias including drift, readout and losses. For mean at most four, the phase-rate contribution is at most $4\pi(.002)$, so total bias is below .04. Count missing answers on the side adverse to a claimed rejection. Under those fixed calibration bounds, a result below threshold rejects the bounded-density family with one-sided error at most $\exp[-4000(.1559-.04-.078)^2]<.0033$. A result above threshold rejects a perfectly integer shift with the same mean budget and error at most $\exp[-4000(.078-.04)^2]<.0032$. Budget uncertainty in calibration separately. The other six rows are sensitivity calculations. No laboratory data were used.

This result turns one assumption about broadening into a measurable bound. It leaves narrow continuous spectra, disconnected sources and the physical origin of a step open. A calibrated classical phase shift and a quantum shift diagonal in the measured basis predict identical pointer statistics.

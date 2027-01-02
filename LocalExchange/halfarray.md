# 77H · For a single unit, half the cells are enough

[Index](README.md) · [Prior work and test design](halfarray-protocol.md) · [Program](halfarray.py) · [Data](halfarray-data.csv) · [Optimization](halfarray-checks.csv) · [Grids](halfarray-grids.csv) · [Sampling](halfarray-sampling.csv) · [Trials](halfarray-trials.csv) · [Replay](README.md#replay)

**If you know there is one unit in all, choose half the cells.** For an odd number choose either of the two nearest sizes. Pick the group uniformly at random after deposition. This maximizes the smallest average signal you can guarantee when no location holds more than 75% of the total.

In [77G](randomgroup.md) a fixed half could miss a diffuse total of **two**. Now a total of **one** prevents that error. We can also simplify the score. If the group receives fraction $y$, use $4y(1-y)$. It is zero when the whole action is together and one for an even division between the group and its complement.

![Four or five cells maximize both guaranteed scores out of nine. A split over two sites is hardest for the quadratic score while the sine score is smallest when one quarter spreads over all the others.](halfarray.png)

In a nine-cell array, whenever no cell exceeds 75%, the mean guaranteed over the random choice is **5/12** with the quadratic score. The hardest case puts 75% in one place and 25% in another. With the periodic score from the previous test the sharp guarantee is about .18012. Its hardest case divides the 25% equally across the remaining eight sites. The guarantee concerns an average over the random choice. One group on one launch need not reveal the split.

## Design and exact bound

Let $m\ge2$ nonnegative shares $q_i$ sum to one. Fix $0<\delta\le1/4$ and call a vector capped if $\max_i q_i\le1-\delta$. Choose an arbitrary law on subsets independently of this vector. Write $y$ for the sum in the chosen subset. Among all laws, maximize the infimum of the conditional mean score over capped vectors. For both scores below a uniform subset of size $k=\lfloor m/2\rfloor$ is optimal.

### Quadratic score

For a uniform $k$-set, $y(1-y)$ sums $q_i q_j$ over ordered pairs with $i$ inside and $j$ outside. Each such pair is separated in this order with probability $k(m-k)/[m(m-1)]$. Thus
$$
 \mathbb E\,4y(1-y)=\frac{4k(m-k)}{m(m-1)}(1-\sum_i q_i^2).
$$
The maximum squared norm of a capped probability vector is $(1-\delta)^2+\delta^2$, by moving mass to the larger entry until it reaches the cap or the smaller is exhausted. Therefore the sharp guaranteed mean is
$$
 Q_k=\frac{8\delta(1-\delta)k(m-k)}{m(m-1)}.
$$
For any competing law average over a uniformly placed pair of weights $1-\delta,\delta$. Every fixed group of size $j$ gets average $Q_j$. The smallest mean for a single admissible vector cannot exceed this mixture average, at most $Q_k$. This proves optimality. The argument is the usual [sampling identity](halfarray-protocol.md) and an extremal pair. It gives no individual hidden site labels.

### Periodic score

Put $h(y)=\sin^2(\pi y)$. For a uniform group of the optimal size, the sharp lower bound is
$$
 S_k=\frac{k}{m}h\!\left(\frac{\delta(m-k)}{m-1}\right)
 +\frac{m-k}{m}h\!\left(\frac{\delta k}{m-1}\right).
$$
Placing $1-\delta$ uniformly at one site and distributing $\delta$ evenly over the others gives $S_j$ against each fixed group of size $j$. To see that $S_j$ is largest at a middle size, put $d=\pi\delta m/(m-1)\le\pi/2$ and $r=|1-2j/m|$. Then
$$
 1-2S_j=\cos d\cos(dr)+r\sin d\sin(dr).
$$
The derivative in $r$ is $(\sin d-d\cos d)\sin(dr)+rd\sin d\cos(dr)\ge0$. The same mixture argument proves the upper bound.

For the lower bound, first suppose a site holds at least half. The other shares sum to $t\in[\delta,1/2]$. Count the side of the cut **without** that site, since $h(y)=h(1-y)$. Shrinking the remaining shares by $\delta/t$ can only reduce this score because $h$ increases up to one half. Then every relevant sum lies in $[0,\delta]$, where $h$ is convex. Conditional on which side contains the large site, Jensen's inequality gives the two terms of $S_k$. Equality holds for the displayed equal remainder.

If all sites hold at most half, use $\sin(\pi y)\ge\pi y(1-y)$ on $[0,1]$. By reflection it suffices to use $\sin x\ge x-x^3/6$ up to $\pi/2$. The quadratic identity and $\sum q_i^2\le1/2$ give
$$
 \mathbb E h(y)\ge\pi^2(\mathbb E[y(1-y)])^2
 \ge\pi^2\left[\frac{k(m-k)}{2m(m-1)}\right]^2 .
$$
This covers $S_k$ as follows. Its largest value at fixed $m$ is at $\delta=1/4$ by monotonicity. There $S_k\le\pi^2 k(m-k)/[16(m-1)^2]$ by $\sin x\le x$, sufficient for even $m$. For odd $m\ge5$ both sine arguments lie in $[\pi/8,\pi/2]$, so multiply the last upper bound by $(\sin(\pi/8)/(\pi/8))^2<24/25\le1-1/m^2$, which suffices. For $m=3$, $\pi^2/36>.26430>S_1$ at $\delta=1/4$. This completes the optimization. No optimality over all possible score functions is claimed.

## Return to the original sweep

Treat the center and the two detector amounts at the turn as three sites. The [70/30 model's certified subset](../PhaseRouting/FollowUp/certified.csv) has both detector fractions between .20 and .75, so the center is at most .60. Its probability is at least $3853/8192$ at $T=32$ and one at $T=8$. A uniformly chosen **one** of the three locations therefore has mean quadratic score at least $3853/16384=.235168\ldots$ at 32 and .5 at 8. All other contributions are nonnegative. This reuses the earlier enclosure without assigning the hidden winner.

Conversely, the center and just **one** detector could share the signal, producing a large score. This cannot certify joint deposits at both detectors. A center-only failure and complete transfer to the wrong port both score zero. The next test must isolate the specific pair.

## Calibration, falsification and replay

The [registered example](halfarray-protocol.md) uses nine sites and a random four-set. Calibrate the conserved total independently for every launch, include losses and residual storage, and verify the group cannot influence the stored amounts. The whole-site model gives zero. If at least 20% of launches are capped, the mean is at least $1/12$. Require joint .001 calibration risk and absolute mean error at most .003 including missing readings counted as maximal. For example the quadratic score is 4-Lipschitz on the unit interval. Keep every launch. For 4,000 independent launches reject the whole-site prediction above mean .03238485 using the [unrounded cut](halfarray-trials.csv). The one-sided sampling risk is .001. The worst miss bound is below $1.1\times10^{-8}$. The simulations use optional independent uniform rounding to binary scores. A measurement that changes the allocation can make the result meaningless by placing all the action evenly inside the selected group.

A lossless ideal single quantum measured sharply at one site gives zero. So does an ordinary classical packet routed whole. A wave with the specified fractions gives the stated mean under linear analog readout. None of this identifies a fundamental action scale. No normalization by a detected subtotal is allowed in the one-unit inference.

Run **python3 LocalExchange/halfarray.py**, [environment](README.md#replay), seed 77008. The [linear programs](halfarray-checks.csv) optimize over all masks on two to ten sites against the finite worst families. [Grids](halfarray-grids.csv) enumerate sorted share vectors through denominator 48, which can miss the equal remainder if the denominator does not fit. [Independent draws](halfarray-sampling.csv) check the subset averages up to 262,144 samples. [Size scan](halfarray-data.csv) and 50,000 simulated campaigns are diagnostics. All claims about data here concern calculations.

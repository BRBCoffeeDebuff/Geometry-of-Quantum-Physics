# 67W · A regular polygon prices partial records

[Index](README.md) · [Prior work and test design](heatchord-protocol.md) · [Program](heatchord.py) · [Data](heatchord-data.csv) · [Checks](heatchord-check.csv) · [Trials](heatchord-trials.csv) · [Replay](README.md#replay)

**A hot receiver can tell us something even when it misses one of the twelve payments.** In [67V](twolamps.md) we counted only complete runs. Giving some credit to eleven deposits cuts the sufficient sample from **99,556 to 52,882 blocks** at the same error targets using the same exponential method. This is a factor of 1.88. We missed the registered factor of two. We are also still counting unusual events.

![Partial heat and the sample costs of several ways to score it](heatchord.png)

## How to read the record

Keep the eight equiprobable phase choices, twelve launches, two heat lower bounds $H_A,H_B$, one available unit per lamp and the .95 absorption model of 67V. The certified launch ceiling is $A=1.002$ and the lower heat from a successful photon is $h=.998$. A failed audit earns zero. For the others use
$$
 W=\left(\frac{\max(H_A,H_B)-1}{A}-z\right)_+ .
$$
At $z=9.75$ a block with eleven absorptions in the same receiver earns at least .208 and twelve earn at least 1.20. Ten earn no guaranteed credit. Using the registered [table](heatchord-data.csv), reject the funded wave class if the average of 52,882 blocks exceeds .000795771245, taking the unrounded cutoff from the table. Both the risk and power statements assume valid calibration, including storage, losses, source occupancy and thermal recovery. Treat any additional measurement errors separately.

## Why a regular polygon gives a bound

On one launch, a committed wave has $m$ possible fractions at the first port
$$
 q_j=(1+V\cos(2\pi j/m+\phi))/2,\qquad 0\le V\le1.
$$
Sort them from largest to smallest. The sum of the first $k$ cannot exceed
$$
 L_k=\tfrac12\left(k+\frac{\sin(k\pi/m)}{\sin(\pi/m)}\right),\qquad L_0=0.
$$
**Picture.** Draw the vertices of a regular polygon and ask for the $k$ greatest projections on an axis. They are consecutive, up to ties. Their sum along the axis is at most the length of their vector sum. The geometric series gives the sine ratio. Each bound is attained by pointing along the sum with full visibility.

The increments $b_k=L_k-L_{k-1}$ decrease from one to zero. Their sum equals the sum of the $q_j$. Thus uniform sampling of the $b_k$ dominates uniform sampling of the $q_j$ for **every convex function**. For a positive excess over any level this follows by maximizing the top-$k$ sum minus $k$ times that level, including $k=0$. Piecewise linear interpolation gives the general case. This is [established majorization](heatchord-protocol.md) applied to the regular polygon. The $b_k$ are a comparison distribution. For $m>2$, maximizing the first entry points at a vertex, whereas maximizing the first two points between vertices. One direction cannot attain them all.

## Why it still works with memory

Let $S$ be the sum of the first-port fractions over $n$ launches. On a passed audit, after subtracting the starting reserve and scaling, the largest local withdrawal is at most $\max(S,n-S)$. On an empty pulse one may assign fractions one half. For $u>0$ the function
$$
 f(x)=\exp\big(u[\max(x,n-x)-z]_+\big)
$$
is convex. Conditional on past choices and the current wave, replace the last fraction by an independent draw from the $b_k$ for an upper bound. Averaging a translate of $f$ preserves convexity, so repeat backwards. Writing $S_*$ for a sum of $n$ such independent draws gives a conditional bound $\mathbb E\exp(uW)\le\mathbb E f(S_*)$ even for adaptive sources. A failed audit contributes one to the exponential, so does not require conditioning. This argument cannot be applied directly to a discontinuous indicator of a full run.

## Comparison with the photon calculation

Over independent photon launches the two lamp counts are **jointly multinomial**, with per-launch categories .475 at either lamp and .05 missed. Each marginal is binomial. For $z\ge6$ at most one lamp can earn positive credit in the twelve single-photon gates. For each $k$ with positive credit the corresponding lower comparison has value $[(hk-1)/A-z]_+$ with probability
$$
 2(.998)^{12}\binom{12}{k}(.475)^k(.525)^{12-k}.
$$
The rest receives zero, including all blocks with a vacuum or pair. No observation is discarded.

For each analytical candidate set $X$ to the wave comparison score from $S_*$ and $Y$ to this photon lower score. Given a cutoff $c$ between the means, the upper risks on $B$ blocks at positive tilts $u,v$ are
$$
 [\mathbb E e^{u(X-c)}]^B,\qquad [\mathbb E e^{-v(Y-c)}]^B.
$$
Optimize each tilt by setting the tilted mean to the cutoff. The wave risk decreases and the photon miss increases with the cutoff. Equalize their required block counts at target risks .001 and .05, then round the larger count up. Apply the identical method to a Bernoulli upper bound from [67V](twolamps.md) and its photon lower probability. The earlier 500,000 blocks gave substantially stricter risk bounds. Using that as the baseline would overstate the gain.

| Phases | Complete runs | Best registered score with partial credit |
|---|---:|---:|
| 4 | 575,634 | No separation on this grid |
| 6 | 109,639 | 102,223 |
| 8 | 99,556 | 52,882 |

These are sufficient sizes under the chosen method. At eight phases the analytical score means are .000506930 and .001021050. The optimized tilts are .821299 and .545636. The estimated risk bounds from the formulas are .00099995 and .04999891. There is almost no rounding or extra calibration margin. All 20 threshold choices per phase count were made and evaluated on mathematical distributions before simulation. Only the eight-phase selected design is primary. Additional tests on real data would require their own error allocation.

[Independent checks](heatchord-check.csv) enumerate all subsets, refine a rotated polygon grid and compare four-step convolution with direct enumeration. [Simulation](heatchord-trials.csv), seed 67023, 500,000 blocks per comparison, gave photon mean .001029 ± .000032, and .000529 ± .000024 for the comparison distribution. Fixed aligned and halfway waves gave .000379 and .000357. A source shifting between these orientations using previous results gave .000379. A leaked choice gave 2.25. The gap between the envelope and one simulated wave is no proof of an improvement.

**Decision.** Keep the geometry for computing a common bound. It uses familiar projections and no new physics. It still overestimates the range of outcomes available from any one input. Can we price the best adaptive direction at each step instead?

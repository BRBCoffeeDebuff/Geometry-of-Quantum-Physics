# 91C · The price of heat arriving late

[Index](README.md) · [Prior work and test design](latebudget-protocol.md) · [Program](latebudget.py) · [Data](latebudget-data.csv) · [Meshes](latebudget-mesh.csv) · [Means](latebudget-curves.csv) · [Power](latebudget-power.csv) · [Replay](README.md#replay)

**Measure how much more heat enters after the lamp has signaled.** Suppose every mark is worth at least half a unit immediately, at most one, and the load can continue taking the incoming light. Without the extra measurement, the largest final variance compatible with the mean curve is .35808. If mean late uptake is at most .04, that variance falls to .05917.

For practical use a one-line calculation gives .060. The exact calculation helps explain the worst case. To make the deposits as different as possible, give the extra energy to the earliest marks.

![Variance limits at three settings and the initial-jump probability that attains the rate-dependent bound](latebudget.png)

## The simple bound

Keep [91B's physical assumptions](afterthemark.md). The first tag occurs at uniform cumulative input $T$. The measured energy at a stop $x$ averages $x$. Let $J\in[a,1]$ be the irreversible jump at the tag and $G$ the subsequent energy entering the same load by the full stop. The continued rate lies in $[0,\gamma]$. Final payment $Y=J+G$ has mean one. Suppose $\mathbb E G\le D$. Then
$$
 \boxed{\operatorname{Var}Y\le(1-a+\gamma)D.}
$$
Both mean positive and mean negative departures from one equal each other and are at most $D$. The positive departures are bounded by $\gamma$ and negative departures in magnitude by $1-a$. Multiply each by its maximum to bound its square. This is the bounded mean absolute deviation argument in the [screen](latebudget-protocol.md). It needs only the terminal mean, jump and increment bounds. For the rest of the result the full mean curve matters.

## Sharp answer with all prefix means fixed

Assume $a<1$ and $\gamma>0$, otherwise the mean forces fixed unit delivery. Put $k=\gamma/(1-a)$ and
$$
 d(c)=\gamma\int_0^c(1-t)e^{-kt}\,dt .
$$
Choose $c\in[0,1]$ with $d(c)=\min(D,d(1))$. The **largest variance** is
$$
 (1-a)d(c)+\gamma^2\int_0^c(1-t)^2e^{-kt}\,dt .
$$
Here is a single program, committed without knowledge of the shutter, attaining this and the upper bound for every convex cost of the final payment.

* At $T=t\le c$ jump to one with probability $e^{-kt}$ and continue at full allowed rate if so. Otherwise jump to $a$ and stop.
* At later tags jump to one with probability $e^{-kc}$, otherwise to $a$. Both later types stop there.

Through $c$ this is 91B. After $c$, the early continuing fraction is $b_c=\int_0^c e^{-kt}dt$. It supplies rate $\gamma b_c=(1-a)(1-e^{-kc})$. Later new jumps contribute exactly the complement. Thus all prefix means hold. The mean late heat is $d(c)$. The final law has an upper portion $1+\gamma(1-t)$ of probability density $e^{-kt}dt$ for $t\in[0,c]$, some mass at one and mass $d(c)/(1-a)$ at $a$. This yields the variance formula.

### Why this reaches the limit

Rank final outcomes from highest to lowest. In the highest fraction $b$ of the ensemble, total contribution to the mean is bounded in three ways.

1. It cannot exceed the unrestricted upper sum of [91B](afterthemark.md).
2. It cannot exceed $b+D$, since no jump exceeds one and even the entire later budget is only $D$.
3. It cannot exceed $1-a(1-b)$, since everyone else received at least $a$.

The construction reaches the first bound through $b_c$, the second over the atom at one when the cap binds, and the third over the atom at $a$. If the cap is inactive the middle portion vanishes. Thus all upper sums are maximal. This is the [integrated quantile criterion](latebudget-protocol.md). The extrema are for a full-exposure objective. The budget is fixed for that exposure.

## What would have to be measured?

Use a local receiver with a timestamp and two readings of an isolated integrating load, at commitment and after exposure. Count only energy newly transferred after the mark. Measure its mean over **all** 20000 independent trials. Include missed or untrustworthy readings as one, the worst allowed value for $\gamma=1$. The time when a thermal sensor crosses its display threshold may be much later than the energy transfer. Independently calibrate the impulse response, time error, cross talk, recovery, dark heating, multiphoton fraction, available reserve and incident-energy coordinate.

At $a=.5,\gamma=1$ the exact variance guarantee falls below .10 when the mean late uptake is below .0683433. Use the upper limit
$$
 D_+=\bar G+.005+\sqrt{\log(200)/(40000)}.
$$
Claim the guarantee only if $D_+$ is below the exact boundary, at one-sided risk .005 conditional on the physical premises and at most .005 adverse bias. The simple rule uses .066667 instead. The difference between these thresholds is smaller than the proposed systematic budget. Prefer the shorter rule for planning. The exact one is the only registered decision here. At true cap .05 in the maximizing model, 2000 simulated runs gave certification frequency .8775 (standard error .0073). At .06 none passed.

Standard one-photon absorption gives one deposit and zero continued heat after ideal transfer. A classical device that terminates immediately can agree. A negative certificate does not distinguish them. A measurement starting .08 energy units late misses a portion of the intake. For the .12 case at half-unit minimum the simulated detected mean was .1091, a bias larger than the allowance. That timing needs correction or the certificate must be withheld.

Run **python3 -B LocalExchange/latebudget.py** in the [pinned environment](README.md#replay), seed 91003. Separate linear programs allocate jumps and later contributions inside and outside a chosen subset in 192 discrete problems. The exact finite envelopes agree within $10^{-8}$. [Mesh error](latebudget-mesh.csv) is separate. Quadrature checks the prefix means. Direct histories use 200000 draws per case, with standard errors for the variance and mean comparisons.

**Decision.** The simple bound captures most of the useful effect near fixed payment. Resolving heat exactly at a mark is demanding. The next aim is to use records available after the gate closes.

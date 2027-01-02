# 90Q · One past for every stopping point

[Index](README.md) · [Prior work and test design](unannounced-protocol.md) · [Program](unannounced.py) · [Data](unannounced-data.csv) · [Matching](unannounced-matching.csv) · [Stop grids](unannounced-mesh.csv) · [Paths](unannounced-paths.csv) · [Controls](unannounced-controls.csv) · [Power](unannounced-power.csv) · [Replay](README.md#replay)

**A receiver designed for a known pulse length can fail when the pulse ends unexpectedly.** In the [previous calculation](beforetheend.md) each stopping point had its own broadest possible energy distribution. After one capacity of input about 36.79% of the readings were full. After 1.2 capacities about 61.06% were full. In the latter distribution every reading below full is at most 49.32%.

These two distributions need at least **0.30676 extra capacity** if the reported energy can include a later payment from a separate store. If all intermediate stopping points through 1.2 must work too, the requirement rises to **0.50676**. A construction with the latter storage uses only past light. No future boundary information is needed.

![A widening interval with no allowed readings, and the minimum reserve as the stopping grid becomes finer](unannounced.png)

## What is being compared

Use accumulated input $t$ in units of $Q$, the receiving capacity. The announced quantity is the irreversible gain $Y_t\in[0,1]$ of the primary store. Draw a stopping point independently of the device. Up to that point the incoming pulse and the receiver controls are identical. Begin empty and allow a second store of size $B$ to keep unused input. It can release energy instantly in this ideal version. Excess light may pass through. Then
$$
 0\le Y_t-Y_s\le t-s+B,\qquad Y_t\le t .
$$
The upper bound is energy arriving in the interval plus the greatest possible stock at its start. No assumption about the detector's probability law is involved.

If all the laws are known, let $q_t(u)$ be their decreasing quantiles, $0<u<1$, with a common endpoint convention. The same inequalities must hold for $q_t,q_s$ by ordinary stochastic order. Conversely set $Y_t=q_t(U)$ for one uniform variable chosen before the pulse. For a finite grid the battery can save all unused energy up to $B$. A first funding failure would identify an interval from the last full battery, or from the empty start, violating one of those bounds. This proves sufficiency for that grid allowing instantaneous transfers. With $B=0$ the continuous-time version is immediate because the quantile paths are nondecreasing and 1-Lipschitz. Use right-continuous versions or impose the inequalities first on a dense countable grid and extend by continuity. This is [standard coupling and inventory accounting](unannounced-protocol.md).

## The separate optima conflict

For $t\le1$, put $x=-\log u$. The [90P extremal law](beforetheend.md#largest-possible-spread-at-one-specified-endpoint) has $q_t(u)=\min(t,x)$. For $t>1$ let $\ell_t$ be the root in $(0,1)$ of
$$
 \ell_t e^{-\ell_t}=e^{-t}.
$$
The quantile is $x$ when $x<\ell_t$ and 1 otherwise. The largest extra payment required between $s<t$ with $t>1$ is
$$
 B_{s,t}=\max(0,1-\ell_t-(t-s)).
$$
Indeed only newly full ranks can need extra funding. For those with $x<s$ the excess is $1-x-(t-s)$, largest as $x$ approaches $\ell_t$ from above. Those with $x\ge s$ need none. If $s>1$, the relevant ranks have $x<\ell_s$, which still allows approach to $\ell_t$. For $t\le1$ no reserve is needed.

At $s=1,t=1.2$, $\ell_t=0.4932394\ldots$. The interval supplies just 0.2 of a required rise of up to 0.50676. On a uniform grid of $n$ steps from 1 through $T>1$ the last step is limiting since $\ell_t$ decreases. The exact requirement is $(1-\ell_T-(T-1)/n)_+$, tending to $1-\ell_T$. These finite-grid statements prescribe only the listed marginal laws.

### A causal way to fund it

Fix a maximum possible stop $T$. Draw $x=-\log U$. When $x\ge1$, fill normally to capacity. When $x<1$, fill at unit rate until input $x$, then stop filling the primary store. If the input ever reaches
$$
 t_*(x)=x-\log x,
$$
transfer the missing amount $1-x$ at that instant. This gives precisely the prescribed quantile path. Between $x$ and $t_*$ the incoming amount is $-\log x\ge1-x$. Save enough of it in the second store. For $x<\ell_T$ no transfer is due by $T$, so no reserve is needed on that path. The maximum needed is $1-\ell_T$. No earlier payment depends on when the pulse will actually stop.

The hidden store changes the physics of the readout. At $x=0.55$ the report stays at 0.55 until the input reaches about 1.148. Just before the jump, 0.45 is already waiting. If both stores are metered, that energy is counted earlier. The [trace table](unannounced-paths.csv) uses a greedy fill up to the common capacity and allows any surplus to be spilled on completion. The primary deposit is fixed at full capacity after the jump, but the size of the transfer varies with $x$.

### Continuous primary paths cannot reproduce all of these laws

On any closed interval $1<s<t$ the forbidden band $(\ell_s,1)$ has zero probability at every intermediate stop. With probability one a proposed continuous path avoids this open band at every rational time there. It must then avoid the band throughout. Such a path cannot switch between below and full. Yet the full fraction $e^{-\ell_t}$ strictly increases. This rules out **any** continuous primary reading with these exact marginals, even without a speed limit. Finite observations alone cannot enforce that conclusion. A finite rise time populates the band, and a finite collection of stopping points can miss those values.

## A two-stop diagnostic

Use the same launch up to 1. Randomly stop there or at 1.2. Calibrate the maximum additional supply as 0.2 and the auxiliary store bound as 0.05. With reading error at most 0.01 on each good measurement, a reading of at least 0.97 late requires an early reading of at least $0.97-0.02-0.20-0.05=0.70$ on a common history. Estimate the two tail probabilities on separate randomized launches. Do not select a subsample of detected events.

With 2,000 independent attempts per stop and total upward bias at most 0.02, reject that joint account when the late fraction minus the early fraction exceeds
$$
 0.02+\sqrt{\log(200)/2000}=0.07147\ldots .
$$
This uses the two-sample Hoeffding bound with error 0.005, for a combined 0.01 with 90P. Treat missing late records as failures and missing early records as successes. Independently check shutter timing, absorbed energy units, any energy left in other degrees of freedom, recovery, clock and control power, and common preparation. The ideal separate optima give $0.610645-0.496585=0.114060$. [Fixed-sample power](unannounced-power.csv) is 0.99691, or 0.94893 with the specified early shift and 2% missing late positives. These are forecasts for deliberately chosen stress distributions.

A conventional classical energy balance gives the same interval inequality. In a quantum experiment the supply bound must hold on the relevant joint records. An expectation value of the energy in a temporal mode is insufficient. The extremal laws here are optimization targets and have no status as quantum predictions. A failure would first challenge the energy bounds, measured variable or common history. It would not establish a physical influence of the future.

## Replay and decision

Run **python3 -B LocalExchange/unannounced.py** in the [pinned environment](README.md#replay), seed 90017. Independent bipartite matchings of permuted lists on 16 to 256 equal ranks agreed with the quantile requirement for each discrete case to $10^{-8}$. Their finite-rank discrepancies are tabulated separately. Time refinement through 128 intervals checked the analytic reserve and energy conservation with an initially empty battery, including the held-out 1.75 endpoint. A smooth mean law needs zero capacity. A decline in cumulative energy, or an incompatible atom at zero, defeats any reserve. The power estimates use binomial conditioning and 20,000 simulated repetitions.

**Decision.** A common past is a measurable restriction. Delayed funding can reconcile the separate optima only if extra energy storage and a discontinuous report are admitted. Neither is part of an ordinary continuous absorber.

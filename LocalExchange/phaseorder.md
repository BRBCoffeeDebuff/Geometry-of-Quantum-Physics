# 87V · A quarter-turn reveals the order

[Index](README.md) · [Prior work and test design](phaseorder-protocol.md) · [Program](phaseorder.py) · [Data](phaseorder-data.csv) · [Trials](phaseorder-trials.csv) · [Failures](phaseorder-failures.csv) · [Replay](README.md#replay)

**Mix the waves before throwing away their angles.** In the [two launches with identical powers](sameall.md), ports 1 and 2 both read about .16812. Delay one phase by a quarter-turn and use a balanced mixer. The two outputs read .21628 and .11996. Swap the hidden shares, and the mixer readings swap too. The difference switches from **+.09632 to −.09632**. No absolute clock is required.

![Equal powers before mixing and exchanged outputs afterwards. Longer sweeps can misorder branches.](phaseorder.png)

For the stated sweep and $0<T\le4$, the sign gives the correct order of **any** two branches, including two losing ones. This has a simple origin. A branch oscillating at a higher frequency accumulates a larger lag while it waits. The wave leaves the center over an interval, so a proof must bound how different departure times interfere. At longer durations the angle can go too far around the circle.

## Measurement and claim

Keep one central launch, no loss, the link shape of [Note 12](../PhaseRouting/README.md) and known phase offsets. Remove the offsets coherently before mixing. With corrected amplitudes $z_i=U_{i0}$ use

$$
 M_{ij}=\frac{|z_i+i z_j|^2-|z_i-i z_j|^2}{2}
       =2\operatorname{Im}(z_i\bar z_j).
$$

Each term divided by two is a physical output power fraction of a balanced mixer. The theorem is $\operatorname{sign} M_{ij}=\operatorname{sign}(d_j-d_i)$ for $0<T\le4$. The lower frequency wins, and $d_i$ is strictly increasing in $X_i/p_i$. The statement concerns the phase relation between columns within a row. In the full canonical model the rows are parallel up to scalar factors. Summing the mixed powers over rows therefore gives the same result after normalization. Interfere like rows. Unrelated waves do not have this property.

## Proof with the center fully coupled

Set $w(s)=2\sin^2(\pi s)$, $F(s)=\int_0^s w(t)\,dt$, and let $S$ have density $w$ on $[0,1]$. Put $c(s)=U_{00}(s)$, retaining its dependence on the entire star. Direct solution of each forced leaf gives $z_i=-i(.2T/\sqrt m)Z(d_i)$ with

$$
 Z(u)=\mathbb E\left[c(S)e^{-iTu(1-S)}\right].
$$

Within a single run this is **one common curve** sampled at all the branch frequencies. Differentiation below varies the sampling frequency only.

**1. The curve stays away from zero.** The off-diagonal coupling vector has norm $.2w(s)$. Integrating the forced leaves bounds their norm by $.2T F(s)$. Feeding that bound into the center equation, with $A(s)=\int_0^s h_{00}(t)dt$, gives

$$
 |c(s)-e^{-iT A(s)}|\le \tfrac12(.2T F(s))^2 .
$$

As $F(S)$ is uniform, replacing the center in $Z$ costs at most $T^2/150$. For $H=A(S)+u(1-S)$, factoring out its mean phase and using $\cos t\ge1-t^2/2$ gives $|\mathbb E e^{-iTH}|\ge1-T^2\operatorname{Var}(H)/2$. Now $A(s)-s/2$ is even about $1/2$ with range $[-7/32,0]$. It has zero covariance with $S$. The variance of a variable of range length $r$ is at most $r^2/4$. Consequently for $0\le u\le1$,

$$
 |Z(u)|\ge1-\frac{T^2}{150}-\frac{T^2}{2}
 \left[\frac{(7/32)^2}{4}+\frac{1/12-1/(2\pi^2)}4\right]>.73 .
$$

**2. The phase turns in only one direction.** Choose a continuous argument $\beta(u)$. Differentiating $Z$ gives the usual [group-delay expression](phaseorder-protocol.md). Subtract the mean departure time to bound it,

$$
 \left|-\frac{\beta'(u)}{T}-\frac12\right|
 \le\frac{\mathbb E |S-1/2|}{|Z(u)|}
 \le\frac{\sqrt{1/12-1/(2\pi^2)}}{.73}<.25 .
$$

Thus for $d_i<d_j$ their phase difference lies between $T(d_j-d_i)/4$ and $3T(d_j-d_i)/4$. It is positive and less than $3<\pi$. Its sine has the same sign. Equal frequencies sample the same point, so give zero. This is a sufficient window with no assertion of optimality. It does not require the center to remain undepleted.

## Tests, failures and scope

Use one mixer for the chosen pair at the turn. Calibrate signed polarity with a known quarter-turn, input balance, propagation delays, normalization and phase removal independently. Reject an asserted strict ordering if the measured sign is opposite by more than .001 with that hard error budget on $M$. Mark $|M|\le.001$ unresolved. On the 87T pair the simulated margin is over 96 times the budget. One complete trial of each prepared input suffices under the bound. Allocate statistical calibration error jointly over both readings and all additional tested pairs. At a near tie with shares .20 and .200001 the signal is only $8.38\times10^{-7}$. A single mixer consumes the two waves. Testing all pairs needs calibrated splitting, coherent field capture or repeatable preparations, with the associated noise and resource cost.

* In 4,096 numerical preparations inside the window there were zero reversals across 155,648 pair comparisons. These pairs are dependent. With .001 resolution 2,250 preparations had at least one unresolved comparison, and 1,690 had one involving the winner. Omitting phase compensation misordered at least one pair in 3,451 preparations.
* At $T=8$ one binary example had $d_2-d_1=.94447$ and $M_{12}=-.70289$. The [failure file](phaseorder-failures.csv) retains inputs and independent checks. The stronger all-duration claim fails.
* The largest complex amplitude change on step refinement was below $4.2\times10^{-8}$. Separate adaptive integration including the commanded phases differed by less than $2.4\times10^{-9}$ on checked examples. Direct mixer powers and complex products agree to $10^{-12}$. Run **python3 -B LocalExchange/phaseorder.py**, seed 8722.

The same conventional Fourier calculation proves the result for ordinary coherent waves. The geometry explains why a relative angle can be a better ordering variable than intensity. It presupposes the assigned frequencies and a new phase-sensitive observation. It does not select a physical outcome or say how much action a detector records.

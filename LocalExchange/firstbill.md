# 90Z · One mean and a continuum of individual payments

[Index](README.md) · [Prior work and test design](firstbill-protocol.md) · [Program](firstbill.py) · [Data](firstbill-data.csv) · [Means](firstbill-curve.csv) · [Controls](firstbill-control.csv) · [Power](firstbill-power.csv) · [Replay](README.md#replay)

**An average of one pulse per mark can hide almost any amount on an individual mark.** Suppose A fires after the first 30% of a pulse has entered. For a fixed payment, give it 70% in advance. Instead, give it a full spare pulse with probability .7 and nothing otherwise. Let it pay everything on hand as soon as it fires. Now it pays 1.3 or 0.3. The mean is still one. Give the rest of the initial reserve to B. The construction works at every possible crossing.

These two preparations give the same mean energy and the same click probability for every shutter position. Measuring the **spread of starting balances** separates them, even on another set of launches. This comparison removes the assumption in [90Y](readybalance.md) that a credited mark costs one unit.

![Two preparations with coincident mean curves and different individual payments](firstbill.png)

## The physical experiment required by the argument

Measure energy in units of the supplied pulse $E_0$. Prepare one spare unit, divided as $R_A+R_B=1$, each nonnegative. Choose the two local stopping fractions after preparation. A receives an initial segment of a calibrated drive with cumulative energy $x$, B an initial segment of its own drive of energy $1-x$. A dump permits a gap. Each prefix must be physically identical across later stopping choices. Changing the amplitude of an entire pulse generally fails this condition.

An idealized implementation uses a train of equal time bins, sending the left segment forward to A and the right segment in reversed bin order to B through preset delay lines. Divert intervening bins to an isolated dump. Check equal transmission, phases, bin widths and isolation. The finite bin version has a separate resolution error. The continuous proof assumes exact prefixes. The crossing variable measures admitted energy. It is neither elapsed time nor the minimum adjustment in Note 12.

Suppose the mark statistics force a uniform $T$ at A and $1-T$ at B as in [90X](hiddenreversal.md), or take this as a calibration. A mark occurs as soon as that amount enters. Its payment is fixed then, may be any nonnegative amount, and cannot be enlarged with later energy. Later readout is fine. Thus potential payments for full local admission obey
$$
 0\le Y_A\le R_A+T,\qquad 0\le Y_B\le R_B+1-T.
$$
Only one of these is realized on a full split, apart from null ties. There is no transfer between the stores or auxiliary supply before payment. Assume the measured mean uptake by each load at each local stop $x$ is $x$, including zero on a miss. This is a strong experimental input. Nothing yet explains it.

## What the mean curves do imply

Write $R,T,Y$ for one local triple. Then
$$
 m(x)=\mathbb E[Y\,1_{\{T\le x\}}]=x
 \quad\Longrightarrow\quad \mathbb E[Y\mid T]=1
$$
almost surely. Subtract at two endpoints to identify the weighted measure of every interval. At the two full local exposures the potential payments sum to two **in expectation**. Their two upper bounds sum to two on every draw. Nonnegative slack with zero mean vanishes, so
$$
 Y=R+T,\qquad \mathbb E[R\mid T]=1-T .
$$
Each instrument drains all the available energy when it marks. This conclusion uses the reserve budget and both full-exposure calibrations. The inequality alone does not establish that a physical receiver can do so.

The conditional variance identity now gives
$$
 \boxed{\mathbb E[(Y-1)^2]=\mathbb E[R^2]-1/3=\operatorname{Var}(R)-1/12.}
$$
Indeed $Y-1=R-(1-T)$, and the conditional mean of $R$ has second moment $1/3$. Since $R^2\le R$ and $\mathbb E R=1/2$, the attainable range is $[0,1/6]$.

* At the minimum $R=1-T$ almost surely. A uniform marginal reserve suffices, even without separately measuring its coupling to the mark. The same coordinate selects and funds a fixed amount.
* At the maximum $R$ is zero or one, choosing one with probability $1-T$. The full-exposure payment density is $y$ for $0<y<1$ and $2-y$ for $1<y<2$. The other pad has the complementary reserve and the other potential payment is $2-Y$. Mixing the two preparations gives every intermediate spread.

This is a conditional derivation of the fixed amount, given an independently minimized second moment or equivalent calibration. The minimal mean budget alone falls short. The fixed value scales with the input. At carrier $\omega$ its action is $E_0/\omega$.

### Which premise changes the answer?

With the exact matched reserve, allow the **amount** to wait until shutdown even though the mark occurred at $T$. Pay $1\pm(x-T)$ with a fair sign when $x\ge T$. This uses at most $R+x$ and gives the same mean curves, same threshold and same reserve distribution. The full-exposure squared deviation averages $1/3$. This model settles the bill later and preserves the earlier mark. Likewise a surplus reserve of $\delta$ at each pad allows immediate payments $1\pm\delta$ for $0<\delta<1$ with the matched initial balance plus that surplus.

## Standard comparison and statistical test

Prepare one photon with energy $\hbar\omega=E_0$ in a narrow band and equal amplitude magnitudes in the gates. Send fractions $x,y,1-x-y$ of the mode norm squared to A, B and the dump. Ordinary ideal absorption at one port gives sole probabilities $x,y$ and blank probability $1-x-y$, zero doubles and a full deposit for each mark. The two mean curves follow immediately. This assumes a calibrated one-photon state and full energy collection. It needs no spare pulse. Starting balances that are kept available yet isolated from the photonic transfer leave this prediction unchanged.

For a single comparison at full A exposure, test the claim $\mathbb E[(Y-1)^2]\le.02$. Use 2000 independent launches, clip the squared deviation to one and give missing records zero for this upper-tail test. Reject above
$$
 .02+.01+\sqrt{\log(200)/4000}=.066395\ldots .
$$
This is a one-sided .005 test if the net upward error is at most .01. Independently check any moments used to justify the .02 claim, source number and frequency spread, thermal drift, recovery, timing of withdrawal, dark events and extra drive energy. Count actual blank trials under the stated law as zero delivered energy. An efficiency loss can itself produce rejections, so any such probability must be covered in the error budget. The simulated primary forecasts are ideal gate models. At 40% mixing of the variable preparation the nominal power is .5246 (standard error .0050). At 50% all 10000 forecasts rejected. A positive result rejects the proposed small-spread calibration alone.

Run **python3 -B LocalExchange/firstbill.py** in the [pinned environment](README.md#replay), seed 90026. Linear programs over reserve distributions subject to every cumulative payment constraint verify both extremes to $10^{-8}$ on six meshes. The midpoint maximum exceeds $1/6$ by $1/(12n^2)$ for $n$ cells. Continuous random draws separately check both output curves on 400000 trials per preparation, including partial mixtures and delayed payment.

**Decision.** A second moment can supply information missing from the mean. The binary mark, calibrated action scale and first-crossing budget remain assumptions. It is worth asking how few independent measurements actually force the result.

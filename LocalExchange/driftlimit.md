# 88N · When a single wait is optimal

[Index](README.md) · [Prior work and test design](driftlimit-protocol.md) · [Program](driftlimit.py) · [Data](driftlimit-data.csv) · [Optimizations](driftlimit-trials.csv) · [Counterexamples](driftlimit-control.csv) · [Replay](README.md#replay)

**For short enough exposures the simplest clock is optimal.** Let two waves drift for the entire available time. Mix them a quarter turn apart and count the output. No choice of shorter waits, rotations, extra modes or finite measurement feedback can improve the worst count bias in the model below, up to a total phase exposure of **2.271445966…** per unit of signed difference.

The simple clock is still getting better at this cutoff. It reaches its own best performance at 2.331122370… . In between, it is already possible to beat it. The first improvements can be smaller than a single count in a million trials. The distinction here is mathematical.

![The second sampling weight reverses sign before the best single exposure is reached](driftlimit.png)

## Fixed resources and result

The [binary experiment](twodrifts.md) draws a fresh uniform $x$ and uses $y=p-x$. A query $I-Q+e^{iby}Q$ costs $|b|$, with $Q$ an orthogonal projector. With a fixed differential angular frequency per unit difference $\Omega$, this is the dimensionless exposure $\Omega\tau$ for duration $\tau$. Charge every query in a coherent circuit, including a controlled one. Every classical history must have total cost at most $L$. Preparation, mixing, ancillas, control logic and measurement may be chosen freely, independently of $p,x$. Use finite circuits and finite outcome trees. Include every trial. There is no extra input carrying the gain or independent signal phase. An exposure cap differs from a mean time constraint.

Write $E$ for the worst over $p$ of the absolute difference between the mean first probability and $p$. Put $b_k=(k+1/2)\pi$. Let $q=2.331122370\ldots$ be the first positive solution of $\tan(q/2)=q$. There is a unique $L_*$ in $(\pi/2,q)$ satisfying
$$
 \int_0^{L_*}\frac{2t\cos t}{(3\pi/2)^2-t^2}\,dt=0 .
$$
For $0<L\le L_*$ the minimum error over all these receivers is
$$
 E_*(L)=\frac12-\frac{1-\cos L}{2L}.
$$
At $L=0$ it is $1/2$. For **every** larger budget a finite circuit beats the best single drift allowed under that budget. This gives the exact end of the first regime. We have not solved the full optimization at later times.

## Proof

**1. Only a band of frequencies is available.** Along one measurement history, expand the product of queries and known linear operations in unnormalized amplitudes. Frequencies in $y$ are sums of subsets of the signed $b$'s. Their spread is at most $\sum|b|$. Squaring gives frequencies of magnitude at most $L$. Summing probabilities over histories preserves this bound. Global validity for all real $y$ gives $0\le f(y)\le1$ for the first probability. External randomization can be handled by averaging the same linear bounds below.

By the [endpoint identity](twodrifts.md) the larger of the errors at $p=0,1$ is the worst error. Their mean equals
$$
 \frac12-\frac{1}{2L}\int_0^L S(t)\,dt,\qquad S(t)=f(t/L)-f(-t/L).
$$
Here $S$ is an odd sum of sines of frequencies at most 1 in magnitude, bounded by 1 on the line. The mean bounds the maximum below. Any symmetric response $f(y)=(1+S(Ly))/2$ equalizes the two errors. The quadrature drift gives $S(t)=\sin t$.

**2. Sample at the extrema of the drift.** Expand $u\mapsto\sin(ut)$ on $[0,1]$ in the orthogonal basis $\sin(b_k u)$, $k\ge0$. This is the ordinary sine series after even reflection about $u=1$ onto $[0,2]$. The coefficients are
$$
 2\int_0^1\sin(ut)\sin(b_k u)\,du=(-1)^k\frac{2t\cos t}{b_k^2-t^2}.
$$
Take the removable value at $t=b_k$. The coefficients decay as $O_L((k+1)^{-2})$ uniformly on $[0,L]$. The expansion therefore holds even at $u=1$, and termwise integration is valid. Applying it to each sine in $S$ gives
$$
 \int_0^L S(t)dt=\sum_{k\ge0}(-1)^k S(b_k)W_k(L),\qquad
 W_k(L)=\int_0^L\frac{2t\cos t}{b_k^2-t^2}\,dt.
$$
The samples outside the experimental range are mathematical constraints from physical validity of the same circuit at any phase. They are not extra observations. If all the weights are nonnegative, the drift simultaneously maximizes every term.

**3. Which weight changes sign first?** For $L\le q<\pi$, $W_0$ stays positive because numerator and denominator reverse together. For $k\ge1$ the integrands change from positive to negative at $\pi/2$. In particular $W_1$ decreases strictly after that point. At $q$ the unweighted integral $\int_0^q t\cos t\,dt=q\sin q+\cos q-1$ vanishes. The strictly increasing factor $2/(b_1^2-t^2)$ favors the negative part, so $W_1(q)<0$. This proves existence and uniqueness of $L_*$. For $k>1$ multiply the integrand for $W_1$ by $(b_1^2-t^2)/(b_k^2-t^2)$. This positive factor decreases, favoring the positive part. Thus $W_k$ stays positive through $L_*$. This proves the bound and attainment there.

**4. A negative weight really permits a better circuit.** This step is necessary. Changing a sample arbitrarily might make the response exceed one between samples. Take $L\in(L_*,q]$ and $n\ge2$. Define
$$
 V_n(t)=-\frac2n\sum_{j=1}^{n}{}'\sin(j b_1/n)\sin(jt/n)
$$
where the prime halves the final term. Its integral $M_n$ over $[0,L]$ tends by Riemann sums to $W_1(L)<0$. Choose $n$ large enough that $M_n<0$. Orthogonality on the midpoint grid gives $V_n(b_k)=-1$ if $k=1$, zero otherwise for $0\le k<n$. Indeed the first $n-1$ sine columns have squared length $n/2$, the last $n$, and cross terms vanish by summing cosines. Reflection and periodicity then give $\sin(b_k)V_n(b_k)\ge0$ at every extremum on the line.

We have $|V_n|\le2$ and $|V_n'|\le(2/n)\sum'j/n=1$. Let $d\le\pi/2$ be distance to the nearest extremum of $\sin t$. In the sign of that extremum, $\sin t-hV_n(t)$ is at most
$$
 \cos d+hd\le 1-4d^2/\pi^2+hd\le 1+\pi^2h^2/16.
$$
In the opposite sign it is at most $2h$. Therefore for $0<h\le1/2$ the contrast
$$
 S_h(t)=\frac{\sin t-hV_n(t)}{1+\pi^2h^2/16}
$$
is globally valid. Its area improves to first order by $-hM_n>0$ while normalization costs only second order. Explicitly take $h=\min(1/4,-8M_n/[\pi^2(1-\cos L)])$. The [two-mode synthesis theorem](halffringe.md) realizes this sine polynomial in $n$ equal visits of exposure $L/n$. For $L>q$ use this construction at $q$ and leave the rest of the budget unused. By [the one-visit result](twodrifts.md), a longer single drift cannot catch up. This closes the necessity argument.

## Independent checks and errors

Run **python3 -B LocalExchange/driftlimit.py**. Direct quadrature of the weight and integration in the frequency variable agree at the root to $10^{-13}$ in residual. The [finite sums](driftlimit-data.csv) yield second-weight zeros 2.28743548 for two visits, 2.27673532 for four and 2.27144599 for 2,048. The two-visit value agrees with the separate [line constraint](twinphase.md). For larger finite counts these entries are zeros of that weight, without assuming the other weights are all positive.

A [separate linear program](driftlimit-trials.csv) used 8,193 phase points and numerical quadrature of the response for 2, 4, 8 and 12 visits. Through the cutoff its relaxed optimum differed by at most $7.36\times10^{-7}$. Extremizing the resulting polynomials at their stationary points exposed a small overshoot. In particular the apparent advantage of 12 visits right at the cutoff disappears after normalization. At $L=\pi$ the normalized 12-visit candidate has error about .12832, compared to .18169 for the full drift and .13769 for the best shorter one. This is numerical evidence at the held-out duration.

The [explicit perturbations](driftlimit-control.csv) also fail without normalization. At $L=2.28$ with four visits the raw contrast exceeds one by about $4.3\times10^{-9}$. The globally safe response still gains $2.09\times10^{-8}$ in bias. The proof, independent of that rounding, is the reason to trust the strict improvement.

## What could be measured?

Use $L=2$, with uniform randomized shares and an independent calibration of the **maximum** exposure. The bound says the mean of the two endpoint error rates must be at least .14596329. Test with equally many independently randomized launches at $p=0$ and $p=1$. These are settings of the programmed phase device, requiring no division by a zero gain. With an ideal single photon, common fixed transmission .72 and full recovery, the smallest average probability of a wrong click per gate is .10509. At equality the correct clicks average .61491, the missed fraction .28 and coincidences zero. The direct analyzer supplied with the gain has zero wrong clicks. Classical normalized wave powers give the same transfer fractions.

For 5,000 gates at each endpoint, reject the model if the observed mean wrong fraction plus .01224 and a certified systematic allowance falls below the conservative floor, one-sided Hoeffding level .05. Use the largest calibrated exposure and smallest transmission in the floor. Log all gates. Bound extra photons, false signals, phase drift, unmatched transmission and leakage of the gain into the controls. Select the design before collecting new gates. A violation could indicate an extra input to the receiver. Resolving the microscopic advantage near 2.28 would instead take of order $10^{16}$ trials with this kind of direct rate comparison.

This theorem makes the clock a cost in a specified interaction. It does not supply the interaction. The next test asks whether an ordinary source amplitude can program that phase without already knowing the gain.

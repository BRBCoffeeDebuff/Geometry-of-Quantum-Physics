# 91D · How the tag time reveals late heat

[Index](README.md) · [Prior work and test design](lagarea-protocol.md) · [Program](lagarea.py) · [Data](lagarea-data.csv) · [Mesh](lagarea-mesh.csv) · [Control](lagarea-control.csv) · [Power](lagarea-power.csv) · [Replay](README.md#replay)

**The later the heat arrives, the easier it is to catch.** Pick an inspection point at random during each pulse. On one group of pulses stop the light there and read the eventual heat. On another, let the pulse finish and total the heat only from receivers that had already signaled at inspection. Divide both totals by the number of scheduled pulses in their group. The second average exceeds the first by the heat that arrived across the inspection point, averaged over possible inspections.

A large amount could slip past this check if it arrived all at once right after the signal. A physical limit on how fast the receiver can keep collecting closes that loophole. For example, with incoming power as the limit and uniform marks, a measured difference of .000779 pulse units implies mean late heat of at most about .03921. Without the rate limit an even smaller difference can hide .3745.

![A strip of early arriving heat and two limits on the amount that can escape inspection](lagarea.png)

## What the instrument records

Use cumulative incident energy as a clock, normalized so that a complete pulse has energy one. Use [identical prefixes](firstbill.md) selected by an unannounced shutter. A cut must leave the earlier light and receiver history unchanged. Write $T$ for first mark time, $J$ for the energy committed at that moment and $Y_x$ for energy committed by stop $x$. The load is zero until marked. Subsequent uptake per unit input is $0\le g(s)\le\gamma$ and irreversible. Histories may be random. A missing physical response can be modeled by $T=\infty$ and zero uptake in the general formula. A missed electronic record needs a separate allowance.

Choose $X$ independently and uniformly on $[0,1]$. Take a full-pulse trial with score $\mathbf1_{T\le X}Y_1$ or an interrupted trial scoring $Y_X$. A hypothetical common history gives their mean difference
$$
 I=\mathbb E[\mathbf1_{T\le X}Y_1]-\mathbb E Y_X
   =\mathbb E\int_T^1 (s-T)g(s)\,ds .
$$
The jump cancels. An increment at $s$ is counted precisely when $T\le X<s$, an interval of length $s-T$. This explains the area in the formula and its nonnegative sign. A late sensor reading of already committed energy does not count as further uptake. In physical units $I$ is energy times a dimensionless duration.

For **uniform marks and $\mathbb E Y_x=x$** both $\mathbb E Y_X$ and $\Pr(T\le X)$ are one half. We can use full trials alone with score $\mathbf1_{T\le X}(Y_1-1)$. Gated energy totals and tag counts suffice. If the exact mark time is available, integration over $X$ gives the quieter score $(1-T)(Y_1-1)$. If individual full energies are measured accurately, estimate their spread directly. Inspection is useful for aggregate measurements and to separate uptake after the mark from variation in the initial jump.

## Sharp conversion to late energy

Let $G=\int_T^1 g(s)\,ds$ and $\delta=\mathbb E G$. With no timing law, the earliest possible delivery of a given $G$ takes time $G/\gamma$ after the tag. Moving energy later only increases the moment. Thus for $\gamma>0$
$$
 I\ge\mathbb E[G^2]/(2\gamma)\ge\delta^2/(2\gamma).
$$
Taking every mark at zero and collecting at rate one until .2 gives equality at $I=.02$ for $\gamma=1$. This example violates the uniform timing premise below. If $\gamma=0$ both quantities vanish.

For uniform $T$, at lag $u=s-T$ only fraction $1-u$ of the marks have time left. The ensemble density of additional heat at that lag is bounded by $\gamma(1-u)$. Fill the available lags in increasing order, the [bounded density rearrangement](lagarea-protocol.md). At given $\delta$, solve for $0\le h\le1$ in the first equation. Then
$$
 \delta=\gamma(h-h^2/2),\qquad
 \boxed{I\ \ge\ \gamma(h^2/2-h^3/3).}
$$
Indeed the difference from the filled profile integrates to zero and has the sign of $u-h$. Multiplication by $u-h$ proves the inequality. Both functions increase up to $h=1$.

**Compatibility is essential.** Add [91B's assumptions](afterthemark.md) of a reserve $1-T$, $a\le J\le1$, $0\le\gamma\le1$ and the exact mean at all stops. Differentiating that mean almost everywhere gives
$$
 1=\mathbb E[J\mid T=s]+\int_0^s \mathbb E[g(s)\mid T=t]\,dt .
$$
The continued contribution at $s$ is at most $\min(\gamma s,1-a)$. Integrate this ceiling to get $\delta\le\gamma(h_*-h_*^2/2)$ with $h_*=\min(1,(1-a)/\gamma)$. For **every** $h\le h_*$, choose
$$
 J(t)=1-\gamma\min(t,h),\qquad
 g(s)=\gamma\mathbf1_{t<s\le t+h}\quad(s\le1).
$$
The mean derivative is one, the floor holds, and every usable lag below $h$ is filled. No future setting is needed. This proves sharpness for late energy. Applying [91C](latebudget.md) to this energy gives a valid bound on variance. Joint sharpness for variance at fixed $I$ has not been proved.

## Try to break the inference

At $a=.5$ set $H(t)=\min(t,.5)$. At tag $t$ pay $1-H((t-\epsilon)_+)$ and at $t+\epsilon$ pay another lump $H(t)$ if the exposure continues. The sum never exceeds $1+\epsilon$, so the available energy suffices. The subtracted and added integrals cancel by translation for every stop. Yet for $0<\epsilon\le.5$,
$$
 \delta=.375-.5\epsilon,\qquad I=\epsilon\delta.
$$
At $\epsilon=.001$, the [broken control](lagarea-control.csv) would give a spurious upper bound .02737 for actual late heat .3745. Neither irreversibility nor an upper bound on *total* available energy implies a rate bound.

A quicker comparison is possible if a feedback shutter can interrupt within $b$ input units of the tag. The mean difference between full and interrupted heat is then between $\delta-\gamma b$ and $\delta$. The shutter must have no effect on earlier commitments. Either design needs an independently justified limit on the uptake rate.

## Precision and comparison with optics

An ideal single photon distributed uniformly in the input coordinate deposits a unit at its mark. It gives $I=0$. So does a classical device with the stated reserve that stops collecting immediately. A positive area would test a specific instantaneous transfer model. These comparisons supply no physical value for the energy unit.

For the [registered full-trial test](lagarea-protocol.md) take $a=.5,\gamma=1$. To guarantee variance below .10 by the simple rule, require $\delta<1/15$. This puts the upper limit for $I$ at .002274253. The full-trial randomized score lies in $[-.5,1]$. Count missing or ambiguous trials as one. Use five million independent trials, a verified .0002 adverse bias allowance and one-sided risk .005. Add
$$
 .0002+1.5\sqrt{\log(200)/(2\cdot 5000000)}=.0012918431
$$
to the sample mean. Certify only for a nonnegative upper bound strictly below the limit. A negative upper bound calls for checking the model and calibration. The [normal forecast](lagarea-power.csv) for the early strip at $h=.045$ is about .55 probability of certification under ideal sampling. It ignores the negligible lower tail at the negative consistency check. It is separate from the distribution-free error guarantee. Include uncertainty in the tag and mean laws, timing jitter, switching transients, dark heat, missed triggers, recovery and extra excitations in the calibration or withhold the guarantee. The two-group design needs its own error budget.

Run **python3 -B LocalExchange/lagarea.py** in the [pinned environment](README.md#replay), seed 91004. The linear programs allow uptake only in strictly later cells, losing some near-diagonal capacity. Four coarse cases are infeasible and retained. Feasible optima agree with a separate discrete lag allocation within $10^{-8}$. For $a=.5,h=.16,\gamma=1$ the 96-cell value .012281 is still above the exact .011435. The [simulation](lagarea-data.csv) uses 300000 histories per case. At the held-out $a=.35,\gamma=.8,h=.1$ the full-trial score gives .003755 with standard error .000026, versus .003733 exact. The common-history difference is a numerical check only. Separate groups have substantially more noise.

**Decision.** Under a rate limit, a timing measurement replaces heat readout at the first response. The experimental cost is high. A clock with only a few time bins motivates a direct finite-resolution calculation.

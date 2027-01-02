# 79W · The cost of keeping the sequence going

[Index](README.md) · [Prior work and test design](longcross-protocol.md) · [Program](longcross.py) · [Data](longcross-data.csv) · [Density](longcross-invariant.csv) · [Mesh](longcross-grid.csv) · [Optimization](longcross-opt.csv) · [Startup](longcross-startup.csv) · [Counts](longcross-hist.csv) · [Trains](longcross-trials.csv) · [Replay](README.md#replay)

**The cheap reset does not last.** A controller that already knows the next setting can make the second answer independent for just [1/36 of a pulse](splitnotice.md) on average. If it has to keep going, the least average energy crossing rises to **.114552 pulses per launch**. The stores tend to be empty on one side. This makes a later payment there more expensive.

Knowing the whole future cannot bring the sustained price any lower. Knowing just the upcoming split is enough, provided the controller can select the requested random outcome and move energy before the gate. Without that advance setting the [earlier minimum](resetprice.md) is a sixth of a pulse.

![Stationary balance distribution and simulated convergence from an equal fill](longcross.png)

## Fix a record and see what it costs

Use one unit of stored energy in total, two pads, one incoming unit split into $q,1-q$ and one full payment per gate. Let $X=1$ for A and zero for B. The target is independent Bernoulli answers with probabilities $q_i$ given the entire list of settings, with the settings themselves independent uniform. Require actual wave shares. The same measured labels from a photon have no such per-trial classical interpretation.

Suppose the balance at A is $r$. Its tentative balance after the gate is $r+d$ with $d=q-X$. Keep this value if possible. Otherwise project it to the nearer end of $[0,1]$. Move exactly the signed correction from B to A, allowing negative flow in the opposite direction. The cost is its magnitude. In particular if A is supposed to pay but falls short by .2, transfer .2 to A **before** the pulse arrives. Whenever a correction is needed this produces a tie in the amounts available at the pads. Resolve it in favor of the selected pad.

This is the [known minimum-variation algorithm](../Absorption/balance-proof.md). To see why even knowing the whole word cannot improve it, let the competing old and new balances be $s,s'$ and let $r'$ be the projection. Since $s'\in[0,1]$,
$$
 |r'-(r+d)|+|r'-s'|=|r+d-s'|\le |r-s|+|s'-(s+d)|.
$$
On summing, the distances between balances cancel except at the ends. A different starting balance saves at most one unit in total. The bound allows a controller that knows every future payment. Conversely, announce the setting, draw a fresh ideal label with that probability and make just the required correction. The prepared A balance lies between zero and one, because for a correction it is $1-q$. This procedure works gate by gate with no data from later settings.

The upper construction explicitly supplies the outcome law, an exact tie rule, a link with enough time and capacity, and a source of random numbers. It is a feasibility result for energy accounting. It has not derived the receiver.

## Why a cosine appears

For a uniform split, a positive increment $d=q$ occurs when B is paid, with conditional probability $1-q$. A negative increment $d=q-1$ occurs with probability $q$. Thus the increments are independent with density
$$
 k(d)=(1-|d|)_+ .
$$
Let $\pi$ be the stationary distribution of the clipped balance. Existence and uniqueness follow directly since the transition at every starting point dominates the common interior density $\min(y,1-y)$ of mass $1/4$. Coupling this shared part contracts discrepancies in total variation by at least a factor $3/4$ per step in the sense that the new distance is at most $3/4$ of the previous one. Reflection about the middle then forces symmetry.

The only atoms can be at 0 and 1. Write their equal masses as $p$. In the interior the stationary density is
$$
 f(y)=\int_{[0,1]}(1-|y-r|)\,\pi(dr).
$$
This is the [saturated jump equation](longcross-protocol.md) for this particular increment law. The change of slope of the triangular function is minus two at its peak. Differentiating twice, first in distributions, yields $f''=-2f$. The continuous interior solution has limiting density $f(0+)=1-E r=1/2$. Therefore
$$
 f(y)=\frac{\cos(\sqrt2(y-1/2))}{2\cos(1/\sqrt2)},\qquad
 p=\tfrac12\left(1-\frac{\tan(1/\sqrt2)}{\sqrt2}\right)=.19788494\ldots .
$$
The atoms follow from total mass one. About 39.58% of launches require a correction at stationarity. A fixed rule always favoring A in exact ties would spoil about half these intended labels.

At balance $r$ the expected correction is the sum of two triangular tail integrals,
$$
 g(r)=[r^3+(1-r)^3]/6 .
$$
The probability of clipping at zero in a step is $E(1-r)^2/2=p$. By symmetry $E r^2=2p$ and $E r=1/2$. The least long-run traffic is consequently
$$
 \boxed{\ell=Eg(r)=p-1/12=.1145516061\ldots .}
$$
This is also the almost sure long-run rate. The geometric coupling gives an ergodic stationary chain. The bounded difference between actual correction and its conditional mean has a vanishing time average by the martingale strong law. The pathwise inequality in both directions removes any starting dependence. For the most favorable starting fill on a word of length $n$, the mean total cost is between $n\ell-1$ and $n\ell$. Compare to an independent stationary start on the same increments.

## A record test

For an observed record use the minimum over starting balances. Maintain an interval $[l,h]$ of minimizing balances, initially $[0,1]$. Translate by $d$, charge the distance to $[0,1]$ if disjoint and clip both ends. The induction in [30Q](../Absorption/balance-proof.md) proves this update for any signed increments. Name the sum $C_*$. Equivalently minimize $\sum_i |r_i-r_{i-1}-d_i|$ over all balances in $[0,1]$. Holding the balances fixed proves that changing the increments perturbs $C_*$ by at most the sum of their absolute changes.

Take one train of 30,000 commanded splits. Record the fractions, both loads, store limits and gross link traffic. Assign zero to $X$ for any unreliable, absent or multiple report and flag those gates separately. For a device with A balance always in $[0,1]$, require the actual ledger corrections beyond link transfer to average at most .008 in absolute value. This includes every difference from the assumed bit payment and the actual wave input. Require measured traffic at most .070 per gate over this run with .003 calibration allowance. Such a ledger deterministically implies $C_*/n\le.081$. Flag it as inconsistent above .085. This is a bound on the actual run. A population mean traffic promise alone is insufficient.

Under the independent target with average absolute increment discrepancy at most .008, the probability of missing the flag is at most
$$
 \exp[-n(\ell-1/n-.008-.085)^2/2]<.00097 .
$$
This is the bounded-differences inequality because each independent ideal pair of split and outcome changes the total minimum by at most two. Include the failure probability of every error certificate separately. For either interpretation use the [gated optical checks](conefill.md). Imperfect recovery, detector power, dark counts and multiphoton events have to fit inside the ledger and alternative error assumptions. The [simulated record](longcross-data.csv) gives .114390.

## Independent checks

Run `python3 -B LocalExchange/longcross.py` with [pinned environment](README.md#replay), seed 79023. Sixty full path linear programs match the interval algorithm to $10^{-8}$. A separate transition matrix with 512 subdivisions gives .11455182, within .00000022 of the analytic traffic. The endpoint cell includes a little continuous mass. The table distinguishes it from the probability of hitting the endpoint itself.

Starting with equal stores, 6,000 independent trains of 512 launches gave .11442 with between-train standard error .00013. A fair bit independent of the split, although correct in the overall frequency, cost about .20836. The balanced half-input control gave .16638, consistent with [30Q](../Absorption/balance-proof.md). Zero net imbalance on every launch gave zero traffic. These are numerical checks, not laboratory data.

**Decision.** Sustained local payment is more demanding than one reset. Allowing a whole future record gives no further asymptotic gain for the specified model. The physical distinction now lies in how much of the next setting has reached the controller when its last possible transfer begins.

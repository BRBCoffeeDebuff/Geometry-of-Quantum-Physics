# 77T · What two timestamps can rule out

[Index](README.md) · [Prior work and test design](spillpair-protocol.md) · [Program](spillpair.py) · [Data](spillpair-data.csv) · [Checks](spillpair-checks.csv) · [Mesh](spillpair-mesh.csv) · [Samples](spillpair-samples.csv) · [Trials](spillpair-trials.csv) · [Replay](README.md#replay)

**The meter can have enough time between two flashes and still come up short.** Suppose a pulse brings two action units at a steady rate over one microsecond. The meter starts with up to 1.25 units. We let it throw away any excess and pay for each flash as early or late as 120 nanoseconds from the recorded time.

* At 10 and 240 ns, the meter must finish paying by 360 ns. It has received only .72 unit. Even starting full it is short by .03.
* At 400 and 630 ns the gap is the same. This time 1.25 units suffice. For example, start full, discard the incoming surplus until 280 ns and pay one unit at a steady rate over each of the two 240 ns windows. The store ends the second payment with .19 unit.

![Two pairs with the same separation on opposite sides of the feasible region. The right graph shows the effect of lengthening the permitted transfer time.](spillpair.png)

**The green triangles matter.** For the two-photon reference pulse, the shortest gaps alone account for 25.1775% of ideal launches. Early and late pairs add 2.88 percentage points. A gap of 900 ns can also be impossible in a perfectly closed device. That extra test disappears if the meter can dump surplus.

## Which schedules can work?

Use [77S's quantities](paymentwindow.md), including its action scale, ordered payment windows, divisible units, absolute continuity of the incoming action $A$ and integrated rate ceiling $R$, no extra supply and no separate limit on an individual payment. Allow a full initial store $B$, arbitrary loss of surplus and any final fill. Assume $A'\le R'$ almost everywhere. A schedule exists **if and only if** for every contiguous block $j,\ldots,k$,
$$
 k-j+1\le R(d_k)-R(a_j),\qquad
 k-j+1\le B+A(d_k)-A(a_j).
$$

Thus if all rate checks pass, the least capacity is the largest positive shortfall over the blocks, or zero if none. This uses the [interval demand principle of Moser et al.](spillpair-protocol.md) for a fixed incoming curve and individually specified deadlines. It allows advance knowledge of the record. It does not produce a causal mechanism for choosing the times.

**Proof.** The entire block must be paid in the covering interval. This proves necessity. For sufficiency let $D(t)$ count deadlines at or before $t$ and $E(t)$ count starts strictly before $t$. For $s\le t$ let
$$
 W(s,t)= A(t)-A(s)+\min\{B,(R-A)(t)-(R-A)(s)\}.
$$
This equals the smaller of the two supply limits. It grows weakly with the endpoint, is nonnegative and satisfies $W(s,t)\le W(s,u)+W(u,t)$ for $s\le u\le t$, since $R-A$ is nondecreasing. Set
$$
 Y(t)=\inf_{0\le s\le t}\{E(s)+W(s,t)\}
$$
on a padded timeline starting before any payment. Taking $s=t$ gives $Y(t)\le E(t)$. When $D(t)>E(s)$, the block from $E(s)+1$ to $D(t)$ fits inside $[s,t]$. The two bounds give $D(t)-E(s)\le W(s,t)$, hence $Y(t)\ge D(t)$. As $t$ increases old candidates cannot decrease, and new ones are at least the previous $E(t)$. Thus $Y$ is nondecreasing. The triangle inequality for $W$ gives
$$
 0\le Y(t)-Y(s)\le W(s,t)\le R(t)-R(s).
$$
So $Y$ is absolutely continuous and respects the rate ceiling. Assign mark $i$ the cumulative amount $\min(1,\max(0,Y-i+1))$. The bounds by $D,E$ ensure that every payment stays in its window. The running maximum $L(t)=\max_{s\le t}(A(s)-Y(s))$ starts at zero and discards surplus only at saturation. The fill $B+A(t)-Y(t)-L(t)$ is at most $B$ by construction and nonnegative by the other bound on $Y(t)-Y(s)$. This proves existence, including equality at the capacity limit.

**Broken premise.** Take a single window $[0,1]$, $R(t)=t$ and all the input arriving uniformly in the last fifth. The block tests alone suggest zero storage. But $Y(t)=t$ is forced, requiring .8 at the outset. Starting with .8 works. The [flow calculation](spillpair.py) verifies this example. The two block inequalities remain necessary when the rate order fails.

## From the schedule to recorded times

Use microseconds as the time unit. Write $[t]_0^1=\min(1,\max(0,t))$. The pulse has $A(t)=2[t]_0^1$, payment speed limit 10 and $B=1.25$. For two recorded times $x\le y$ in the padded gate and any half-width $.10\le w\le .40$, the rate tests pass even for coinciding marks. The single payments always pass the storage test. The pair fails exactly when
$$
 [y+w]_0^1-[x-w]_0^1 < .375.
$$
Indeed, the pair needs two units and can draw at most 1.25 from its starting balance. Splitting at the two ends of the pulse gives the union
$$
 y<.375-w,\qquad x>.625+w,\qquad y-x<.375-2w.
$$
At $w=.12$ the boundaries are .255, .745 and .135. Keep the boundaries feasible unless another inequality fails. This is the entire forbidden region using these two times and these allowances. For a closed device [77S](paymentwindow.md) additionally excludes $y-x>.865$ at this width, by expanding the two maxima in its capacity formula. For ideal independent uniform times this adds $.135^2$, bringing the total to .2988.

**Quantum comparator.** In a single flat temporal mode with exactly two photons, ideal sorted absorption times have density 2 on the unit triangle. To protect against any timing error up to $\epsilon$ per mark, enlarge the half-width to $w+\epsilon$ when evaluating the sufficient event on true times. Require true separation above recovery time $\tau$. With $v=.375-w-\epsilon$ and $k=\max(\tau,.375-2(w+\epsilon))$, the protected probability is
$$
 (1-\tau)^2-(1-k)^2 +2\max(0,v-k)^2 .
$$
The first difference is the narrow strip above recovery. The remainder counts the two disjoint edge triangles outside that strip. For $w=.12$, $\epsilon=.01$, $\tau=.04$, this gives .172175. A wider window can eliminate the short-gap test completely at .1875 while leaving the edges informative.

## A predeclared comparison

* Calibrate [the same setup as 77S](paymentwindow.md), permitting spillage and no outside recharge. The bound on the physical payment time is relative to the **recorded** mark, including instrument delays. The extra jitter allowance only protects the predicted power. Check flat arrival on good launches, initial capacity, each paid amount, the action reference, pulse edges, clock, trigger delays, efficiency, dead time, dark and duplicate events, source impurities and the entire padded gate independently. Use conservative bounds or include violations in a conditional fault budget of .015 per launch, with .001 joint calibration risk. A count without an independent transfer calibration cannot supply that check.
* Score exactly two reports in $[-.12,1.12]$ meeting any strict inequality, once per launch. All other launches score zero. Use **at least 12 alarms in 240 scheduled launches** to reject this payment model. [Exact tails](spillpair-trials.csv) give .000323 or less at the fault ceiling, plus calibration risk. With .79 independent efficiency per resolved absorption and at most .015 arbitrary damaging faults, the alternative gives at least $.79^2(.172175)-.015=.0924544175$ per launch, for conditional power .99489 or better. The bounds must hold conditional on past trials. The [conditional tail argument](blankchoice.md) then applies. If also running 77S, the two planned error budgets sum to at most .004. The other widths and sample sizes are diagnostic.
* A powered receiver drawing ordinary random times can reproduce the reference. This comparison challenges a specific way of sourcing a flash. It neither derives the unit $J_*$ nor establishes that real photodetectors use such a store. No data were collected.

## Reproduction

Run **python3 LocalExchange/spillpair.py** in the [replay environment](README.md#replay), seed 77020. An independent optimization assigns payment flow on every eligible segment with a free nonnegative spill and a bounded storage balance. Joint linear interpolation within segments is feasible for the piecewise-linear curves. [400 variable schedules](spillpair-checks.csv) agreed on 83 impossibilities and all finite optima within $10^{-8}$. Another 200 flat-pulse pair tests agreed on membership. Numerical slice integration matched both probability formulas at 31 widths within $10^{-8}$. A [time grid](spillpair-mesh.csv) gave absolute error .000225 or less at 1,600 bins. The [524,288 synthetic arrivals](spillpair-samples.csv) gave .27956 ideal and .17096 protected, with binomial standard errors around .00062 and .00052. The jitter-and-loss example draws uniform offsets and includes no extra faults. Synthetic batches check the tails separately.

The biggest remaining premise is that the arriving wave has the same flat profile on every good launch. Can random measurements of the input replace that premise if fluctuations can track the eventual flashes?

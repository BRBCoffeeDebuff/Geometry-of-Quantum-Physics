# 79U · What independent answers cost in energy traffic

[Index](README.md) · [Prior work and test design](resetprice-protocol.md) · [Program](resetprice.py) · [Data](resetprice-data.csv) · [Checks](resetprice-checks.csv) · [Pairs](resetprice-trials.csv) · [Responses](resetprice-response.csv) · [Precision](resetprice-bits.csv) · [Test](resetprice-test.csv) · [Replay](README.md#replay)

**The receiver can repair the correlations. It has to move energy.** Let the two pads together keep one spare pulse and give one whole pulse to a load on every launch. The [isolated version](thirdload.md) can give each gate the right probability yet repeat a pad too rarely. Open a link between the gates. How little has to cross it before the next split is selected?

For a 30/70 split, the minimum mean crossing is 21% of a pulse. At equally likely split fractions from zero to one, the average is **one sixth**. A fresh independent refill of the stores from one another costs a third. The signed mean flow is zero in both cases.

![Expanding each leftover interval to the entire unit interval. The cost drops if the next setting is revealed prematurely.](resetprice.png)

## The least movement

Keep [79S's physical meaning](conefill.md) of a unit. Hold one unit in the two stores in total. On each gate give the pads $q$ and $1-q$ and pay one complete unit at exactly one pad. No extra supply, discards or exchange during the gate. Between gates all supplies except the two stores stay isolated. Count a crossing once, in pulse units, and charge both directions positively. Require the next setting to be chosen only after redistribution is finished, independently of the stores. Require the probability of an A payment to equal the commanded fraction at every setting given every previous public record of settings and labels, almost surely.

Before any such trial the A reserve $r$ must be conditionally uniform on $[0,1]$. The only feasible winner is A if $r>1-q$ and B if $r<1-q$. One-sided limits in $q$ force the uniform distribution and exclude atoms. A countable dense menu suffices for this step.

After a first split $q$, denote the remaining A reserve by $y$ and its value after the redistribution by $z$. The two conditional laws and a transfer attaining the minimum are

| Paid at | Law of $y$ | Minimum mean crossing | Choose $z$ |
|---|---|---:|---|
| A | Uniform on $[0,q]$ | $(1-q)/2$ | $y/q$ |
| B | Uniform on $[q,1]$ | $q/2$ | $(y-q)/(1-q)$ |

Indeed $z$ must be uniform after either record. The absolute difference of conditional means bounds $E|z-y|$ below and the displayed motion has just one direction on each branch. Send the amount directly from the other store. Both balances stay nonnegative, and both sides know the split locally for a calibrated divided wave. The zero-probability branch at an endpoint is omitted. At $q=0$ or $1$ no movement is required. Thus
$$
 \boxed{\min E[M\mid q]=q(1-q),\qquad \min EM=1/6\quad(q\text{ uniform}) .}
$$
Here $M$ is gross energy crossing divided by input energy. The controller can repeat the construction by induction without using a new random number in ideal arithmetic. Keeping the label as well as $z$ allows recovery of the old $r$. The conditional mean argument fixes the minimum, not a unique map. This is an application of [established affine interval dynamics and transport](resetprice-protocol.md).

At $q=.3$, an A payment leaves A between 0 and .3. If it has .12, increase it to .40 by moving .28 from B. Given a B payment the flow is reversed. The distribution of $y$ **without conditioning on the winner** was already uniform. That alone would miss the need for any repair. A fresh uniform $z$ independent of $y$ has $E|z-y|=1/3$ by integration on the unit square.

## Check the price without seeing either store

Choose both splits independently and uniformly. Form a score $Z$ from a pair of launches. Use zero if the first lacks a sole certified payment. Otherwise take the commanded share sent to its winner and add one if the next launch has a sole payment at the same pad. Keep the first term even when the second fails.

Allow combined initial reserve at most $C\ge1$ per pair, payments at least $0\le h\le1$, and arbitrary losses. Local credits are bounded by the commanded shares and there is no other income. The incoming split on the first gate must be independent of the initial allocation. Then
$$
 \boxed{EZ\le(2-h)(C+2-2h)+EM .}
$$

For a pad starting at $r$, its own first fraction $t$ is uniform. It cannot be credited unless $t\ge h-r$. If it pays, its next reserve is at most $r+t-h+M$. The second fraction is fresh and uniform, so the conditional repeat probability is at most $1+r+t-2h+M$ on that event. Only the first paid pad contributes, so we charge $M$ at most once. The residual score bound there is $2t+r+1-2h\ge0$. Dropping the restriction that this pad actually won, integrate over the eligible region:
$$
 \int_{\max(0,h-r)}^1(2t+r+1-2h)\,dt
 \le (2-h)(1-h+r).
$$
Equality holds for $r\le h$. For $r>h$ the slack is $(1-h)(r-h)$. Sum the two allowances and average over the initial conditions. This argument does not require a fair initial reserve or independence of later controller decisions from earlier results.

At $C=h=1$ the independent target gives $EZ=2/3+1/2=7/6$, certifying the entire optimal price from the record. In fact at those budgets a controller moving only toward the pad just paid, by any feasible amount, attains equality when every gate is paid. The extra mass raises its chance of repeating by exactly the mass moved. Without a complete record, a low score is inconclusive.

## An experiment and the traps

* Use the [closed gates and pattern accounting](conefill.md) of 79S. Couple the two otherwise isolated stores through a monitored bidirectional link **only between gates**. Close the link, verify any in-transit energy or debit it to the resources, then generate the second split. Count both directions, including energy hidden in other carriers. Allow $C=1.005$, $h=.995$, mean crossing at most .025 and combined adverse score bias .008. Independently test load increments, isolation, meter calibration and the independence of the choice times.
* Reject if the mean exceeds 1.093 in 9,000 independent pairs. Null expectation is at most 1.053075. At least .985 independent clean probability per photon gate, with nominal probabilities on clean gates, gives at least $.985(2/3)+.985^2/2-.008=1.133779\ldots$. Since $0\le Z\le2$, Hoeffding gives [size below .00077 and miss below .00057](resetprice-test.csv) conditional on the systematic controls. This requires higher efficiency than the numerical benchmark of 79S. Keep all no-marks, double marks and late outcomes, and calibrate contamination, dead time and timing as in that note. No claim that such calorimeters exist is needed for the conditional comparison.
* An ideal single excitation in one input with vacuum in the other gives independent probabilities for fresh preparations and recovered counters. It has no need for a measured inter-pad energy current. Conventional classical waves compute the fractional powers and a programmed reset can implement the classical comparison. A violation challenges that divided-energy account. Neither photon transport nor ordinary counter bias has been inferred from binary records alone.

## Reproducible checks and limits

Run `python3 -B LocalExchange/resetprice.py` with the [pinned environment](README.md#replay), seed 79021. Independent transport linear programs at four resolutions match the mean formula within $10^{-8}$. The [direct samples](resetprice-trials.csv) at 480,000 pairs give .16674 mean crossing and .50113 repeats for the rescaling. Leaving the stores alone gives .33340 repeats. A fixed initial A fill of .15 changes the repeat rate to .37259 but the mean score stays near one. The [piecewise integration](resetprice-checks.csv) tests 56,000 imperfect combinations. An unmodified unit ceiling fails with slack.

Two controls matter. At a half split the map doubles the initial binary fraction modulo one. A [16-bit implementation](resetprice-bits.csv) with no fresh noise has only one state after sixteen gates. Exact infinite independence requires ideal continuous preparation or a new resource. Also, revealing the next split early lets the controller move only when a threshold needs to be crossed. This gave .02784 mean traffic with correct pair rates and broke the score bound. That control has access to information excluded by the design. Its optimum is the next question.

The one-sixth cost refers to restoring the distribution of a finite energy store. It is separate from the mean one-third draw within the first gate, from heat dissipated by control and from a proof of an elementary quantum of action.

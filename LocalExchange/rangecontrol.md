# 79X · One rule for a whole train of settings

[Index](README.md) · [Prior work and test design](rangecontrol-protocol.md) · [Program](rangecontrol.py) · [Data](rangecontrol-data.csv) · [Trees](rangecontrol-tree.csv) · [History](rangecontrol-history.csv) · [Forward](rangecontrol-trials.csv) · [Test](rangecontrol-test.csv) · [Replay](README.md#replay)

**To make the next choice without knowing its exact setting, the controller needs two numbers.** One is the actual energy balance at A. The other tells the controller where that balance sits in the distribution of possibilities left by the visible record. Call that number its rank. When many possibilities have the same balance, they can still have different ranks.

Move the balance just far enough to agree with the rank on every threshold the next gate might use. A tempting objection is that paying a little more now might save a lot later. For this particular cost, the cheapest move now is optimal over **any number of gates**, even against a controller given extra private memory. Both controllers receive the same setting information.

![Balance adjustments for three starting values. The measured cost decreases with increasing advance notice.](rangecontrol.png)

## A worked step

Suppose A holds .13 units and the private rank is .69. The next threshold is somewhere from .25 to .50. A should win for every threshold in that range. Increase A's store only to .50. No more is needed, with ties decided using the rank. If A already held .84, leave it alone. If instead the rank were .38, both starting balances would have to move to .38 to get all the possible comparisons right.

The first example is a rule for an individual step, not a claim about which combinations of rank and balance occur at a particular time. The aim is to produce ideal probabilities averaged over the private ranks at each history.

## Complete rule without access to future settings

Use the physical assumptions of [79W](longcross.md). Before each launch the stores total one. Pad A has $r$, B has $1-r$. The incoming fractions are $1-t,t$. A can pay one unit if its reserve after redistribution is $z\ge t$. B can pay if $z\le t$. We choose the winner in a tie. Start at a fixed known balance and with a private uniform $u\in(0,1)$. The next setting and its announcement are independently generated from the private state, conditional on the public past. Use an interval of full support or a finite menu with positive mass at each threshold. Demand the ideal conditional probability $1-t$ for A at every gate, given every previous public setting and label, up to null sets.

1. For an announced interval $[a,b]$, use $I(u)=[0,a]$ for $u<a$, $\{u\}$ inside, and $[b,1]$ for $u>b$. A point interval is allowed. For a finite menu use the closed gap between the nearest possible thresholds below and above $u$, including 0 and 1 as outer edges. Equality of a uniform rank with a specified edge has zero probability.
2. Set $z$ to the closest point of $I(u)$ to $r$. Transfer $|z-r|$ in the required direction. Close the link. This step uses **only the announcement**.
3. When $t$ is known, pay A if $u>t$ and B otherwise. Step 2 makes this feasible. Update
$$
 (r',u')=
 \begin{cases}
 (z-t,(u-t)/(1-t)) & \text{A paid},\\
 (z+1-t,u/t) & \text{B paid}.
 \end{cases}
$$
Omit impossible endpoint branches. A single shared private number can be copied to both classical controllers beforehand. Both need the past settings and outcomes to continue, available from calibrated local shares and exclusive gates under these ideal assumptions.

For a uniform conditional rank, the payment has the desired probabilities. On each branch the updated rank is again uniform by affine rescaling. The balance is a nondecreasing function of the rank conditional on the public history, initially constant. Projection preserves this order since both endpoints of the allowed gap are nondecreasing. Restricting to a branch, translating the balance and rescaling the rank also preserve the order. This proves the interpretation of rank throughout, including when the balance has atoms. Replacing it by a fixed unchanging number would give a repeat probability of $2/3$ for random thresholds.

## Optimality proof

At a given history and announcement, write $r(u)$ and $s(u)$ for the increasing quantiles of the incident balances of our rule and any competing rule. Give them equal rank for the comparison only. Write $w(u)$ for the quantile of the competitor's balance after its transfer. The competitor's actual average traffic is at least $\int_0^1|w-s|\,du$ by the [one-dimensional transport inequality](resetprice.md).

The ideal response at any permitted threshold $t$ requires $\Pr(w<t)\le t\le\Pr(w\le t)$. Thus $w(u)\in I(u)$ almost everywhere. For a continuum of thresholds take a countable dense subset of the full-measure set where the response holds and pass to limits. For finite menus each constraint applies directly. At a tie the competitor must split the atom so the ranks above $t$ pay A. More precisely, assigning the upper ranks to A realizes its joint distribution of balance and label, since no other part of the distribution has a choice.

Write $z(u)$ for our projection. For each rank
$$
 |r-z|+|z-w|=|r-w|\le |r-s|+|s-w|.
$$
Here is why this one-step inequality can be summed without assuming the competitor uses our ranks. After the split is revealed, couple the two payments at the same rank and threshold. They give identical labels, and the same translation of their balances. The average distance between the resulting balances is $\int|z-w|\,du$. Thus it bounds the average minimum quantile distance of the next conditional laws. All public histories have the same distribution under the two ideal policies. The future announcement cannot depend on the private state given this history. We can therefore repeat the comparison from scratch at the next history. Summing cancels the intermediate distances. For a common starting balance the expected traffic of our rule is no greater over **every finite horizon**. Different initial laws change the bound by at most one unit in total.

This argument uses one-dimensional absolute distance and the ability to resolve a tie. It does not prove an optimum with a rate limit, control work, delays or more pads.

## Sustained operation

For independent uniform thresholds and $m$ equal intervals, controllers with the same initial rank and different balances forget the difference when the next announcement contains that rank. This happens with probability $1/m$ on each step conditional on the whole prior state. The projection then forces $z=u$, and both updates agree. The probability that they still differ after $n$ steps is at most $(1-1/m)^n$.

To see that a limiting mean exists, compare the state after $n$ steps with that after $n+j$. The distribution at step $j$ has a uniform rank, so couple that rank to the initial one and apply the argument over $n$ more common steps. This is a uniform Cauchy bound in total variation. The exact-notice case has its own [stationary calculation](longcross.md).

| Announcement | Mean traffic per gate over simulated gates 129–256 | Between-train standard error |
|---|---:|---:|
| None | .16667 | .00011 |
| Which half | .14000 | .00013 |
| Which quarter | .12906 | .00014 |
| One of eight | .12247 | .00015 |
| One of sixteen | .11886 | .00015 |
| Exact threshold | .11458 | .00015 |

The intermediate values are estimates. In particular, .14000 does not identify a rational constant. The first and last agree with $1/6$ and .1145516061. No claim is made for an uncalibrated timing signal.

## Disproof attempts and test

Run `python3 -B LocalExchange/rangecontrol.py` with the [pinned environment](README.md#replay), seed 79024. The independent finite optimization represents every public history on the grid $0,1/6,\ldots,1$. At each node transport arbitrary balance mass before the split. After the split require the two prescribed label probabilities with arbitrary sharing of a tie and conserve the balances on both child nodes. This averages out any private history with the same balance. No rank rule is supplied to the optimizer. The [16 tree comparisons](rangecontrol-tree.csv) include an interlaced menu, two starting balances and two or three stages. Rank enumeration uses $6^n$ equal cells because branch preimages of all tested thresholds lie on their boundaries. The costs agree within $10^{-7}$.

In the long simulations, draw the independent target labels and settings and sample the compatible ranks **backwards** from a uniform final rank. The inverse update contracts and avoids uncontrolled floating-point amplification. This samples the joint law just proved, so it is a cost estimate, not independent evidence for the label law. For the direct forward test generate labels only from the current rank and setting. Use 160,000 independent paired 32-launch trains starting at .5, comparing hidden and half-interval announcements with the same initial number and settings. [Mean savings](rangecontrol-test.csv) were .02737 with standard error .000030. The control that never updates the rank repeats about two thirds of the time.

In a programmable apparatus bound each gate's gross movement by one, monitor hidden refills, and verify the isolation and calibration conditions of [79U](resetprice.md). With combined .002 directional bias in the paired comparison, reject zero savings above .01. For a true saving at least .02, the miss and size bounds are each $\exp(-160000\cdot .008^2/2)<.006$. Each train pair is one observation. Conventional ideal photon probabilities are unchanged by this separate controller. The comparison tests the proposed implementation.

**The remaining physical cost is substantial.** One real rank is enough in the mathematics. It carries unlimited precision, requires expansion after a label and can call for an abrupt change of balance at an interval boundary. Neither continuity of a wave nor the existence of two phases supplies those operations. The next question is what a smooth phase-space evolution can actually achieve.

# 73U · When fluctuations force whole totals

[Index](README.md) · [Prior work and test design](splitdepth-protocol.md) · [Program](splitdepth.py) · [Data](splitdepth-data.csv) · [Checks](splitdepth-checks.csv) · [Witness trees](splitdepth-branches.csv) · [Noise](splitdepth-noise.csv) · [Power](splitdepth-power.csv) · [Trials](splitdepth-trials.csv) · [Replay](README.md#replay)

Imagine measuring a pulse with four energy meters. Add the first pair and add the last pair. At each fork compare the two outgoing amounts. Suppose a pulse of size $x$ gives an average **squared difference** of $x$ between the two sides, comparing trials of the same local total. Could the incoming amount be one and a half?

No. A branch carrying less than one can never fluctuate enough. Its largest possible squared difference is $x^2$, smaller than $x$. So every nonempty half must carry at least one. To fit one and a half the top fork must send everything to one side, giving a squared difference of 2.25 every time. It needed 1.5. This argument needs no particle label.

With more forks the same reasoning goes further. At six levels (64 meters), every total below 13 must be whole. **13.5 is possible, 13.9 is impossible and 14.1 is possible again.** It would be wrong to draw one continuous band above the first opening. The small gap at six levels is easiest to see in the [table](splitdepth-data.csv).

![Permitted total action after one to seven levels and the effect of a two percent relaxation](splitdepth.png)

The cost of this inference is a very specific fluctuation law with a scale. A smooth wave divided equally predicts zero difference. Ordinary particles taking independent fair turns give the assumed fluctuations immediately. Both a classical particle model and a single populated quantum input with vacuum in the unused ports pass. The argument below runs from the fluctuations back to the possible totals. It does not produce the law from a wave distance.

## What is assumed

Use nonnegative calibrated leaf readings $E/(\omega a)$ for fixed angular frequency $\omega$ and a fixed positive candidate action $a$. Every other reading is a sum of descendants in that trial. The result concerns this **received** total. Inferring what left the source requires accounting for losses, extra inputs and meter response. In physical action units the proposed conditional squared difference is $a$ times the local action, so its slope already has units of action.

At each internal vertex separately let $x=y+z$, $D=y-z$ for its children. For $0\le\epsilon<1$, let $\alpha=1-\epsilon$ and $\beta=1+\epsilon$. Require almost surely

$$
\alpha x\ \le\ \mathbb E[D^2\mid x]\ \le\ \beta x. \tag{1}
$$

The exact rule has $\epsilon=0$. This is a second moment, a variance only if the conditional mean difference vanishes. There is no assumption of independence, symmetry, exchangeability of leaves, an integer amount, or conditioning on ancestors. Different subtrees may be correlated. The equality represents a population law. It cannot be verified exactly by a finite sample of analog readings.

## Full support at finite depth

Let $S_d$ be the possible fixed totals above $d$ more divisions satisfying (1). Then $S_0=[0,\infty)$ and

$$
S_{d+1}=\{0\}\ \cup\
\{x\in S_d:x\ge\alpha,\ \exists y,z\in S_d,\quad
 y+z=x,\quad (y-z)^2\le\beta x\}. \tag{2}
$$

The same sets contain the random totals almost surely. Prove both assertions together. Truncation discards the bottom divisions without changing earlier totals or (1). Thus the parent belongs to $S_d$ almost surely, and the two subtrees separately put each child in $S_d$ almost surely. This inference uses their marginal laws. Conditioning a subtree on a particular ancestor could invalidate its moment rule. Since $D^2\le x^2$, a positive $x$ must be at least $\alpha$. At fixed finite $x$, the admissible pairs form a compact set when $S_d$ is closed. Their least squared difference must be at most $\beta x$. Closedness follows by induction from (2) since bounded sums imply bounded children, so converging sums have a converging subsequence of pairs.

Conversely mix a qualifying pair with $(x,0)$. Their squared differences range from the chosen low value $b$ up to $x^2$. A mixture can reach $\max(b,\alpha x)$ within the allowed band. Attach a witnessing tree to each child. Mixtures preserve (1) at each descendant by averaging given that descendant's own total. This construction works for fixed $x$ and for distributions supported on the set. For the latter, the finite interval procedure below allows measurable choices by taking the first feasible interval pair and projecting $x/2$ onto the allowed child range. Random left-right swaps are optional.

For intervals $[a_1,b_1],[a_2,b_2]$ in $S_d$, try sums in $[a_1+a_2,b_1+b_2]$. The smallest absolute difference is

$$
\max(0,2\max(a_1,a_2)-x,\ x-2\min(b_1,b_2)).
$$

Requiring it to be at most $\sqrt{\beta x}$ cuts the sum interval to its intersection with $[f_-(\max a_i),f_+(\min b_i)]$, where
$f_\pm(t)=2t+\beta/2\pm\sqrt{2\beta t+\beta^2/4}$. Take the union, impose the other tests in (2) and restore zero. This proves the finite union description, allowing points and an unbounded last interval. In computation clipping at 96 is harmless for totals through 96.

## First opening for fractions

Under the exact rule every integer is possible. At a fork with fixed integer $n$, let $y$ be binomial with parameters $n,1/2$. Then $D=2y-n$ has mean zero and second moment $4n/4=n$. Repeat this division. In one-input quantum optics the same probabilities follow by expanding the $n$th power of the balanced sum of the two creation operators acting on vacuum. Ideal number readout gives the same conditional rule for mixtures, including the diagonal count probabilities of a superposition.

Let $L_d$ be the infimum of possible nonintegers. For $d\ge1$ it is a whole number with an allowed right neighborhood. Exactly

$$
L_1=1,\qquad L_{d+1}=2L_d-\max\{j\in\mathbb Z_{\ge0}:j(j+1)<2L_d\}.
$$

The first eight values are **1, 2, 3, 5, 8, 13, 22, 38**. In particular they increase without bound. Each more restrictive level allows fewer totals.

Proof. One level allows zero and $[1,\infty)$. Write $L=L_d$. For any fractional parent below $2L$, one child of a low-difference pair has to be an integer $k<L$ and the other a fraction $u>L$. The inequality $(u-k)^2\le u+k$ must hold **strictly** at $u=L$ since the left minus right is strictly increasing for $u\ge L$. With $j=L-k$ this is $j(j+1)<2L$. Hence $k\ge L-j_{\max}$. The largest qualifying $j$ is less than $L$, including when $L=1$. For sharpness take $k=L-j_{\max}$ and any $u$ just above $L$. The strict inequality persists. The pair is admissible in $S_d$. Its sum meets the prior-level membership test too, since one can use this same pair in (2) successively from level zero to level $d$ for the sum. This includes $k=L$ if $j_{\max}=0$. This proves the recurrence.

At six levels the pair $(5,8.5)$ works, as does $(6,8.1)$. At 13.9 the smaller integer in any such pair can be at most 5. Even $3.9^2>13.9$. The first band ends at $10.5+\sqrt{10.25}$. The endpoint itself works. Thus the simple conjecture of an unbroken tail starting at $L_d$ fails.

## What small deviations permit

At **any** depth $d$, every possible $x<d\alpha$ belongs to

$$
\bigcup_{n=0}^{\infty}[n\alpha,n\beta].
$$

Induct on depth. Zero and the first positive band pose no problem. For $x>\beta$ the low pair must have two positive children. Each is at least $\alpha$ when $d\ge2$, so both are below $(d-1)\alpha$ and their band indices add. The first level has no positive amount below $\alpha$. Conversely every $x=nc$ with $\alpha\le c\le\beta$ works at every depth by multiplying an integer tree by $c$. Mixtures can use different $c$ for different launches. These bands are therefore exactly the intersection over all depths. At two percent they overlap from $n=25$ onward. This is tolerance in (1), separate from measurement noise. It does not supply a universal common step.

The conclusion is about the root, or any node with sufficient depth remaining. Leaves need not be whole. Even an exact integer law does not force binomial routing. At four units send $(1,3)$ or $(3,1)$ equally often, then use ordinary binomial trees. The squared difference is four every time. A binomial first fork would also send all four together one time in eight. With no symmetry requirement even deterministic routing of a single unit works. If only unconditional means are checked, send .5 with probability .75 or 1.5 otherwise, all to one uniformly random leaf. Then $\mathbb E x^2=\mathbb E x$ at every node, yet neither root total is whole.

## Four meters and a quantitative failure

Prepare a fixed total 1.5 and suppose the root moment is right. Since $D^2=x^2-4yz$, $\mathbb E yz=3/16$. For each of the two child totals $t=y,z$, read the imbalance $D_t$ from its two leaves. Score the trial by

$$
F=\sum_{t=y,z}\mathbf1_{t<1}(t-D_t^2).
$$

Under the exact conditional law its expectation is zero. Yet with that root, $\mathbb EF\ge3/32$. Indeed $F\ge s(y)+s(z)$ with $s(t)=t(1-t)_+$. When the smaller child $y\le1/2$, $1-y\ge z/2$. Otherwise both are at most one and the sum is $2yz-3/4\ge yz/2$ because $yz\ge1/2$. This proves the bound. It is sharp. Send $(.5,1)$ with probability $3/8$, otherwise $(0,1.5)$, allowing swaps. Send the half and the unit without further subdivision. Use the same mixture again on 1.5 at the second level. Only the half fails (1).

A calibrated analog simulator can realize this control. A known 1.5 total already contradicts an integer source in the chosen units. This test locates the failure within the tree. Use all independently triggered trials including zeros. Under $0\le F\le2$ and independently bounded absolute **mean score** bias .005, reject the exact conditional null for a mean above $.005+2\sqrt{\log(1000)/(2n)}$. At 12,000 trials the cutoff .03893 is below half the alternative, sufficient for one-sided size .001 and power at least .999 by Hoeffding. The simulations gave .09225 for the sharp control and zero for ordinary two-unit input. The mean-only control gave .18748 despite a root residual of .0000833. The smaller run and other sample sizes are diagnostics, not repeated opportunities to reject. Zero in the power table denotes no stated guarantee.

Calibrate zero, gain, saturation, cross talk and differential loss with separate inputs, including values straddling one. The discontinuous cut at one makes a small amplitude tolerance alone insufficient to guarantee the score bias. An uncontrolled bias invalidates this rejection rule. The next question is whether one continuous statistic can replace a family of conditional checks.

## Audit and decision

[The program](splitdepth.py) separately enumerates all child pairs on quarter, seventh and tenth grids using integer moment comparisons. For the exact law the grid and interval predictions agreed at every grid point for each of eight depths, including equality cases. With two percent allowance the continuous calculation admits additional points because a grid can omit the necessary children. At depth eight the tenth grid alone misses 237 totals through 96. No lattice witness lies outside the interval result. [Rational witness trees](splitdepth-branches.csv) give the probability of the extreme pair and the complementary split for selected roots. Tolerance $10^{-9}$, seed 73021, registered cases and replay linked above.

**Decision.** Conditional support theorem and counterexamples, simulated measurement comparison. This removes the [triangle argument's](threeenergies.md) infinite exchangeability assumption for bounded totals by introducing a local noise law with its own calibration. It gives weaker conclusions about where each part goes. Neither the slope of that law, a microscopic outcome nor a distinction from ordinary quantum optics follows from these measurements.

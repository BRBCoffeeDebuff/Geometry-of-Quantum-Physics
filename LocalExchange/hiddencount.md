# 82H · What the sum knows about the count

[Index](README.md) · [Prior work and test design](hiddencount-protocol.md) · [Program](hiddencount.py) · [Data](hiddencount-data.csv) · [Resolution](hiddencount-resolution.csv) · [Collisions](hiddencount-near.csv) · [Precision](hiddencount-power.csv) · [Trials](hiddencount-trials.csv) · [Replay](README.md#replay)

The sum of two readings can give away **exactly how many events occurred** even if the events did not all pay the same amount. For example, let each event pay either one or $\sqrt2$. With unlimited precision the sum gives both counts by irrationality. At a resolution of 0.01, 239 small events and 169 large ones round to the same reading.

Here is the full answer to what the [brightness experiment](brightpair.md) allows if we remove the requirement that larger totals favor brighter light. **Only sums of a Poisson number of positive payments survive, and their sum must reveal the number.** The distribution of a single payment can be complicated. Exact total sufficiency can demand unlimited resolution.

![Inverse likelihood moments approach the blank probability while rounding an irrational total conceals some of the count variance](hiddencount.png)

## A two-law theorem

Let $P$ be any probability law on finite nonnegative amounts, and let $Q=P*P\ll P$. Put $L=dQ/dP$. Assume just

$$
 L(x)L(y)=H(x+y)\qquad P\otimes P\text{-almost surely}
$$

for a measurable function $H$. This means that once the total of two independent readings is known, seeing its partition gives no further information about whether both were dim or both bright. There is no assumed monotonicity, probability of zero, moment bound or preexisting count.

Then either both laws are zero readings, or for some $\lambda>0$ and probability law $F$ on positive amounts,

$$
 P=e^{-\lambda}\sum_{n\ge0}\frac{\lambda^n}{n!}F^{*n},\qquad
 Q=e^{-2\lambda}\sum_{n\ge0}\frac{(2\lambda)^n}{n!}F^{*n},
$$

where $F^{*0}=\delta_0$ and the distinct convolution powers are mutually singular. Conversely every such pair works. Mutual singularity means that there are disjoint measurable sets, one carrying each count level with probability one. Countably many pairwise singular laws admit such a partition by intersecting their full-measure separating sets and removing null overlaps. This known property of a measure is called [independent powers](hiddencount-protocol.md). No claim of real particle trajectories follows from this distributional representation.

## Derivation

**1. Compare two bracketings.** For three independent $P$ readings $x,y,z$, the law of $(x+y,z)$ is absolutely continuous with respect to $P\otimes P$, as is the law of $(x,y+z)$. Thus

$$
 L(x+y)L(z)=H(x+y+z)=L(x)L(y+z).
$$

$L$ is positive and finite $Q$-almost surely. If $L(z)=0$ had positive $P$ probability, restricting to that event and the independent event $L(x)>0$ would give a contradiction. Hence it is positive $P$-almost surely too. The ratio $L(x+y)/(L(x)L(y))$ equals the analogous ratio in $y,z$. For almost every fixed $y$ these two variables are independent and equal, hence constant. Symmetry in $x,y$ makes that constant independent of $y$. Call it $c\in(0,\infty)$. Then $M=cL$ satisfies $M(x+y)=M(x)M(y)$ almost surely for independent dim readings.

**2. Work backwards to the vacuum.** For $s\ge0$ set $G_k(s)=E_P[e^{-sX}M(X)^{-k}]$ and $\phi(s)=G_0(s)$. For $k\ge1$,

$$
 G_k(s)^2=E_Q[e^{-sX}M^{-k}]=G_{k-1}(s)/c,\qquad
 G_k(s)=c^{-1+2^{-k}}\phi(s)^{2^{-k}}.
$$

The identities start as nonnegative integrals, then give finiteness inductively. The bounded limit at zero implies $M\ge1$ almost surely, since a value strictly below one with positive probability makes inverse powers diverge. Dominated convergence now gives $E_P[e^{-sX}1_{\{M=1\}}]=1/c$ at every $s$. Thus that whole positive-probability event is at $X=0$. Multiplicativity at the resulting atom also gives $M(0)=1$, so $a=P(\{0\})=1/c$.

**3. Identify the individual payments.** Put $\nu=P/a-\delta_0$, a finite positive measure on $(0,\infty)$. On that half-line the convolution equation is

$$
 \nu*\nu=(M-2)\nu.
$$

It gives $M\ge2$ on $\nu$ almost surely. Each sum of positive readings multiplies the $M$ values. Thus $\nu*\nu$ cannot charge $2<M<4$, so neither can $\nu$. Inductively if $M$ lies in $(2^n,2^{n+1})$ on a sum, both factors are below $2^n$ and at least two. They would have to be earlier powers of two, which cannot give such a product. This excludes every open gap.

Restrict $\nu$ to $M=2^n$ and call the result $\nu_n$. For $n\ge2$,

$$
 (2^n-2)\nu_n=\sum_{i=1}^{n-1}\nu_i*\nu_{n-i}.
$$

The binomial identity yields $\nu_n=\nu_1^{*n}/n!$. If $\nu_1=0$ the law is blank. Otherwise $\lambda=\nu_1((0,\infty))$, $F=\nu_1/\lambda$ and $a=e^{-\lambda}$ by normalization. The levels are disjoint by construction. Conversely when $F$ has independent powers, write $N(x)$ for the count that the total reveals. Then $L(x)=e^{-\lambda}2^{N(x)}$ and two independent readings have $N(x+y)=N(x)+N(y)$ almost surely. This proves sufficiency.

## Precision is doing real work

With two distinct positive sizes $u<v$ in the support, take positive integers $k,j$ for which $ku$ and $jv$ are close. Rational ratio gives an exact coincidence of the corresponding *support* points. Irrational ratio gives arbitrarily close ones by the elementary pigeonhole approximation of multiples modulo one. Either way, by taking sufficiently many terms the count difference can be arbitrarily large while the amounts remain within any specified tolerance. For rational ratios take multiples of the same equality. Each neighborhood of either sum has positive conditional probability. This is enough even for measures with no point masses.

Thus **uniformly bounded count ambiguity under some fixed nonzero absolute error**, over *all* totals, forces $F$ to have just one size. Conversely a single step is resolvable with error below half that step. Uniform continuity of **log** likelihood on a full-measure set also suffices since different counts shift it by at least $\log 2$. Ordinary posterior probabilities with fixed prior odds can saturate near one. For the sizes $1,\sqrt2$, bounded subsets of the possible totals are finite and the posterior converges uniformly to one in the far tail, so it is uniformly continuous on that support even though the log likelihood is not. These worst-case conditions can depend on impossibly rare events.

[Inverse powers](hiddencount-data.csv) were checked by enumerating independent Poisson counts of mean one each at sizes $1,\sqrt2$. The missing mass is bounded by twice the upper Poisson tail at 39. Identities agree within $10^{-12}$. [Rounded collisions](hiddencount-near.csv) compare integer coordinates directly. [Finite-resolution data](hiddencount-resolution.csv) group the two counts by rounded total. The fraction of count variance left unexplained is the mean conditional variance divided by the initial variance. At rate 1,000 per size the result is about 2.77% with 0.05 resolution. The lower estimates minimize squared loss on a truncated rectangle. The upper estimates use the same conditional mean clipped to twice the largest retained count and bound the omitted loss by Cauchy–Schwarz and the fourth Poisson moment. The tiny truncation allowance excludes floating-point roundoff. [Simulations](hiddencount-trials.csv), seed 82008, use 150,000 independent totals per recorded case. Run `python3 LocalExchange/hiddencount.py`.

## A failure visible at small counts

For sizes one and **two**, let each number in each slot be independently Poisson with mean $r$. A pair totaling two has either two small events or one large event. Its probability is $e^{-4r}(2r+2r^2)$. Given this total, the chance of one unit in each slot is $r/(2+2r)$. At $r=1$ and $r=2$ this changes from 1/4 to 1/3. Doubling holds, but the two separate readings help identify brightness. Conventional ideal equal-unit Poisson counters give 1/2 at that total for both settings. A device reporting two units per event with some probability needs its own calibration.

The [registered primary comparison](hiddencount-power.csv) collects 43,726 dim pairs and 797,171 bright pairs. Record the yield of each total, including empty and missing records. Use the first 3,052 matches at total two per setting. If either quota fails, report insufficient yield. Otherwise reject equality if the bright-minus-dim split frequency exceeds $1/24$. Hoeffding bounds conditional false rejection by 0.005 and each independent binomial shortfall by 0.0025 under the alternative, giving total miss probability below 0.01. The secondary design at rates 1/4 and 1/2 is more efficient because it avoids a rare bright total. Select only one campaign before testing. These ideal figures assume independently calibrated integer marks, negligible confusion of levels, reliable resets, and linear response. Broad bins of continuous measurements would invalidate the conditional comparison. A failed conditional test need not distinguish a source defect from detector gain changes.

**Decision.** Dropping the order leaves a hidden count but allows different payments. A worst-case precision condition restores a common size at the cost of controlling the most improbable tails. Look for a geometric comparison on *typical* bright pulses that can replace it.

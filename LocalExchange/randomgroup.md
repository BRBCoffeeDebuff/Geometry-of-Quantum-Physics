# 77G · How much of the array should we read?

[Index](README.md) · [Prior work and test design](randomgroup-protocol.md) · [Program](randomgroup.py) · [Data](randomgroup-data.csv) · [Enumeration](randomgroup-checks.csv) · [Samples](randomgroup-samples.csv) · [Stress](randomgroup-stress.csv) · [Trials](randomgroup-trials.csv) · [Replay](README.md#replay)

**Suppose two units of action spread evenly over 64 cells.** Measuring half the cells always gives one whole unit. It can look exactly like good quantization. Instead, choose a size uniformly from 0 through 64, then choose that many cells fairly. On average the sum is still one. The difference appears when we mark the reading on a circle with one revolution per unit.

Give a whole number a score of zero, a half-integer a score of one, with a smooth sine squared in between. For this diffuse signal the average score is **32/65**, about .492. Every allocation of whole units scores zero. With 10% diffuse launches and 90% whole launches the mean is about .0492.

![A fixed half is blind to two units spread evenly. Random group size keeps the contrast as the number of cells grows, while independent fair coins gradually lose it.](randomgroup.png)

Here one calibrated group total tells us about a whole array. We have dropped [77F's](threescores.md) requirement of exact distribution equality over all incident waves. We give up the Poisson prediction too. This is a check of a proposed spacing at a **finite physical resolution**. A classical apparatus with discrete readout can pass. Any smaller unit dividing a true step also passes.

## The experiment and its essential premise

Let $y_1,\ldots,y_m$ be finite nonnegative deposits divided by one independently calibrated amount, for example $E_i/(\omega J_*)$ at a common frequency. They can be randomly correlated. Choose a uniformly random permutation and an independent uniform prefix length $K\in\{0,\ldots,m\}$. Read the additive sum $Y$ in that prefix. The bounded score
$$
 h(Y)=\sin^2(\pi Y)=\tfrac12(1-\cos(2\pi Y))
$$
uses no zero threshold. The angle here is calculated from the reported amount. It is not a physical phase already known to be conjugate to energy.

Choose the group independently **after** the amounts have been stored. Require each group readout to measure a sum of those same quantities. This could be an analog summing circuit connected to storage capacitors, with isolation and additivity checked using known injected signals. If the choice itself changes absorption, the test no longer applies. When individual amounts can be read at the same precision, compare them directly. The group test is useful if integrated charges can be read much better than individual cells.

## A bound independent of the number of cells

Condition on one fixed vector and write $D=\mathbb E[h(Y)\mid y]$. Put
$$
 d_i=y_i-\lfloor y_i+1/2\rfloor,\qquad A=\sum_i d_i^2,\qquad B=\sum_i d_i.
$$
Ties are rounded upward only in the analysis. Then, with $\operatorname{sinc} x=\sin(x)/x$ and value one at zero,
$$
 D\ \ge\ \max\left\{\frac{1-e^{-2A}}3,\quad
 \frac{1-\operatorname{sinc}(2\pi B)}2-\frac{\pi^2 A}6\right\}.
$$
In particular
$$
 \boxed{\Pr\{A\ge1/4\text{ or }|B|\ge1/2\}\le\mathbb E h(Y)/.105.}
$$
An exactly dark score forces all coordinates to be whole almost surely. The significance of the bound is stability as the number of cells grows.

**Proof.** We may equivalently draw $p$ uniformly on $[0,1]$ then include each cell independently with probability $p$. Indeed a particular $k$-set has probability $\int_0^1p^k(1-p)^{m-k}dp=1/[(m+1)\binom mk]$. Thus an ordinary finite random permutation suffices. Write $R=\sum_i \xi_i d_i$ with inclusion indicators $\xi_i$. The omitted whole parts do not change the score. The [standard product estimate](randomgroup-protocol.md) gives
$$
 |\mathbb E(e^{2\pi iR}\mid p,y)|
 =\prod_i\sqrt{1-4p(1-p)\sin^2(\pi d_i)}
 \le e^{-8p(1-p)A},
$$
using $|\sin(\pi d_i)|\ge2|d_i|$. By concavity $1-e^{-2At}\ge t(1-e^{-2A})$ for $0\le t=4p(1-p)\le1$. Averaging $t$ gives $2/3$ and proves the first bound.

The conditional mean and variance of $R$ are $pB$ and $p(1-p)A$. Taylor expansion of the cosine about the mean, with second derivative bounded by $4\pi^2$, gives $\mathbb E h(R)\ge h(pB)-\pi^2p(1-p)A$ at fixed $p,y$. Integrate to get the second bound. If $A\ge.19$ the first bound exceeds .105. Otherwise, for $|B|\ge.5$ the sinc is nonpositive up to $|B|=1$, and at most $1/(2\pi)$ thereafter. The second bound exceeds .105. Taking expectations proves the claim.

This does not assert small absolute discrepancies for every cell combined. On even arrays put $y_i=1\pm1/m$ in equal numbers. Then $\sum|d_i|=1$, $B=0$, $A=1/m$ and $D\le\pi^2/(6m)$ by the variance calculation and $|\sin x|\le|x|$. The total amount here grows with the array. If total action $M=\sum y_i$ is independently bounded, at most $2M$ residues can be negative. Thus $\sum|d_i|\le|B|+2\sqrt{2MA}$.

## Failure cases and checks

* For $y_i=2/m$ with $m>2$, uniform size gives $D=m/[2(m+1)]$ by summing roots of unity. Independent fair coins instead give $(1-\cos^m(2\pi/m))/2$, tending to zero. Choosing exactly half on an even array always fails. The extra averaging over inclusion probability detects the **net** rounding error missed by the fair coins.
* If the group is known to the device in advance, it can divide two units among three sites in the larger of the chosen group and its complement. The group sum is always zero or two even though $A=1/3$. This is why the timing of the choice matters.
* The score cannot distinguish deposits that arrive together at one cell. Nor does measuring differences of stored voltages establish the action cost of a microscopic absorption. Ideal number-resolving quantum optics with identical energy quanta predicts zero at a fixed frequency. Classical packets of a common size, or a meter rounding before summation, can also give zero.

## A single proposed decision

Use the 64-cell design above. For 20,000 independent launches, count a missing report as a maximal score and optionally replace each bounded score by a binary result using an independent uniform random number. Reject the whole-step prediction above the [unrounded mean cut](randomgroup-trials.csv) $.002+\sqrt{\log(1000)/40000}=.0151413\ldots$. Require separate calibration of the amount scale, additivity, path isolation, group sampling, loss, gain, digitization, dead time and missing data, covering a .002 absolute mean bias with .001 joint failure probability. For example $|h'|\le\pi$ converts an aggregate amount error into a conservative score error. With those assumptions the one-sided sampling risk is .001. For the specified 10% diffuse mixture the miss bound before calibration failure is below $1.3\times10^{-18}$. This tests the reference lattice and instrument jointly. For a quantitative upper limit on bad launches, use an upper confidence limit on the true mean including calibration in the boxed formula.

Run **python3 LocalExchange/randomgroup.py**, [environment](README.md#replay), seed 77007. [Enumeration](randomgroup-checks.csv) checks the integral on small arrays, [permutation sampling](randomgroup-samples.csv) refines 2,048 to 131,072 random groups independently, and [7,500 additional arrays](randomgroup-stress.csv) use Gauss–Legendre integration exact for the conditional polynomial in $p$ up to roundoff. [Size dependence](randomgroup-data.csv) and 50,000 synthetic campaigns are simulations. No lab data.

The variable group size is useful when a launch can contain several units. Next return to [the two-port question](../PhaseRouting/FollowUp/README.md) and ask whether knowing the total to be one changes the optimal group design.

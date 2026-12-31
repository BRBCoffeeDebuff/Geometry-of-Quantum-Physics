# 64N · When one meter can rule out a common action

[Index](README.md) · [Prior work and test design](twobatches-protocol.md) · [Program](twobatches.py) · [Data](twobatches-data.csv) · [Compatibility](twobatches-lp.csv) · [Windows](twobatches-windows.csv) · [Summed record](twobatches-record.csv) · [Controls](twobatches-constant.csv) · [Replay](README.md#replay)

If two colors deliver different amounts of action, try **putting like colors together**. A meter that saves a little energy between arrivals can hide a rapid alternation. A long run of one color can fill its store. After that the discrepancy has to show up somewhere.

Consider the example from [64M](oneslope.md). Frequencies 1 and 2 both deliver .83 units of action. The intermediate frequency $\sqrt2$ delivers 1.079. These are hypothetical actions in fixed units. Standard one-photon theory at complete capture predicts the same action for all three.

![Color order affects the required buffer. The second panel shows the worst-case separation requirement for two batches.](twobatches.png)

## What the previous simulation already tells us

Replay the exact switch sequence and the third-color record from 64M. Adding the two meters together gives an apparent common action of .909774. The running difference between cumulative energy and this slope times cumulative frequency has a [range of just .31910](twobatches-record.csv). This particular **summed** trace is compatible with constant action even at zero error. An unobserved pooled store of that capacity suffices. Choose an initial fill that shifts the running deficit into the capacity interval. The sign of the deficit determines which endpoint to use. This uses the [established storage range criterion](../WaveHistory/wheel-proof.md).

Keeping the meters separate overturns the conclusion. For each of the nonoverlapping 128-gate windows within a block, let $Y$ denote the energy paid out at one meter and $W$ the summed frequencies of the pulses physically sent to it. Even granting that meter the entire block error budget of .8192, a constant $c$ must satisfy
$$
 |Y-cW|\le1+.8192.
$$
In aligned window 6,804 (numbered from zero), one meter requires $c\ge.93035$ and the other $c\le.88499$. [These intervals](twobatches-windows.csv) do not intersect. The earlier failed upper certificate did not establish variation. This new lower check rejects a common value on the very same simulated record. The constraints must hold simultaneously under the deterministic budgets. This is not a statistical scan for an unusually large fluctuation under a fitted noise law.

## A smaller experiment with one meter

Send $k$ pulses at frequency 1 and then $m$ at $\sqrt2$, all to the same meter. Record total payments $Y_1,Y_2$ over both groups separately. Let $u=k$, $v=\sqrt2\,m$. Each group has a true action mean weighted by frequency. Let $\Delta$ be the second mean minus the first. Allow stored energy in $[0,K]$ and total absolute other flows and reading errors up to $e$ across both intervals. Count all launches, including zero payments and all recovery energy. No reset is needed between groups. Define
$$
 X=Y_2/v-Y_1/u,\qquad
 R=K(1/u+1/v)+e/\min(u,v).
$$
Then
$$
 \boxed{|X-\Delta|\le R.}
$$
Indeed if $s_0,s_1,s_2$ are the three fills, the storage contribution is $(s_1-s_2)/v-(s_0-s_1)/u$. It is largest when the middle fill is full and both ends empty. Negating this pattern gives the negative extreme. The whole remaining error allowance has its greatest effect on the smaller denominator. These are energy divided by angular frequency throughout.

Consequently $|X|>R$ rules out every common action. In fact the weighted standard deviation over the entire sequence is at least
$$
 \frac{\sqrt{uv}}{u+v}(|X|-R)_+ .
$$
This follows by retaining only the squared difference of the two group means in the decomposition of the variance. It bounds differences without any assumption on within-group noise.

## How many pulses are required?

To guarantee rejection against a true difference $\Delta=.249$ **even when the errors also oppose rejection under the alternative**, require $\Delta>2R$. The factor two is necessary for this two-total comparison in the specified model.

To prove necessity, describe the two measured slopes as a vector. For a positive contrast choose the extreme error vector $q=(-K/u,K/v)$ plus an error of magnitude $e$ in energy on the smaller denominator in the same direction. Its second component minus the first is $R$. Its negative is feasible as well. If $\Delta\le2R$, put $t=\Delta/(2R)$. The alternative slopes $(.83,1.079)$ minus $2tq$ are then equal to a positive common $c$. Choose errors $+tq$ on the constant model and $-tq$ on the varying model. Their measured slope pairs coincide. Each model can realize these stock changes by interpolation through its groups. All measured totals in this construction are positive. This statement permits unknown initial fills under the two hypotheses and arbitrary errors within the budget. A calibrated initial state or more resolved readings may improve separation.

With $K=1$, $e=.0001(k+m)$, [enumerating all positive allocations](twobatches-data.csv) gives

| Launches | First color | Second color | $2R$ at the best assignment | Guaranteed |
|---:|---:|---:|---:|---|
| 27 | 15 | 12 | .25154 | No |
| 28 | 15 | 13 | .24249 | Yes |

There is a quick check on the minimum without the search. By Cauchy–Schwarz, with $K=1$,
$$
 2R\ge 2\left(\frac1k+\frac1{\sqrt2\,m}\right)
 \ge\frac{2(1+2^{-1/4})^2}{k+m}.
$$
Even dropping the error allowance, this exceeds .249 at 27 launches or fewer. Direct substitution of 15 and 13 gives the strict separation at 28. Other allocations can also succeed at 28.

**Proposed rule.** At 15 plus 13 launches reject a common action if $|X|>.12124617$ in these units. Under the stated alternative even an adverse result has $X\ge.12775$. The margin is small. Only use this numerical rejection rule with actual capacity and absolute calibration, source and error limits at least this strong. The limits must include frequency uncertainty propagated into the contrast. A saturated or missing reading invalidates the comparison unless bounded. No probabilistic sample model is used. With larger errors, recompute the limit. At error .01 per launch the minimum becomes 32. With capacity two and the original error it becomes 55. These are model-specific guarantees, not feasibility claims for photon calorimetry.

Run **python3 -B twobatches.py**. The 64M sign stream uses seed 64013. The fitted ratio, prefix maximum with allowance and squared endpoint summary match the original within the registered tolerance. An independent [linear program](twobatches-lp.csv) searches for identical measured totals using two sets of feasible stocks and signed errors and a free common slope. The minimum capacity agrees with the analytical criterion to $10^{-8}$ across 189 comparisons. [Three common constants](twobatches-constant.csv) do not trigger rejection.

## What grouping sacrifices

A color-dependent response of the meter, drift in preparation, a missing event, or a wrong recovery model could mimic different actions. Calibrate with independent standards, exchange the order in a separate control and monitor dark intervals. A null test gives two compatible averages. For example, alternating equal deviations of opposite sign in an even group of equal frequencies preserves its total exactly. Neither a common amount on each trial nor universality follows. This is why [64M's randomized comparison](oneslope.md) remains useful for an upper bound.

The tested third color exposes one particular ripple. A different continuous positive function can agree at all three and depart elsewhere. The two-color example is a controlled counterexample and a way of testing a chosen alternative. No departure from quantum theory has been measured.

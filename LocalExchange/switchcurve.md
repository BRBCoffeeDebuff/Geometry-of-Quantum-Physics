# 67K · Which switch setting is worth testing?

[Index](README.md) · [Prior work and test design](switchcurve-protocol.md) · [Program](switchcurve.py) · [Data](switchcurve-data.csv) · [Finite blocks](switchcurve-finite.csv) · [Trials](switchcurve-trials.csv) · [Counts](switchcurve-counts.csv) · [Histogram](switchcurve-hist.csv) · [Replay](README.md#replay)

A bigger store makes it easier to postpone a bill, so the direct records do less to distinguish the models. In the [one-switch test](paidchoice.md) it helps to send more light through the mixer. With one unit of storage at each lamp the best long-run choice is about **23.82% direct** for our source. The original one-third choice gave almost no margin in a short block.

The useful part of the geometry is that we can tell in advance when turning the knob cannot help. With half-unit stores and 95% absorption, the long-run separation fails at **every** switch probability for the specified source. With the primary .99 absorption, a store of two units also defeats this comparison.

![A point outside a circular arc indicates possible separation. The optimal direct fraction falls as storage grows.](switchcurve.png)

## A picture that replaces the scan

Keep all the [67J requirements](paidchoice.md), including real payments, no income at idle receivers, independently chosen settings after the fields are fixed, calibrated linear optics and at most one incident payment unit on average. Keep the same source and receiver behavior while choosing how often to read each arrangement. Define
* $s$ as the probability of a sole direct report **given a direct gate**, with A and B equally likely,
* $b$ as the bright report probability **given mixing**, including coincidences,
* $a=s\,c(K)$, where $c(K)$ is the [67H long-run common energy bill per sole direct mark](equalfeed.md#relation-to-the-earlier-two-store-walk) for independent fair marks.

For $m=\lfloor2K\rfloor$ and $\theta=2K-m$, the bill is
$$
 c(K)=\tfrac12\left(1+\frac{1-\theta}{m+1}+\frac{\theta}{m+2}\right).
$$
The direct rate in the plot is $a$, already discounted for storage. The expected long-run score above the optical bound is
$$
 G(p)=p a+(1-p)b-\frac{1+\sqrt{p^2+(1-p)^2}}2 .
$$
Set $X=2a-1$ and $Y=2b-1$. Twice the margin is the dot product of $(X,Y)$ with $(p,1-p)$ minus the length of $(p,1-p)$. Its direction sweeps the entire first quadrant. Thus some choice works exactly when
$$
 (X_+)^2+(Y_+)^2>1.
$$
Indeed the negative components cannot help. Cauchy–Schwarz gives necessity and choosing the direction of the positive part gives sufficiency. This is the [ordinary circle criterion from two projections](switchcurve-protocol.md), now in measured rates adjusted for the stores. Points inside the circle only mean this upper bound cannot reject the model. They need not be reproducible by a wave mechanism.

Maximizing the **difference of means** rather than a ratio gives a slightly different direction. Let $\delta=a-b$. For $|\delta|<1/2$ the maximum occurs at
$$
 p_*=\frac12\left(1+\frac{\delta}{\sqrt{1/2-\delta^2}}\right).
$$
Differentiate $G$. The derivative is $\delta-(2p-1)/(2\sqrt{p^2+(1-p)^2})$ and is strictly decreasing. Use $p=0$ for $\delta\le-1/2$, $p=1$ for $\delta\ge1/2$. These endpoint choices cannot give positive margins. For ideal independent photons $b=s=1$ and $c(K)>1/2$ for every finite $K$. A positive asymptotic margin remains, but tends to zero as the allowed capacity grows. There is no uniform finite precision guarantee over unknown capacities.

## How many gates make the change worthwhile?

Use the [previous primary photon model](paidchoice.md) with conditional sole probability $s=.98852018$ and bright probability $b=.98704395$. This includes missed events, two-photon contamination and false flags. These rates are predictions from a separate calibration. No switch bias was fitted to the simulated records.

| Capacity | Best direct probability | Best long-run margin | Margin at one third |
|---|---:|---:|---:|
| ½ | .31476 | .03268 | .03248 |
| ¾, held out | .27809 | .02047 | .01875 |
| 1 | .23817 | .00982 | .00502 |
| 1¼, held out | .21665 | .00514 | −.00184 |
| 1½ | .19388 | .00091 | −.00871 |
| 2 | .16457 | −.00353 | −.01694 |
| 4, held out | .10568 | −.00950 | −.03159 |

For $K=1$, the first sole direct payment costs zero common input, leaving one lamp empty and one full. After that there are only two kinds of fill. From unequal fills a fresh fair mark costs one or zero with equal probability, leaving unequal or both empty respectively. From both empty a mark costs one and leaves unequal fills. If $u_j$ is the probability of unequal fills after $j$ sole marks, then $u_1=1$ and $u_{j+1}=1-u_j/2$. The expected next bill is also $u_{j+1}$. Summing yields the expected bill at $k$ sole marks, including the empty record,
$$
 \mathbb E[P\mid k]=\tfrac23 k-\tfrac79-\tfrac29(-1/2)^k+\mathbf1_{\{k=0\}}.
$$
With $k$ binomial on $n$ gates at $q=ps$, and subtracting one initial unit at the bright lamp, the exact finite mean gap is
$$
 G_n(p)=G(p)+\frac{-1-7/9-(2/9)(1-3q/2)^n+(1-q)^n}{n}.
$$
This gives **.000562** at 192 gates with the optimized long-run control, compared with −.004237 at one third. The improvement alone is too small for the registered threshold. At 2,048 gates it gives **.008953** versus .004154. Increasing block length as well as retuning the switch matters.

## Independent checks and limits

The [long-run scan](switchcurve-data.csv) compares direct differentiation, numerical maximization with both endpoints and a uniform grid. Values agree within $10^{-8}$. A [separate recursion](switchcurve-finite.csv) on the ordered pair of energy stores agrees with $G_n$ within $10^{-9}$. For a mesh of width $h=2^{-19}$, the continuous maximum exceeds the best grid value by at most $h^2[1.5(n-1)+\sqrt2]/8$ apart from roundoff. This follows by twice differentiating the finite expression and bounding linear interpolation error. At 2,048 gates the long-run control is within $1.5\,10^{-9}$ of the numerical global maximum in value. At four gates the best value is negative and the long-run choice is suboptimal.

The primary [simulation](switchcurve-trials.csv) draws the setting and flag counts jointly, then generates the fair sole labels in order. Conditional on the number of sole direct marks these are independent fair bits. Other gates cannot change the common bill, so the compression is exact for this statistic. A separate 16-gate simulation generates every incident occupation and loss. [Pattern counts](switchcurve-counts.csv) use codes 0–3 direct and 4–7 mixed as in 67J. The [net amounts](switchcurve-hist.csv) include the starting bright allowance. No blocks were dropped.

At $K=1$, $p=.2381684768$, $n=2048$, the bound is .8990963. The predicted score is .9080494 and the simulated score over 200,000 independent blocks was .9080388 with standard error .0000108. For the preselected threshold .0046 above the bound and total adverse bias .0009, Hoeffding gives false rejection below .00419 and miss risk below .00849. The design would require **409.6 million launches** and the full systematic allowance corresponds to only about .10% of the input energy if spent entirely there. This precision is unverified. The simpler half-unit design in 67J has a larger margin and fewer launches if that capacity can be justified.

**Decision.** Use the circle to rule out uninformative settings before a run. The score still requires an independently calibrated ratio between source energy and spending at the receivers. It cannot set a universal action scale. The next useful question is whether an independent balance for outgoing and retained energy can supply that ratio without assuming a calibrated photon source.

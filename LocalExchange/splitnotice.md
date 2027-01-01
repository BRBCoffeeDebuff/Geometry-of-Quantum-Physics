# 79V · The price of knowing the next split

[Index](README.md) · [Prior work and test design](splitnotice-protocol.md) · [Program](splitnotice.py) · [Data](splitnotice-data.csv) · [Optimization](splitnotice-lp.csv) · [Trials](splitnotice-trials.csv) · [Conditional rates](splitnotice-rates.csv) · [Test](splitnotice-test.csv) · [Replay](README.md#replay)

**Tell the controller the next split a little earlier. The same answers now cost less energy to arrange.** Consider exactly two launches. Give the controller no notice before the first payment. Then tell it which interval contains the next splitter setting. Only after the link closes choose the exact setting inside that interval.

If there is just one interval the controller learns nothing. If there are two it learns which output will get more light. That single fact lowers the least mean crossing from 16.67% to **10.42%** of a pulse. Giving the exact setting in advance lowers it to **2.78%**. There is no influence from a future event here. We changed when the information was sent.

![When the controller has to satisfy fewer thresholds the final balance can stay closer to its old value](splitnotice.png)

| Equal intervals announced | Predicted minimum crossing | Simulated |
|---:|---:|---:|
| 1 | .16667 | .16628 |
| 2 | .10417 | .10384 |
| 4 | .06771 | .06745 |
| 8 | .04818 | .04796 |
| 32 | .03296 | .03278 |
| Exact number | .02778 | .02761 |

These are movements between stores in the [79U model](resetprice.md). A photon counter is not predicted to make any of them. The link is closed at both payments, the stores share a single reserve unit, and the split is an actual fraction on each classical launch. The response must match two independent ideal labels at every pair of splits, up to null sets.

## The optimal controller

Call the pad that just paid the winner. Let $s$ be its first incoming share. Given this first record its remaining energy is $y=su$ with $u$ uniform on $[0,1]$, since the initial stores were uniform complements. The winner's incoming share at the second launch will be $1-x$. To repeat it needs a post-transfer reserve $z\ge x$. Below $x$ the other pad must pay, above $x$ the winner must repeat. At equality either can pay. We require repeat probability $1-x$ for every second split. The first record merely reverses the ordering of the split intervals if the other pad won.

Suppose the threshold $x$ is known only to lie in $[a,b]$. Use
$$
 z=\begin{cases}
 y&u<a,\\
 u&a\le u<b,\\
 \max(y,b)&u\ge b .
 \end{cases}
$$
Move $z-y$ to the previous winner and let that pad pay at equality. For any $x$ in the specified interval, repetition occurs exactly when $u\ge x$ apart from null boundaries. This works even for the point interval $a=b=x$. The rules produce the same record for the same input draws across all precisions.

**Why no smaller mean works.** For $a<b$ the controller has to choose one distribution of $z$ for all interior thresholds. Its distribution function must equal $x$ there. Indeed the required repeat probability lies between $\Pr(z>x)$ and $\Pr(z\ge x)$, and one-sided limits remove any interior atom. Thus its quantile at rank $u$ must equal $u$ between $a$ and $b$, and be at least $b$ above that range. In the point case the upper $1-b$ fraction must be at least $b$. The [one-dimensional transport formula](splitnotice-protocol.md) bounds the cost below by the integrated distance between old and new quantiles. Pairing these ranks minimizes movement since uncrossing any two assignments cannot increase absolute distance. The displayed rule preserves the rank ordering and picks the closest allowed value at every rank.

For example, if $s=.3$, $u=.8$ and $x=.6$, the old balance is .24. Hiding the setting requires .80, a movement of .56. Revealing it permits .60, moving only .36. The pad repeats at equality. Under exact notice the simulated tie fraction is about 16.6%. Ignoring this boundary would change the experiment. Requiring strict excess makes this construction a limiting cost, approachable by arbitrarily small additional transfers for interior thresholds.

## Averaging the cost

For fixed $s$ the least mean crossing is
$$
 F_s(a,b)=\tfrac12(1-s)(b^2-a^2)+\int_b^1(b-su)_+\,du .
$$
For a uniform first split the winner's share has density $2s$ since a share $s$ wins with probability $s$ on either side. Its mean is $2/3$. In the second integral average first over $s$ up to $b/u$. The result at $u$ is $b^3/(3u^2)$, whose integral from $b$ to 1 is $b^2(1-b)/3$, including zero by continuity. Therefore a given interval costs
$$
 F(a,b)=(b^2-a^2)/6+b^2(1-b)/3 .
$$
For $m$ equal intervals, average at $a=(j-1)/m,b=j/m$. The first term telescopes and the sums of squares and cubes give
$$
 \boxed{ EM_{\min}=\frac1{6m}+\frac{1-1/m^2}{36}. }
$$
For exact notice integrate $F(x,x)$ over $x$ to get $1/36$. The limit is positive because quantities already held at the wrong pad still have to move. The formula need not hold for unequal announcement cells or a noisy reported midpoint.

## An attempt to break it

Treating a coarse interval as if its midpoint were the actual setting saves energy but fails the required probabilities. With two intervals it repeats on only .38143 of the simulations and misses a conditional rate by .247. Drawing a fresh balance succeeds but costs .33324. The correct controllers agree on every simulated label. This pairing is by design, not independent evidence from multiple runs.

Run `python3 -B LocalExchange/splitnotice.py` with [pinned versions](README.md#replay), seed 79022. The integrals agree within $10^{-8}$. A second calculation uses linear programs to enforce only a finite grid of threshold probabilities with flexible tie assignments. The largest discrepancy across cases falls from .06242 at eight intervals to .00391 at 128. This is the discretization error of that optimization. The [rate checks](splitnotice-rates.csv) use ten subintervals of the second split per first outcome on 500,000 simulated pairs. Grid refinement and sampling are separate.

## Test and limits

In two programmable copies repeat the same inputs and initial balances, with only the timing of the second command changed. Randomize order, isolate the unannounced settings, check actual sufficient payments, tie handling, transit times and the energy of the controls. Record both labels, any failures and both directions of crossing on every run. Missing or spurious payments would challenge implementation of this particular law even if the crossing statistic were correct. At 4,000 independent pairs of experiments, reject zero mean difference if hidden minus announced crossing exceeds .07 in the sample mean. With individual traffic in $[0,1]$ and total directional error .008, Hoeffding on differences in $[-1,1]$ gives [size below .00046 and miss below .00061](splitnotice-test.csv) for a target of $5/36$. This compares two specified programs, without assuming every real controller is optimal.

Ordinary quantum optics predicts independent outputs for these two independently prepared photons with isolated recovered detectors. The optical split and timing of a separate message to a classical store need no change to that prediction. The message changes the control problem only. **The low cost pays for one pair.** The final balance need no longer be uniform. Reusing this calculation over a long train without accounting for that change could seriously understate the cost.

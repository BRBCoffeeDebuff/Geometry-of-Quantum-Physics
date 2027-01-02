# 91S · What an early deposit costs

[Index](README.md) · [Prior work and test design](firstamount-protocol.md) · [Program](firstamount.py) · [Data](firstamount-data.csv) · [Rotations](firstamount-rotations.csv) · [Power](firstamount-power.csv) · [Replay](README.md#replay)

**Suppose a load should eventually receive either one unit or zero.** Halfway through the signal you may already have evidence favoring one. Guessing half a unit is sensible in some circumstances. Actually delivering it is risky if you can never take it back.

Consider the two equally likely patterns
$$
 H=(1,1,1,1)/2,\qquad L=(u,\bar u,-u,-\bar u)/2,\qquad u=e^{i\pi/3}.
$$
One excitation occupies the four slots. Only the first two are available when the receiver posts a number. The whole patterns are orthogonal, so the receiver could simply wait and identify them perfectly. We compare the **same early squared error** under three different promises.

| Required service | Least early mean squared error |
|---|---:|
| Just estimate the eventual target | .15625 |
| Still identify the signal perfectly at the end, allowing corrections either way | .18750 |
| End with exactly the right amount and never withdraw any | .31250 |

The third error is exactly twice the first for **every** binary pair in this model. The middle requirement has a separate cost. Turning an initial estimate into a record can damage the later comparison.

![Three early errors and the effect of a refund on the amount comparison](firstamount.png)

This is a programmed load test. Supply and audit the energy for the load separately. Zero and one can represent two calibrated settings above a common baseline. With physical separation $\Delta$, squared errors in this note are multiplied by $\Delta^2$. Neither the slot patterns nor the proof predict that value. An unknown common action cannot be determined by the ratios alone.

## A bound without a perfect final reader

Let $Y$ be one on H and zero on L. Write $A$ for the early amount and $B$ for the final amount, with $0\le A\le B\le1$. Scores are
$$
 R=\mathbb E(Y-A)^2,\qquad F=\mathbb E(Y-B)^2 .
$$
Keep silent attempts. The receiver starts independently with no preparation tag. It can store a quantum state. Each possible full signal is a pure one-excitation wave, their inner product is zero and each has probability $P$ in modes already received. Put $r=1-P$. For $0<P<1$ let $c$ be the absolute overlap of the **normalized** received parts. Choose phases so the early inner product is $Pc$. The later parts then have inner product $-Pc$, so $Pc\le r$. Set $S=r+Pc^2$.

For any $\lambda\ge0$ put $\gamma=1+\lambda$. Monotonicity and positivity on the low trials imply
$$
 R+\lambda F\ \ge\ \tfrac12\big[\mathbb E_H(1-A)^2+\gamma\mathbb E_L A^2\big]
 \ \ge\ \boxed{\frac{\gamma S}{2(1+\gamma)}} .
$$
The second step is an application of [established binary quadratic estimation](firstamount-protocol.md). Here is a short proof. Restricted to the early modes each input is a mixture of vacuum with mass $r$ and a pure wave with mass $P$. For a lower bound reveal this component. For the pure pair let $\alpha_j,\beta_j$ be the probabilities of early record $j$. Minimization over the posted number gives $\alpha_j/(\alpha_j+\gamma\beta_j)$. The minimized weighted loss before the prior factor is
$$
 \gamma\sum_j\frac{\alpha_j\beta_j}{\alpha_j+\gamma\beta_j}
 \ \ge\ \frac{\gamma(\sum_j\sqrt{\alpha_j\beta_j})^2}{1+\gamma}
 \ \ge\ \frac{\gamma c^2}{1+\gamma}.
$$
The first inequality is Cauchy–Schwarz, the second follows by applying it to each measurement effect. Sums can equivalently be integrals of densities against the sum of record laws. Vacuum gives the same formula with $c=1$. Equality for estimation alone is the standard optimal two-outcome measurement with the tilted prior. At $\lambda=0$ use the basis of the difference of the two projectors and report the posterior, or .5 for vacuum.

Optimizing the displayed bound in $\lambda$ gives $R\ge S/4$ for all $F$ and, for $0\le F\le S/8$,
$$
 R\ge\frac{(\sqrt S-\sqrt{2F})^2+2F}{2}.
$$
The curve relaxes the cost of preserving the last decision. For $0<c<1$ and $\lambda>0$ equality in the weighted bound is impossible. Vacuum would always post $1/(1+\gamma)$. Any pure-wave contribution to that same value would need $\alpha=\beta$ by posterior optimality, but the equality ratio $\sqrt{\alpha\beta}/(\alpha+\gamma\beta)=c/(1+\gamma)$ precludes that. Thus this early branch contains only the later waves. Equality in the first step requires final 1 on H and the unchanged early value on L there. Their later waves have nonzero inner product, making perfect separation impossible. This is a failure of proposed saturation. It does not give a quantitative gap by itself.

## The two exact promises

**No final error and no withdrawals.** The infinite penalty limit gives $R\ge S/2$. Attain it by detecting the part of the early H wave perpendicular to early L. Transfer one on that outcome only. The chance on H is $P(1-c^2)$. All other early amounts are zero. Keep the remaining amplitude coherent with the still arriving wave. The accepted branch has zero overlap across labels, so the two remaining full inputs are still orthogonal. Finish by paying any missing amount on H. This proves the factor two. If nothing has arrived the risks are $1/4,1/2$. With both complete orthogonal inputs they are zero.

**Preserve the final label.** For each early record with amount $a$ let $v$ be its probability on vacuum. A perfect later label requires zero conditional inner product, since a physical operation cannot perfectly separate a nonorthogonal pair. The later waves contribute $-Pc\,v$, so the early pure-wave contribution must cancel it. Consequently $\sqrt{\alpha\beta}\ge c v$ on every record. The contribution to twice the early risk is at least
$$
 v\{r[(1-a)^2+a^2]+2Pc\,a(1-a)\}\ \ge\ v(r+Pc)/2.
$$
This uses the arithmetic–geometric mean bound on $P[\alpha(1-a)^2+\beta a^2]$ and $Pc\le r$. Sum over records. The resulting $(r+Pc)/4$ is attained by the symmetric unambiguous measurement on the arrived wave. Map each early signal to its own definitive port with probability $1-c$ and a common retained mode with probability $c$. The Gram matrices match. Keep the retained mode and vacuum in the **same** unresolved branch, post .5 there, and recombine with the late pieces to identify the signal. Returning .5 on unresolved low trials requires a withdrawal. In particular, counting vacuum separately would spoil this construction.

## A measured comparison

For the four-slot preparation $P=c=.5$. Use the [registered test](firstamount-protocol.md) of $R+3F\ge.25$. Read the same load after two and four slots. Measure all energy entering and leaving it, and distinguish a real absence of payment from a lost log. Use the measured amount on silence, charge four on corrupted logs, and retain double, recovery and timing flags. Calibrate slot overlaps, missing early information, multiphoton contamination, stray control signals, baseline and resolution. An independently bounded total adverse change of .004 permits rejection below .21688418 on 50000 independent launches at one-sided risk .005. If an allowance cannot be certified, the comparison is inconclusive.

The [withdrawal control](firstamount-power.csv) pays .5 on the unresolved outcome then corrects it either way. It failed the monotonic comparison in every one of 20000 simulated experiments at .5% lost logs and none at 1%. This rate models lost records, independent of detection efficiency. A receiver handed a noiseless complex field can tell the two patterns apart in two slots. Standard one-excitation quantum optics gives exactly the stated limits with the allowed memory. No heat transfer is inferred from a port count.

Run **python3 -B LocalExchange/firstamount.py** in the [pinned environment](README.md#replay), seed 91019. The [independent optimization](firstamount-rotations.csv) searches a real rotation after choosing real coordinates for the pair. The other checks use complex random input bases and construct unitaries by polar decomposition, then check late orthogonality directly. All 78 pairs and 312 weighted comparisons passed at $10^{-8}$. These are mathematical and numerical checks.

**Decision.** Estimation, preserving information and making a permanent payment have different costs. The two endpoints are exact. An intermediate accuracy requirement needs a model of how the early decision affects the later one.

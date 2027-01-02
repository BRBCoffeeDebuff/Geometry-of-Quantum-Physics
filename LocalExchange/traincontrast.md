# 82F · What long trains forget

[Index](README.md) · [Prior work and test design](traincontrast-protocol.md) · [Program](traincontrast.py) · [Data](traincontrast-data.csv) · [Aggregate](traincontrast-aggregate.csv) · [Precision](traincontrast-power.csv) · [Trials](traincontrast-trials.csv) · [Replay](README.md#replay)

One strong pulse and two weaker ones can carry the same total action. Does a meter that adds up everything at the end of the day care which it received?

**It cares if the noise per unit is different.** It can miss other changes almost completely. In a simulation two meters that differed by 0.10 in total variation on one pulse differed by only 0.00070 on the sum of 2,048 independent pulses. Even the best test of that one total has lost most of the information.

![Two measures of train response. Noise per action survives aggregation while two different matched-noise laws approach each other.](traincontrast.png)

The comparison below turns the key noise assumption of [82C](oneturntwice.md) into a bounded measurement. It does **not** derive that assumption from geometry.

## A test using totals

At a common angular frequency prepare a sequence of $n$ independent sharp pulses of action $x>0$, with the same single-pulse left amounts in law $0\le Y\le x$. Let $S$ and $S'$ be the left sums from two independent repetitions. Fix one reference action $s>0$. Keep the arrivals independent even when the final meter is allowed finite storage. Define

$$
 C_n(x)=E\cos\left(\frac{S-S'}{\sqrt{nxs}}\right),\qquad
 g(x)=\frac{\operatorname{Var}Y}{x}.
$$

The denominator has units of action. The cosine is evaluated numerically on the two readings. It does not presume an optical phase coupling. Then

$$
 C_n(x)\longrightarrow e^{-g(x)/s}.
$$

Compare trains of pulse sizes $x,y$ with numbers chosen to make $nx$ and $my$ nearly equal. For example round $nx/y$ to the nearest integer and normalize by each actual total separately. This works even for incommensurate sizes. Equality of the limiting contrasts for every such pair is **equivalent** to constant noise per unit. Requiring the larger pulse to have at least as high a limiting contrast is equivalent to the monotone noise condition of [82C](oneturntwice.md). Equal per-unit noise is a stronger requirement. The contrast ignores mean offsets, so calibrate those independently.

### Proof and error

Independence gives $C_n=r^n$, where $r=|E\exp(iY/\sqrt{nxs})|^2\in[0,1]$. This is the cosine mean for one independent difference $D=Y-Y'$ at the same scale. Put $\alpha=g(x)/s$. Since $ED^2=2xg(x)$ and $D^4\le x^2D^2$, the quadratic and quartic bounds on the cosine give

$$
 1-\alpha/n\le r\le1-\alpha/n+\frac{\alpha x}{12n^2s}.
$$

Compare with $1-\alpha/n\le e^{-\alpha/n}\le1-\alpha/n+\alpha^2/(2n^2)$. Raising two numbers in $[0,1]$ to the $n$th power costs at most $n$ times their difference. Hence

$$
 |C_n-e^{-\alpha}|\le n^{-1}\max(\alpha x/(12s),\alpha^2/2).
$$

If each settled output differs from its train's incoming left sum by at most a fixed inventory width $W$, add at most $2W/\sqrt{nxs}$ by Lipschitz continuity. This requires all energy flows counted, as in [81Z](stillcurve.md). The storage cost can decay more slowly than the train error. Noise of order $\sqrt n$ in the two measurements cannot be ignored. A stable equal starting charge allows a sharper bound from the range of the final difference.

### Two tempting inferences fail

**Exact matching of totals can be too weak.** Permit sharp preparations built of independently routed pieces of sizes 1 and $\sqrt2$. Equality of sums fixes both multiplicities. Consequently any two trains of identical total give the very same aggregate law even though $g$ on the two individual pieces is $pq$ and $\sqrt2 pq$. Comparing nearly equal large totals tests more. In these units $p$ is the split fraction and $q=1-p$. No continuous set of source amounts was assumed.

**A common noise reading does not fix the distribution.** Start at $p=(3-\sqrt5)/2$. Change the probabilities of zero through three small-arm units for a three-unit pulse by $0.025(-1,3,-3,1)$ as in [82C](oneturntwice.md). This preserves the mean, variance and maximal lattice span. The two summed laws approach each other in total variation by the [discrete central limit theorem](traincontrast-protocol.md), comparing each to the same discretized normal. Their third raw moments per individual pulse differ by 0.15. The [convolution table](traincontrast-aggregate.csv) shows the loss of discrimination. Such an aggregate comparison cannot replace the two path histograms. In the opposite direction, a single common random switch across a train can masquerade as a different elementary amount. Independence of preparations and their responses is essential.

## A finite comparison

Send 128 sharp one-unit pulses or 64 sharp two-unit pulses. Use $s=0.25$ in those units and the fraction above. Two independent unit routes per double pulse give the same contrast 0.388564 as the single-unit train, exactly by binomial convolution. One indivisible double sent left with probability $p$ gives 0.150050. A noiseless continuous wave predicts one for both. Standard number-state optics with vacuum at the second port predicts the independent unit law, as do independently routed classical equal pieces. In a real optical setup match pulse bandwidth and mode coupling. Check dark actions, recovery time, gain, state purity and lag independently. Keep all trials including unresolved sums, with their possible scores in $[-1,1]$.

Use the single-minus-double contrast. Allow systematic uncertainty 0.01 per mean, including storage. The primary [midpoint test](traincontrast-power.csv) rejects equal response above 0.11925690 at 1,870 independent sets of four trains. After both bias allowances the separation is 0.19851. A score difference in $[-2,2]$ gives a Hoeffding bound below 1% in each direction. Calibration failure needs its own budget. [Simulated trials](traincontrast-trials.csv) at seed 82006 reject the linked-slot control as well as the one-double model. A rejection cannot distinguish those causes. [Direct convolution and Fourier checks](traincontrast-data.csv) agree within $10^{-10}$ through the held-out lengths. Run `python3 LocalExchange/traincontrast.py`.

**Decision.** The apparent explanation by forgetting temporal labels has relocated the assumption. If the entire distribution is unchanged under truly independent subdivision to arbitrarily weak sharp inputs, [64F](hardcap.md) already proves determinism. A new route should test what happens to the *independence* of two time slots under a reversible mixing of the wave, before imposing any output equivalence. The record above corrects the second author's omission from the initial search entry.

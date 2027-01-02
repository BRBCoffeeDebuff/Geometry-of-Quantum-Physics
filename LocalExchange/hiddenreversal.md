# 90X · Reversals below the smallest loss

[Index](README.md) · [Prior work and test design](hiddenreversal-protocol.md) · [Program](hiddenreversal.py) · [Data](hiddenreversal-data.csv) · [Lists](hiddenreversal-check.csv) · [Trials](hiddenreversal-trials.csv) · [Power](hiddenreversal-power.csv) · [Replay](README.md#replay)

**An undetected reversal can be frequent on a very small range of settings.** Imagine a lamp that flickers between yes and no while its share lies in a narrow band. Randomize where the band starts. With suitable preparation, every lossless split gives exactly the one-photon table. Every test that diverts at least the width of the band to a dump can also pass exactly. The individual instructions can still reverse in every trial.

But varying the discarded fraction at random does give a quantitative guarantee. Suppose lossless trials average exactly one click, and the random-loss experiment below gives a double rate of .0001. Within the stated local model, choosing the best common cutoff for each hidden draw makes at most **1% of the answers wrong** averaged over a fair choice of lamp and a uniform local division. It says nothing that strong about any single prescribed division.

![A hidden interval of reversals and examples approaching the exact square root bound](hiddenreversal.png)

## What a laboratory can ask

Use the [same local input premise as 90W](missingstep.md). Take jointly measurable responses. Include all private and common randomness before drawing the test. Reproduce each local pulse including any phase reference, waveform and timing available to its detector. The two functions $A(x),B(y)$ take values zero or one. The local fractions are $x$ and **$1-y$**. Correlated responses are allowed through the prior information. Neither reader knows the partner's setting.

* For a full split take $x=y$ uniform on $[0,1]$. Record the mean number of clicks $M$ including both in a double.
* Independently draw two uniform numbers, sort them as $x<y$, and send $y-x$ to the dump. Let $C$ be the unconditional double probability in this second experiment.

For each draw of the hidden instructions choose the best cutoff $t$. Compare $A(x)$ to $1_{\{x>t\}}$ and $B(x)$ to $1_{\{x<t\}}$ on the common coordinate. Let $D$ be the expected **sum** of the two integrated absolute errors. Then
$$
 \boxed{D\le 1-M+2\sqrt C.}
$$
No monotonicity, energy payment, steady sensitivity, or independently fluctuating thresholds are required. This is a property of any local fraction-only explanation, conditional on one existing. It does not verify the marginal probabilities of any particular source.

## Area proof

For one instruction pair write
$$
 U(t)=\int_0^t A(x)\,dx,\quad V(t)=\int_t^1 B(y)\,dy,\quad
 r=\min_{0\le t\le1}(U(t)+V(t)).
$$
The minimum exists by continuity and is measurable by taking the infimum on a countable dense set. The sum counts the false positives for that cutoff. Since the ideal two lists total one after integration, the smallest summed discrepancy is $1-U(1)-V(0)+2r$.

The conditional double probability in the sorted experiment is twice the area
$$
 \int_0^1 V(x)\,dU(x)\ge\int_0^1 (r-U(x))_+\,dU(x)=r^2/2 .
$$
Use $U(1)\ge r$ in the last step. Average and apply Cauchy–Schwarz to $r$. This is the elementary triangle under a cumulative error curve, related to [pair ranking and threshold tests](hiddenreversal-protocol.md).

If the smallest nonzero diversion is $\delta<1$, draw uniformly in the remaining triangle $y-x\ge\delta$ and call its double rate $C_\delta$. Replace $V(x)$ by $V(\min(1,x+\delta))\ge V(x)-\delta$ and account for the triangle area. This gives
$$
 D\le1-M+2\delta+2(1-\delta)\sqrt{C_\delta}.
$$
The coefficient of the resolution term is a guarantee, with no optimality claim.

**Zero error.** If $M=1$ and $C=0$, almost every instruction agrees with a threshold for almost every local argument. If furthermore the measured first marginal is $x$ almost everywhere, the cutoff is uniform by the one-sided limits of its distribution function. This conclusion concerns product measure. If the exact one-photon table is required at every pair, comparison with a countable dense set also fixes each prescribed input almost surely. A single null set covering every real input does not follow for arbitrary measurable lists.

## Why the square root cannot be improved

Choose $h=1/(2m)$ and divide the unit interval into $m$ blocks of length $2h$. Pick a block uniformly and let $T$ be uniform on its first half. The paired points $T,T+h$ have uniform mixture. Set $A$ to zero below $T$ and one above $T+h$. In between, alternate zeros and ones in $2k$ equal cells, choosing the first bit fairly. Set $B(x)=1-A(x)$. Endpoint conventions on a fixed draw are immaterial to the probabilities.

For each $x$ the mean first answer is exactly $x$. In fact, conditional on $T$, its mean equals that of choosing between the two thresholds fairly. All full records are exact. A double requires both arguments inside the same window, so **every** loss setting with gap at least $h$ gives the exact single-photon table. For $k\ge2$ every list has a reversal. Any positive resolution floor admits such a choice of $h$.

In the window the two possible orders give $k(k+1)/2$ or $k(k-1)/2$ pairs of cells with an earlier one and a later zero. Cell width is $h/(2k)$. The minimum number of wrong cells in one list is $k$ or $k-1$, by scanning the cut past each alternating pair. Hence
$$
 M=1,\quad C=h^2/4,\quad D=h(1-1/(2k)).
$$
Thus for perfect full records the coefficient two is sharp in the limit, and a linear bound in $C$ is impossible. This also explains why passing a continuum of full splits alone cannot pin down the rule.

## A finite statistical certificate

Use 20000 independent attempts per family. Estimate $1-M$ conservatively by bounding the full blank probability above, since $1-M=P_{00}-P_{11}$. Use one-sided Clopper–Pearson upper bounds for that probability and $C$, each at risk .0025. Treat every missed full observation as a blank and every missed loss observation as a double. Certify $D\le.10$ only if the first bound plus twice the square root of the second plus .005 for independently verified error is at most .10. Validate the sampling law, repeated input fidelity, optical isolation, late gates, background and recovery. A minimum attainable loss must be included using the corrected formula. The power table uses the full triangle.

Standard linear optics puts one photon in the three outputs with probabilities $x,1-y,y-x$ and forbids doubles in the absence of noise. For the [forecast](hiddenreversal-power.csv) use vacuum, one or two incident photons in the same mode, independent efficiency and dark probability per recovered counter. For any subset with combined share $q$ of $j$ measured ports, silence has probability $(1-d)^j\sum P_n(1-\eta q)^n$. Subtract to obtain all patterns, as in 90W. Average over the uniform triangle using $\mathbb E[x]=1/3,\ \mathbb E[x^2]=1/6,\ \mathbb E[x(1-y)]=1/12$. At 99% efficiency in the listed scenario the median certificate is .0724. At 95% in the noisier case it is .1450, insufficient. There were 5000 binomial forecasts per condition. The target concerns integrated discrepancy and differs from 90W's fraction of globally ordered grid lists.

Run **python3 -B LocalExchange/hiddenreversal.py** in the [pinned environment](README.md#replay), seed 90024. Direct cut minimization and triangle sums for every pair of lists through six cells and 1500 additional longer pairs checked the bound to $10^{-8}$. Separate simulations use 200000 random physical settings per case with standard errors in the [trial table](hiddenreversal-trials.csv).

**Decision.** The calibrated continuum can force the threshold representation in an averaged sense. A finite loss floor permits hidden fine structure even with perfect probabilities at all accessible settings. This result constrains the form of a selection rule without deriving a unit of action.

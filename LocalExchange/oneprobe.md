# 74I · One reading per launch can test an unknown amount

[Index](README.md) · [Prior work and test design](oneprobe-protocol.md) · [Program](oneprobe.py) · [Data](oneprobe-data.csv) · [Grid](oneprobe-lp.csv) · [Quadrature](oneprobe-quadrature.csv) · [Launches](oneprobe-launches.csv) · [Controls](oneprobe-controls.csv) · [Saturation](oneprobe-saturation.csv) · [Power](oneprobe-power.csv) · [Trials](oneprobe-trials.csv) · [Replay](README.md#replay)

**A single reference light can replace three successive probes of the same stored pulse.** On some launches choose one random strength. On others add two or three independent random strengths, each with a random sign. Use the resulting setting once. A negative sign reverses a turn. Keep a separate average for each type.

One simulated source sends a single positive size on 45% of launches. Another sends either of two different positive sizes, neither equal to the first, with an overall active fraction of 70.3125%. Both give **7.5%** and **11.25%** on the first two tests. Only the last test distinguishes them, at 13.125% and 13.8%.

![Two sources with matched first and second rates and different third rates. Another pair consisting of whole or split deliveries becomes hard to distinguish at high gain.](oneprobe.png)

Three exact averages suffice for this apparatus to test whether there is just one active size and only one occupied port per nonempty launch. Two of these averages already estimate the candidate size in phase units and the active fraction. Believing those estimates without testing the third can be badly misleading.

## Remove the two-launch requirement

Use [74G's random selection](twochords.md) of the left deposit, the right deposit or their sum, independently and equally often in probability. Let $X$ be this nonnegative energy times a fixed positive phase gain. Take the **same** gain for each port, additive on the sum. For each draw take a strength with density $3(1-s)^2$ on $[0,1]$ and a fair random sign. Call the signed draw $T$. From [74H](randomdial.md),
$$
 K(x)=\mathbb E_T e^{iTx}=6(x-\sin x)/x^3,\qquad S(x)=1-K(x)=2D(x).
$$
Use $K(0)=1$. The response $S$ increases strictly from 0 toward 1, with no upper limit on $X$. The stored preparation must be independent of which probe is selected.

For $j=1,2,3$ read the probability $R_j$ of the reference difference output with strength $T_1+\cdots+T_j$. Each type takes its own launches. The maximum absolute setting is three. Independence of the signed draws gives
$$
 R_j=\mathbb E\left|\frac{1-\exp(iX\sum_{k=1}^jT_k)}2\right|^2
     =\tfrac12(1-\mathbb E K(X)^j).
$$
This is just multiplication of characteristic functions. A quantum reference coupled to commuting meter observables gives the expression by taking the trace over their joint spectral measure. A classical random phase gives it by ordinary interference. No pair of independent stored amounts or nondestructive second read is necessary. One measurement per launch still needs many launches.

If repeated probing is available, the probability that all $j$ independent probes fire on the same unchanged reading is $\mathbb E S(X)^j/2^j$. The two implementations recover the same three moments, at different precision costs. The [literature screen](oneprobe-protocol.md) records both techniques and the known geometry of binomial mixtures.

### Exact statement

Write $S=S(X)$, $K=1-S$. For $R_1>0$ put
$$
 u=R_2/R_1-1,\quad r=1-u,\qquad
 H=R_3+R_2-R_1-R_2^2/R_1.
$$
We have $0\le u<1$ and
$$
 H=\min_{0\le t\le1}\left[R_3-(1+2t)R_2+(2t+t^2)R_1\right]
   =\frac12\mathbb E\big[S(K-u)^2\big]\ge0 .                    \tag{1}
$$
Indeed $2R_1=\mathbb ES$, $2(R_2-R_1)=\mathbb E SK$ and $2(R_3-R_2)=\mathbb E SK^2$. Completing the square gives (1). This is the familiar variance identity applied after weighting by $S$. A blank has zero weight.

**Equality** is equivalent to the pooled reading having just one positive size almost surely. Strict monotonicity forces that size to be $x_*=S^{-1}(r)$. As both individual amounts and their sum are sampled with positive probability, the only possible records are blank or one full amount on a single port. Conversely these records give $H=0$. If $R_1=0$, the preparation is silent. At nonzero equality the probability of a nonempty launch is
$$
 p=\frac{3R_1}{r}.
$$
This follows because two of the three selectors see the active amount. An apparent $p>1$ contradicts the proposed interpretation. When $H>0$ the formula need not give the actual active fraction. No destination bias follows from the pooled rates. With a separate mean energy $M$ and angular frequency $\omega$, exact equality would give action $M/(p\omega)$ at the contacts. There is no reason here for this to be the same across frequencies.

### A matched rival

A has $S=.5$ at the nonzero amount, whose base phase is 3.705536. B gives $S=.2$ or $.8$ on exclusive deliveries with unconditional probabilities .5625 and .140625. The rest are blank. After the three-way choice both have first two moments of $S$ equal to .15 and .075. Their third moments are .0375 and .051. The apparent active fraction is .45 for both. The residual $H$ is zero or .00675. Linear programs matching the first two moments on grids of positive response levels with denominators 17 through 513 approach the theoretical minimum .0375 from above. The final minimum is .03750014. This comparison refutes sufficiency of the first two rates for these choices of probe.

## What is stable?

For $b,\delta>0$,
$$
 \Pr(S\ge b,\ |S-r|\ge\delta)\le\frac{2H}{b\delta^2}.
$$
There is also a direct limit on sharing in phase units. Suppose both port amounts in those units are at least $h>0$. Then either the smaller is at most $2x_*/3$ or the sum exceeds $4x_*/3$. At least one of the three choices has response at least $S(h)$ and differs from $r$ by at least
$$
 d=\min\{r-S(2x_*/3),S(4x_*/3)-r\}>0.
$$
Thus the probability both exceed or equal $h$ is at most $6H/[S(h)d^2]$. This requires the population values. With data one must propagate simultaneous limits on $H$ and $r$. If $r$ is near either endpoint the bound can be useless. Unlike [74H's difference probe](randomdial.md), this implementation compares transformed sizes, which become almost indistinguishable at high gain.

**Counterexample at fixed physical mean.** With probability .60 deliver one physical unit to one side, otherwise nothing. Compare with probability .40 of delivering 1.5 units split equally, otherwise nothing. Both means are .60. Both give a positive pooled reading with probability .40. Multiply energies by the same gain in both explanations. As it grows, $K$ tends to zero on every positive value. All three rates therefore approach .20 in both cases. At gain 100 the largest rate difference is .0000403. There are no distant exact returns to zero here. The response instead flattens out. The two active probabilities remain different and one source always splits its nonempty pulses. Retaining the identity of the chosen tag could preserve information that pooling loses.

### Assumption checks

* Resetting the stored reading independently between consecutive probes replaces its moments by powers of its mean. A and B then give identical repeated-read results. The implied active probability 1.5 exposes this particular error.
* A tag choice known to the source allows a different active fraction for each type. A preparation always splitting its active pulses can reproduce all three A rates by changing just this fraction. See the last three rows of [controls](oneprobe-controls.csv).
* Increasing the right-port gain by 30% for A gives $H=.000689$ despite whole pulses. The experiment tests the meter assumptions together with the amount rule. As in 74H, digitization requires its own error budget. Rounding a summed setting to the nearest interval of width $g$ changes any rate by at most $g\mathbb E X/4$ if the mean is bounded.

## Registered comparison

Use independent launches, draw the type after storage and interleave types. Include all blanks and bound missed trials, response asymmetry and gain changes. Require absolute rate biases at most .0001, including digital controls. At $n$ launches per type use simultaneous .999 Hoeffding radius
$$
 e=.0001+\sqrt{\log(6000)/(2n)} .
$$
Reject the whole single-size model only when (1) is positive even after decreasing measured $R_1,R_3$ by $e$ and increasing $R_2$ by $e$, then minimizing over $t\in[0,1]$. The coefficient signs guarantee a lower bound. No prior estimate of the size enters this rule.

At $n=2^{24}$ per type, **50,331,648 launches** in total, $e=.0006092$. For B, twice that radius from the true rates still gives a positive lower bound .001446. The power under the assumptions is at least .999. In simulations without bias all 20,000 B runs rejected, no A runs did. At 65,536 per type neither rejected. One can test smaller differences only with tighter calibration and enough samples. Non-rejection does not establish a common size.

The repeated alternative uses one batch of launches with three probes each. Its third all-fire probability here is .0046875 or .006375. It needs an unaltered stored reading. Its smaller binomial variance and the correlation among the three estimates change the sample budget, so the numerical power above does not apply to it. Direct individual energy readings are simpler where available. The single-read approach costs up to three times the phase strength of each simple probe and can require very accurate averaging. Its advantage is eliminating storage between probes.

Run `python3 -B LocalExchange/oneprobe.py` in a disposable copy. Seed 74009. Numerical arm quadrature through degree 64 agreed to $10^{-9}$. Independent direct trials used 262,144 per mode and met the five-standard-error plus .0001 tolerance. [Program and protocol](oneprobe-protocol.md) distinguish the simulated frequencies and the population argument.

**Decision.** Keep the one-read reduction for destructive readout. It provides no explanation for the formation of the deposit itself. Before seeking a more complicated model, check how much of the loss at high gain is simply due to discarding which tag was used.

# 68A · Fresh pulses and a prearranged aim

[Index](README.md) · [Prior work and test design](freshpulse-protocol.md) · [Program](freshpulse.py) · [Data](freshpulse-data.csv) · [Checks](freshpulse-check.csv) · [Trials](freshpulse-trials.csv) · [Risk](freshpulse-risk.csv) · [Replay](README.md#replay)

**A shutter that prevents the light source from learning yesterday's result does not make today's pulse independent of yesterday's.** A source could choose a direction once and hold it for eight launches. It could equally well draw a new direction every time. Both versions give the same statistics on the first launch. The chance of heating the same lamp eight times differs by a factor exceeding 70 in our control.

![First-launch and eight-launch comparisons. The dotted line bounds the less likely lamp under independent fields.](freshpulse.png)

## Independent fields restore a simpler rule

Keep [67Y's units, readout and response freedom](rayshare.md), including exact irreversible local payment of one unit on a hit, a unit of input every launch, arbitrary finite initial reserves, no outside supply or receiver exchange and total waste only. Use a finite list of orthonormal bases, with **fixed physical labels**. All modes see the same unitary. Each setting is selected with positive probability independently on every gate. Normalize each incident field to a trace-one coherence matrix $\rho_t$. Assume the sequence has a product distribution independent of the entire setting sequence. Its marginal laws may vary with $t$. The receivers may have memory.

For the independent target record with probabilities $p_{i|s}$ and the balance as blanks, let $w_P$ be the largest $p_{i|s}$ among all ports and settings associated with the same input projector $P$. Then **a simulation for all finite lengths exists exactly when**
$$
 \sum_P w_P\le1.
$$
For $m$ different binary bases and an equally mixed photon with absorption $\eta$, $2m$ rays each demand $\eta/2$. The boundary is $\eta=1/m$, including equality. In [67Z](bankswap.md) the wave could use previous settings and reached $2/m$ with fixed connections.

**Proof.** For each ray choose a maximizing setting and port. With that setting repeated for $n$ trials, receiving all $n$ units at that port requires total shortfall at most its reserve, bounded by $K$. This particular setting sequence has positive probability. The target conditional probability of the run is $w_P^n$. The distribution of the fields is unchanged under this conditioning. For $u>0$ write
$$
 f_{tP}=\mathbb E\exp[-u(1-\operatorname{tr}(\rho_t P))].
$$
Independence, exponential Markov and the arithmetic-geometric mean inequality give
$$
 w_P\le e^{uK/n}\left(\prod_{t=1}^n f_{tP}\right)^{1/n}
 \le e^{uK/n}\frac1n\sum_t f_{tP}.
$$
Now sum over rays. The common pulse laws in these different conditional experiments are essential. For $r\ge2$ distinct rays with largest absolute overlap $\gamma<1$, at most one fraction can exceed $(1+\gamma)/2$ by the two-projector bound in 67Y. Thus the sum is at most $e^{uK/n}[1+(r-1)e^{-u(1-\gamma)/2}]$. First take $n$ to infinity, then $u$ to infinity. The one-ray case is automatic.

Conversely draw the input ray independently with weights $w_P$ and discard any leftover probability through a never-paid preparation. Only a full arrival at a matching port can pay, with probability $p_{i|s}/w_P$ for positive weights. Dump the unused energy. This reproduces blanks as well as payments. This proof uses no lower bound on the probability of actually seeing a long constant-setting run. The finite test below avoids waiting for one.

## A comparison with random settings

Use two analyzers measuring the original pair of modes or their normalized sum and difference. Choose independently and fairly. Let the two A fractions be $(1+x)/2,(1+y)/2$. Here $x$ is the normalized intensity difference and $y$ twice the normalized real cross term, with $x^2+y^2\le1$. B has the complementary fractions. For one committed wave and random setting, average its shortfall exponential over the two lamps as well. The result is
$$
 \frac{e^{-u/2}}2[\cosh(ux/2)+\cosh(uy/2)]\le
 f=\frac{(1+e^{-u/2})^2}{4}.
$$
Use $x^{2k}+y^{2k}\le1$ for every $k\ge1$ and expand the coshes. Equality holds on an analyzer ray. This familiar circle calculation also appears in [67Y](rayshare.md).

Average over the eight positions and the pulse distributions. For **at least one fixed lamp** the time average of its shortfall moments is at most $f$. Assume the product law over these positions is repeated independently on each block. It need not be the same law at every position. As before, if one launch provides at most $A$ units on a passing audit and the initial reserve at each lamp is at most $K$, the probability that this lamp reaches $nh$ certified heat over $n$ launches and passes is at most
$$
 p_*=\exp\{u[n(1-h/A)+K/A]\} f^n .
$$
The necessary optical receipt events for the less favored lamp are independent across blocks. Thus its actual success count is bounded by a binomial upper tail even with memory in the readout. **Require both counts** to reach the cutoff. We do not need to identify which lamp is less likely. The conclusion fails if the pulse law can alternate its preferred lamp between blocks. The exact asymptotic theorem allows drift over all launches.

Use $n=8$, $A=1.002$, $h=.998$, $K=.5$, $u=5.3$. Record a success for each lamp reaching 7.984 on a passed audit. Keep all blocks including failed audits. Reject at 30 or more for **each** over 20,000 blocks. The less favored probability is bounded by .000758545. The photon comparison $I/2$ has independent .95 absorption and .001 vacuum and .001 pair probabilities per gate. Counting only clean single-photon runs gives at least $(.998\cdot.95/2)^8=.002550311$ per lamp, assuming valid audits, recovery and the heat lower bound. [Conditional risks](freshpulse-risk.csv) are below .000498 false and .001154 miss, using a union bound for misses. At $K=1$ or .75 absorption the design fails. Verify the energy ceilings, reserve, all modes, phases, meter bias and loss independently. A nominally isolated source cannot certify the product assumption.

## What fooled this test?

Use a common fair location for an initial half unit, independent of the source. At a full arrival that lamp pays and the reserve stays where it was. At an equal split the loaded lamp pays and the location flips. Aim the field along any one of the four rays uniformly. For a fixed lamp A, eight consecutive payments require every full arrival to be at A, and at most one split, which requires A to start loaded if it occurs.

* Fresh independent directions give probability $(1+n)/4^n=.000137329$ for $n=8$. There are $n$ possible positions for the split.
* Keep one random direction for the entire block without feedback. It must point at A for its own analyzer, a half chance. Now the probability is $(1+n/2)/2^{n+1}=.009765625$. The same holds for B.

Reset the hidden location fairly between independent control blocks and account for that preparation. The fixed direction violates the product hypothesis while preserving every single-launch input marginal. It would readily trigger the rejection rule. It also misses the independent photon sequence law by a wide margin.

[Field propagation](freshpulse-trials.csv), seed 68001, gave 64 and 3,874 runs to A respectively in 400,000 blocks. [Convolution](freshpulse-data.csv) bounds available receipts, including different distributions across launches. [Angle refinement and complex inputs](freshpulse-check.csv) test the extremum and common change of basis. Separate three-port tests with unequal demands match the constructed weights for a shared direction. All registered numerical checks passed.

**Decision.** The product theorem removes a physical switch at the price of a difficult source assumption. The finite test cannot answer the question of isolation alone. Next allow arbitrary prearranged correlations and ask whether half a unit of total storage suffices for the ideal two-basis sequence.

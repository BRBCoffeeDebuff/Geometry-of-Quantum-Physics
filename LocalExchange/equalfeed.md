# 67H · One surprise probe and the cost of a long record

[Index](README.md) · [Prior work and test design](equalfeed-protocol.md) · [Program](equalfeed.py) · [Data](equalfeed-data.csv) · [Thresholds](equalfeed-threshold.csv) · [Checks](equalfeed-check.csv) · [Failure](equalfeed-failure.csv) · [Scores](equalfeed-scores.csv) · [Simulation](equalfeed-trials.csv) · [Gates](equalfeed-probes.csv) · [Bills](equalfeed-bills.csv) · [Replay](README.md#replay)

Suppose a pulse can be made brighter whenever a bill is due. Can both paths always carry identical waves and still pay a realistic series of marks? Two arrivals gave a [limit of 82.84%](bothlight.md) with a half-unit store in each lamp. With sixteen gates the limit drops to **68.75%**, approaching **two thirds** for long records. The same store must serve a longer record at the same mean input per launch.

**One proposed test failed.** The minimum energy calculation below survives. The bounded readout from the two-gate test misses energy used to refill the store. The last section gives a counterexample to the registered rejection rule.

The bookkeeper's rule is short. Take half a unit for every gate with a sole mark. Add half whenever the next sole mark goes to the same lamp, even with quiet gates in between. For A, blank, A, B, B this gives $4/2+2/2=3$ units needed **on each arm**. Equal illumination of just 2½ units per arm cannot cover that particular record. It is the average over records that must fit the measured energy budget.

![The allowed reporting rate falls with sequence length. Repeats and alternation have different costs even though either can begin at a fair random lamp.](equalfeed.png)

## One calculation for an arbitrary store

Let each lamp start with $K$ units and retain at most $K$ after each gate. Each credited mark permanently spends one unit before the gate ends. There is no outside supply, but surplus light can be discarded. Count a double gate as zero credit without deleting it. This relaxation can only make payment easier. Perfect cancellation at a calibrated difference port implies equal incoming waveforms, including equal energy $p_t$ in each arm on gate $t$. The amount may depend on the full record. Let $P$ be the minimum of $\sum p_t$ on **one arm**.

Keep the two fills. On a credited mark at lamp $i$, supply $p_t=(1-x_i)_+$ to each arm, spend one from $i$ and clip both at $K$. When neither is credited supply zero. This minimizes every prefix total simultaneously.

**Proof.** For any interval of gates $(s,t]$ and either lamp, the number of its marks minus $K$ cannot exceed the common input on that interval. Write $A_i(t)$ for cumulative marks, $F(t)$ for cumulative common input and $F(0)=0$. Necessarily
$$
 F(t)\ge\max\left\{F(t-1),\,\max_{s<t,\ i}\{F(s)+A_i(t)-A_i(s)-K\}\right\}.
$$
These bounds suffice. With maximum retention, a lamp's deficit from full after each gate is the maximum of zero and its cumulative excess spending over income on any suffix ending there. This follows by clipping the running deficit below at zero. The interval bounds say that this deficit never exceeds capacity. The recurrence with equality takes the smallest feasible increment, exactly the rule above, since the right side is increasing in all earlier totals. Iterating the recurrence also expresses $P$ as the largest sum of positive bills $\max_i[A_i(t)-A_i(s)]-K$ on disjoint intervals. This version needs just the marks and the storage bound.

At $K=.5$ the first mark costs .5 and leaves its lamp empty and the other full. Blanks change nothing. The next mark costs one for a repeat and .5 for a switch. At zero capacity every mark costs one. For any $K$, $n$ marks all at A need $(n-K)_+$. A powered lamp or immediate reuse of the spent energy breaks these inequalities.

## How far this goes

For $n$ independent gates with probability $\eta$ of one mark, equally split between A and B, let $M$ be the number of sole marks. At $K=.5$ the expected number of repetitions conditional on $M$ is $(M-1)_+/2$. Therefore
$$
 \frac{\mathbb E P}{n}=\frac{3\eta}4-\frac{1-(1-\eta)^n}{4n}.
$$
With an **ensemble mean of one energy unit per gate averaged over the block**, the exact criterion for perfect cancellation in this class is $\mathbb E P/n\le1/2$. Necessity follows from the common input bill. For sufficiency draw the desired list before any test choice, use the minimum common supplies and add equal surplus to each arm to reach the prescribed mean. Aligned equal waves cancel, and surplus can be discarded. It is a construction for the direct record and the block-mean energy only. It does not prescribe the same power distribution at every time or a material cause of the marks.

| Store capacity per lamp | Two gates | 16 gates | 64 gates | Infinite-length limit |
|---|---:|---:|---:|---:|
| ½ | .82843 | .68750 | .67188 | .66667 |
| ¾ | 1 | .75123 | .71722 | .70588 |
| 1 | 1 | .82292 | .76823 | .75000 |
| 2 | 1 | 1 | .87500 | .83333 |

These are [maximal report probabilities](equalfeed-threshold.csv). For other capacities the finite calculation propagates the distribution of the two fills, dropping no trials. Adding an extra mark cannot reduce the minimum by the interval criterion. Coupling nested Bernoulli samples gives the monotonicity needed for the threshold search.

### Relation to the earlier two-store walk

Let $z=x_B-x_A$, initially zero, and skip blanks. Every mark changes $z$ by $+1$ for A or $-1$ for B, clipped to $[-K,K]$. Indeed when a top-up is needed, the marked lamp ends empty and only the other can spill. If no top-up is needed there is no spill. The size of the clipping correction is the energy spilled. Call the sum of the absolute corrections $H$. Summing the two ledgers gives
$$
 2P=M+H+x_A+x_B-2K .
$$
After the first lamp becomes empty, at least one lamp stays empty at every subsequent gate. Then $x_A+x_B=|z|$. Until then no top-up has been used and $|z|\le x_A+x_B$. Thus on any prefix $P=\max(0,(M+H+|z|)/2-K)$.

Writing $y=(z+K)/2$ yields precisely the reflected walk in [30Q](../Absorption/balance-proof.md) with complementary stores, start $K/2$ and absolute correction $H/2$. The resource has changed from between-lamp transfers to common illumination. For $m=\lfloor2K\rfloor$, $\theta=2K-m$, [the established uniform stationary law and interpolation](../Absorption/balance-proof.md#independent-fair-payments) give the long-run requirement
$$
 \lim\frac{\mathbb E P}{n}=\eta\left(\frac12+\frac{1-\theta}{2(m+1)}+\frac{\theta}{2(m+2)}\right).
$$
The endpoint fills contribute at most $2K$ in the ledger, and the number of active steps divided by $n$ tends to $\eta$. The same limit holds almost surely. For $\eta=0$ no energy is required. The half-unit case also follows from the elementary repeat count. This identification uses a known walk, with no new stochastic law for the source.

## Probing at one unpredictable gate

Without perfect cancellation put $u_t=\max(\|a_t\|^2,\|b_t\|^2)$ for the two incoming arms on the all-direct path. If the actual sequence can pay, giving **both** lamps $u_t$ would also cover it. Hence $P\le\sum_t u_t$. By [67G's quadratic inequality](bothlight.md) $u_t\le.55 B_t+5.5 D_t$ for the true, **uncapped** would-be bright and dark energies at the mixer. This gives a valid inequality in expectation using the following choice protocol.

In half of all blocks measure directly throughout. Otherwise mix and end at a uniform gate, with all earlier gates measured directly. To avoid disclosing anything before the choice, mix at the current gate $t$ with conditional probability $1/(2n-t+1)$ after the incoming fields are fixed, for $t=1,\ldots,n$. Multiplying the earlier survival probabilities proves that every probe time has probability $1/(2n)$ and the full direct block has probability $1/2$. All histories up to the chosen gate have the same distribution as the corresponding direct prefixes. No test filters earlier outcomes. Thus the expected direct value $P/n$ cannot exceed the expected **uncapped** probe charge on the alternative branch. A schedule leak would invalidate this argument. A direct block uses $n$ launches and a probe block averages $(n+1)/2$, so the overall mean is $(3n+1)/4$ launches per block.

## The clipped version fails

We registered a comparison using the [two-gate monitor](bothlight.md) with response calibrated only up to two bright and one dark energy units. A source satisfying the alternative can cross the proposed rejection threshold **even with perfect cancellation**.

For three A marks, start both stores at .5. Send each lamp .5, 1.5, .5 in that order. At the second gate the wave pays the mark **and refills the reserve**. The least common input is 2.5. Bright energies 1, 3, 1 contribute only $.55(1+2+1)=2.2$ to the proposed charge after clipping. The distinction matters because a two-gate repeat could be credited using at most one from either gate. A middle gate of a longer run can have two jobs.

A [post-run falsification check](equalfeed-failure.csv) repeats that triplet for A, B, A, increases the last middle input to 2 per lamp and appends seven blank gates without light. All payments clear. Energy is exactly 16 across both arms and the weighted bright charge is only 6.6 against a required 7.5. A monitor whose mean response equals the permitted lower calibration bound, .95 times the capped energy, suffices. The expected test score is **.05625**, above the rejection line .035 with no choice leak, no power from outside and no meter error. Randomizing lamp names preserves this example. It attacks the proposed universal score bound, without reproducing independent photon sequences.

## Verification and what to retain

[The checks](equalfeed-check.csv) compare direct fill accounting, minimum common supply by linear programming, the interval recurrence and the reflected walk within $10^{-8}$. All $3^6$ short records per capacity were also checked by the last two identities against fill accounting. The [longer series](equalfeed-data.csv) separate finite-block effects from the stationary limit. The two-gate result agrees with 67G.

Under the [registered source and detector law](equalfeed-protocol.md), direct thresholding gives sole probability .8938564. The ordinary photon model gives mean common bill .65477 in sixteen gates. The clipped probe charge is .58033, so the [predicted score](equalfeed-scores.csv) is .07443. At two gates it was −.03353. With .95 contrast it stays negative even at sixteen gates. A one-unit store also fails to give a positive mean in this design.

[Simulation](equalfeed-trials.csv) gave .07336 with standard error .00112 from 1,500,000 independent simulated blocks, seed 67008. [Gate totals](equalfeed-probes.csv) use stop 0 for all direct, otherwise the probe index. Direct codes 1 and 2 are sole marks, 0 and 3 are blanks and doubles. Mixer codes are twice the clipped bright number plus the dark flag. [Direct bills](equalfeed-bills.csv) use half units. The independently generated choice process kept every block. The power calculation for this particular photon model gives a miss bound below $1.7\,10^{-5}$ by Hoeffding with width $2(1+6.6/.95)$ and .009 bias. **Withdraw the test.** A small miss probability does not repair its invalid false rejection guarantee. The counterexample was added after the primary run. The original seven tables and plot reproduced unchanged.

**Decision.** The familiar reflected walk replaces a new control model, and one probe is enough for the expectation argument. To make this a bounded experiment we need to find how much energy can matter on one gate before the rest can safely be ignored.

# 91T · An adjustable filter and a final label

[Index](README.md) · [Prior work and test design](lastlabel-protocol.md) · [Program](lastlabel.py) · [Data](lastlabel-data.csv) · [Mixtures](lastlabel-mesh.csv) · [Power](lastlabel-power.csv) · [Replay](README.md#replay)

**When overpayment is expensive, wait for proof of the higher amount.** A receiver has to deliver an early amount, finish without withdrawals, and still name the preparation correctly at the end. An adjustable optical filter can meet the best tradeoff. It sends unmistakable inputs to two label ports and keeps one unresolved wave for comparison with the rest of the pulse.

For the [four-slot pair](firstamount.md), give final squared error three times the weight of early squared error. The optimal filter recognizes a high target early on 37.5% of high launches. It makes **no** definitive early low announcements. Whenever it is still unsure, it pays $5/37$ of one unit, just over .135. At the end the reader knows the label. It completes every high payment and has to leave that .135 on every low trial. The mean early error is .242878 and the final error is .009131 in squared units. Their weighted sum is $10/37$, larger than the .25 estimate that ignored the final reading task.

![An asymmetric filter and the best achievable pair of mean squared errors when the final label survives](lastlabel.png)

The change of behavior occurs when the penalty on final squared error reaches .5625 in this example. The earlier result for exact final **amount** is recovered at infinite penalty. A perfect final **label** can coexist with a wrong final payment.

## Exact result for a preserved label

Use the definitions of [91S](firstamount.md). Equal priors, pure orthogonal full signals, common arrived mass $0<P<1$, vacuum mass $r=1-P$, normalized arrived overlap $c$, $z=Pc\le r$ and $S=r+Pc^2$. Write $J=R+\lambda F$, $\gamma=1+\lambda=g^2$, $g\ge1$. No other preparation information enters. The early amount has a permanent classical record. After the remaining slots a perfect label is available in every branch.

Define $t,b$ as the probabilities of retention **given that the excitation is in the arrived modes**, for high and low respectively. The following choices attain the minimum.
$$
\begin{array}{c|c|c|c}
 \text{condition}&a\ \text{if undecided}& t & b\\ \hline
 gc<S & (r-gz)/(r(1+\gamma)-2gz) & cg a/(1-a)&c(1-a)/(g a)\\
 gc\ge S & S/(S+\gamma)& c^2 &1
\end{array}
$$
Pay the target in each definitive branch. The unresolved high and low probabilities are $h=r+Pt$ and $l=r+Pb$. On later learning the answer, finish high and leave low unchanged. Then
$$
 a=\frac h{h+\gamma l},\qquad
 R=\frac{h(1-a)^2+la^2}2,\quad F=\frac{la^2}2,\qquad
 \boxed{J_{\min}=\frac{\gamma hl}{2(h+\gamma l)}} .
$$
Every nonnegative penalty gives a supporting line for the lower boundary. Randomize between tied schedules if necessary. If the names of the physical inputs are interchanged, apply the asymmetric rule to whichever target is higher. At $c=0$ both arrived signals can be recognized, while vacuum still has to be priced. At $c=1$ neither can. If $z=r$ at $g=1$ there are several minimizing filters. The second line gives one without division by zero.

## Why one unresolved mode suffices

The two conditional probabilities are in $[0,1]$ and $tb=c^2$. In the first line $a\le1/(1+g)$, $t\le c$ and $b\le1$ is equivalent for positive $c$ to $gc\le S$. The early unit vectors can thus be sent to
$$
 (\sqrt{1-t},0,\sqrt t),\qquad (0,\sqrt{1-b},\sqrt b).
$$
This is the [known asymmetric discrimination construction](lastlabel-protocol.md). The common last component has the whole overlap. Only the first two ports are measured. With neither firing, keep the common component coherent with the later wave. The remaining full inner product is $P\sqrt{tb}-z=0$, so a final unitary sorter suffices. There is no measurement of whether the excitation has arrived on this unresolved branch.

## Why no other reader does better

For each early record let $x$ be its payment, and $v,\alpha,\beta$ its probabilities on vacuum and the two normalized early waves. Perfect final reading forces $\sqrt{\alpha\beta}\ge cv$ as in [91S](firstamount.md). For any $\mu\ge0$, add $P\mu\beta$ to the contribution to $2J$ and subtract $P\mu$ once after summing. The arithmetic–geometric mean bound on the pure pair gives
$$
 2J\ge\sum v\,D_\mu(x)-P\mu,\quad
 D_\mu(x)=r[(1-x)^2+\gamma x^2]+2z(1-x)\sqrt{\gamma x^2+\mu}.
$$
This is convex on $[0,1]$. The last square root is convex with derivative at most $g$. Thus $D_\mu''\ge2r(1+\gamma)-4zg\ge0$ in the interior. Use the continuous extension at endpoints.

* For $gc<S$ use $\mu=0$. The minimum of the quadratic is the first $a$ in the table. Equality of the two pure-wave cost terms requires $t(1-a)^2=b\gamma a^2$. Together with $tb=c^2$ this gives the listed filter.
* For $gc\ge S$ set $\mu=c^2(1-a)^2-\gamma a^2\ge0$ using the second $a$. Now $D_\mu'(a)/2=-S(1-a)+\gamma a=0$. The low branch always retains its arrived amplitude. This makes the added term exact, since there is no definitive low outcome. The pure-wave terms again balance.

All bounds are attained. The auxiliary $\mu$ only enforces normalization in the proof. No adjustable detector parameter is fitted.

## Imperfect final labels

If the aggregate probability of a wrong final label is $W$, write $d_j$ for the inner product of the two unnormalized full branches after early record $j$, retaining an environment to purify the instrument. A final label test gives $\sum_j |d_j|\le2\sqrt{W(1-W)}\le2\sqrt W$ by splitting into its two outcomes and applying Cauchy–Schwarz. For missing labels assign a fixed guess and conservatively count every miss as wrong in the upper limit. The reverse triangle inequality gives $P\sqrt{\alpha_j\beta_j}\ge zv_j-|d_j|$. Hence
$$
 J\ge J_{\min}-2\sqrt{\gamma/16+\mu}\sqrt W ,
$$
using $(1-x)^2(\gamma x^2+\mu)\le\gamma/16+\mu$. A final payment and a label read in the same run are essential here. More modest error guarantees can also use [91S's unconditional test](firstamount.md).

For the [registered comparison](lastlabel-protocol.md), use 200000 independent attempts, the four slots, $P=c=.5$, $\lambda=3$. Add $.003+4\sqrt{\log(400)/(2N)}$ to the observed score. Use the .9975 one-sided exact binomial upper limit for $W$ plus .00001. Subtract .002 from the adjusted theoretical floor for preparation and calibration uncertainty. Reject only if the score upper limit falls below that floor, joint risk .005. Independently calibrate early and final load readings, optical overlap, leaks, false triggers, double hits, electronics recovery and meter saturation. Charge invalid amounts the worst score and invalid labels a mistake. With these conservative rules the [refund control](lastlabel-power.csv) was found in all 20000 synthetic repeats at .1% corrupted trials and in only 3.065% at .2%. A problem with the label record can swamp the test.

Run **python3 -B LocalExchange/lastlabel.py** in the [pinned environment](README.md#replay), seed 91020. The [independent linear programs](lastlabel-mesh.csv) mix many local failure ratios $x=\alpha/v,y=\beta/v$ with $xy=c^2$, constraining their averages by one. Larger products only increase the optimized local cost and unused probability can go to definitive outputs. Maximum excess over the exact solution fell from .000129 at 64 intervals to $3.50\cdot10^{-8}$ at 4096, above the target tolerance. At 16384 it was $2.26\cdot10^{-9}$ or smaller. Direct Gram, cost and stationarity checks use tolerance $10^{-8}$.

**Decision.** A one-mode memory solves this constrained optical decision problem. Classical waves with the same linear filters have the same routed fractions. The probabilities for individual records and the load scale remain inputs. Removing the need to preserve the label could permit a lower cost.

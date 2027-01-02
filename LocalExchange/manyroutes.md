# 92M · How many destinations can replace a phase dial?

[Index](README.md) · [Prior work and test design](manyroutes-protocol.md) · [Program](manyroutes.py) · [Data](manyroutes-data.csv) · [Gates](manyroutes-gates.csv) · [Trees](manyroutes-design.csv) · [Cost](manyroutes-price.csv) · [Controls](manyroutes-controls.csv) · [Power](manyroutes-power.csv) · [Replay](README.md#replay)

**How much light must have made it through the plus port if the receiver usually finds it among 64 exits?** Give the [filtered pulse](plussort.md) a uniformly random destination after emission. Remove the phase dial. Everyone can guess one route in 64 for free. Coherent waves can do better than a simple mixture of empty and perfectly informative launches would suggest.

At 94.09% correct answers and 9.96% whole-input monitor clicks, the simulated rates force about **75.6% probability of one accepted photon and no others** under the model. The two-exit apparatus with four phase settings is better in the same illustrative switch technology. Increasing to 1024 exits barely overtakes it. At 1% loss per switching stage even the best tested tree falls well short.

![The information from a weak coherent component decreases with more destinations, but many imperfect gates have their own cost.](manyroutes.png)

## A known optical formula used in reverse

Let $m$ be the probability that the accepted part of the pulse is nonempty, $F$ the one-accepted-only probability, and $P$ a lower limit on route accuracy. The $M\ge2$ destinations are mutually orthogonal for every nonempty accepted state and identical on vacuum. Apply the ideal routing first. Any common subsequent processing, including losses that can be modeled after that operation, belongs to the receiver. There must be no signal revealing the route on vacuum. Give the reader every purifying system and the rejected wave for an upper bound. The resulting pure vectors share pairwise inner product $1-m$.

The [standard pulse-position formula, Eq. (51)](https://arxiv.org/pdf/1410.5282#page=18) therefore yields
$$
 P\le\frac{(\sqrt{M-(M-1)m}+(M-1)\sqrt m)^2}{M^2},
 \qquad
 m\ge m_L=\left[\sqrt P-\sqrt{\frac{1-P}{M-1}}\right]_+^2 .
$$
For a short derivation, split each routed vector into their common mean and its deviation. The mean has squared length $1-(M-1)m/M$ and each deviation has squared length $(M-1)m/M$. Apply the square root of outcome effect $E_j$ to vector $j$, stack the results and divide by $\sqrt M$. The norm is the square root of success. The common term now has length equal to its original length divided by $\sqrt M$, since the effects sum to identity. The deviation term can only shrink. Adding these lengths gives the bound. Equality holds for a pure input and the square-root measurement. The Gram matrix has eigenvalues $M-(M-1)m$ once and $m$ on the remaining subspace, so every diagonal entry of its square root equals the stated success amplitude. Inversion on the increasing branch gives $m_L$.

Set $b=\eta(2-\eta)$ for minimum whole-input monitor efficiency $\eta$. As [before](plussort.md) the click rate obeys $C\ge \eta F+b(m-F)$. Hence
$$
 F\ge\max\{0,(b m_L-C)/(b-\eta)\}.
$$
Here $C$ may be a conservative upper limit. First check $C\ge\eta m_L$. At the lower endpoint prepare a superposition with probabilities $1-m_L,F,m_L-F$ on vacuum, one and two photons in the accepted mode. This attains the required success for $P\ge1/M$ and respects the monitor budget. The optimization uses these weights only in a proof of sharpness. It never assumes the actual source has a cutoff.

With two exits and $m=.01$, the best success can be .57053. Treating every empty component as a classical blank would wrongly infer .14107 occupancy. For large $M$ the correct lower bound approaches $P$. A simple controller at the cost of many exits can thus dispense with the private phase altogether.

## What the gates cost

The [registered design](manyroutes-protocol.md) fixes all source parameters from [92L](plussort.md). For $M=2^k$, let $t$ be the probability of at least one signal-induced hit. Use the input generating function $G$ from that note, per-stage intensity loss $\ell$ and dark probability $q=10^{-5}$ per gate. With fair resolution of ties,
$$
 t=1-G(1-.97\times.98(1-\ell)^k),\qquad
 P=t\,\frac{1-(1-q)^M}{Mq}+(1-t)/M.
$$
Given a hit, average the reciprocal of one plus the number of background hits on the other exits by integrating $(1-q+qu)^{M-1}$ over the unit interval. With no signal hit symmetry gives chance. Count every launch. Spatial gates avoid the need to assume recovery between adjacent time bins. Separate trials still require recovery.

| Loss per stage | Two exits, four phases | Largest nominal lower bound among 16 trees | Exits at that maximum |
|---|---:|---:|---:|
| 0 | .81969 | .84921 | 1024 |
| .1% | .81646 | .82728 | 1024 |
| 1% | .78743 | .64979 | 512 |

These [design comparisons](manyroutes-price.csv) include the same per-stage loss and no extra phase insertion loss. They are model sensitivities. The large-tree maxima have no confirmatory statistical status.

Run **python3 -B LocalExchange/manyroutes.py** in the [pinned environment](README.md#replay), seed 92013. [180 direct optical tests](manyroutes-data.csv) build the vectors, compute the measurement by singular value decomposition and check a dual upper bound dominating each prior-weighted state projector. [96 separate gate sums](manyroutes-gates.csv) check multiple hits and no hits, tolerance $10^{-8}$. [Controls](manyroutes-controls.csv) include ordinary Poisson counting and a leaked route on vacuum. Reading exact classical field amplitudes would also bypass the assumed quantum limit.

The single primary choice uses 64 destinations with .1% loss per stage and two million independent trials per arm. Reject $F\le.70$ only if the lower limit exceeds .70 after one-sided .9975 binomial limits on the two rates, each shifted adversely by .001. Lost guesses count as wrong and missing monitor records count as hits. Risk .005 presumes independently verified isolation, sorting, coverage, recovery, calibration and stationarity. At nominal rates the bound is .75615. [10,000 simulations per condition](manyroutes-power.csv) gave mean lower limit .73394 with intact logs. All intact runs cleared .70, falling to 2.48% at .3% missing.

**Decision.** Keep the short mean-and-deviation proof. Retire large switch trees as a default hardware simplification. The dominant shared premise in all these comparisons remains the same physical conversion of number into a monitor response.

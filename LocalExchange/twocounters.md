# 92A · Two counters and the shape of one photon

[Index](README.md) · [Prior work and test design](twocounters-protocol.md) · [Program](twocounters.py) · [Data](twocounters-data.csv) · [Coherence](twocounters-coherence.csv) · [Classical](twocounters-classical.csv) · [Power](twocounters-power.csv) · [Replay](README.md#replay)

**A pulse can contain exactly one photon and still be the wrong pulse.** To check the [payment comparison](blanklimit.md), occasionally divert a whole launch to a monitor. After the last slot, undo the optics for the announced preparation. Split the one desired wave between A and B. Send every other accessible mode to B alone. Keep dark gates, singles, coincidences and failed logs.

Two binary counters then suffice under a calibrated model. Unfortunately, with a perfect source and the proposed efficiencies, even a hundred million monitor trials give only 9.1% simulated power in the end-to-end comparison. The difficulty is real. A small coherent error in the prepared wave can move an observable by much more than its squared size.

![Coherent admixture degrades the score bound. Reliable rejection takes many monitor launches.](twocounters.png)

## One coefficient for all photon numbers

Write $F$ for the probability of exactly one photon in the desired mode and vacuum everywhere else, the squared overlap with that pure state. Include every mode available to the load. A target photon is detected at A or B with mutually exclusive probabilities $a,b>0$, $a+b\le1$. Orthogonal modes have no route to A and reach B with probability at least $r>0$ per photon. All thinning is independent. Modes remain distinct at the counters, with the other splitter input empty. For the ideal gates, let $A$ denote the inclusive click probability and $C$ the coincidence probability. Then
$$
 F\ge A/a-K C,\qquad
 K=\max\left\{\frac{2-a}{2ab},\frac1{ar}\right\}.
$$
The first term is precisely the calibrated [Sekatski et al. bound](twocounters-protocol.md) for one direction, rewriting a sole click as an inclusive click minus a coincidence. The second allows the same other counter to screen for additional modes.

**Proof.** The effects are diagonal in the sorted occupation basis. This includes coherent input states. With zero target photons A never fires. With one target and no other photons the score is one. With one target and any extra photon the coincidence probability is at least $ar$. With $n\ge2$ target photons other modes can only increase coincidences. For target photons alone,
$$
 A_n=1-(1-a)^n,\qquad
 U_n=\Pr(A\text{ only})=(1-b)^n-(1-a-b)^n .
$$
The fraction $U_n/A_n$ is nonincreasing. Condition on the first A among $n$ independent routings. At position $k$ the probability of no B is $[(1-a-b)/(1-a)]^{k-1}(1-b)^{n-k}$, at least $[(1-a-b)/(1-a)]^n$. On appending a photon, the old part of $U_n$ gets multiplied by $1-b$ and the ratio of the new contributions to $U$ and $A$ is just this last lower bound. Hence $C_n/A_n\ge C_2/A_2=2b/(2-a)$. This proves the formula on every sector. Two target photons and one target with one least-visible extra photon force the two coefficients separately. The maximum is minimal **for this linear score** given only the stated rates.

At $a=.80,b=.18,r=.92$, $K=25/6$. An entirely unmonitored extra mode can carry a photon on every launch while giving exactly the ideal data. A sorter aimed at the wrong wave can certify that wrong wave. The coefficient cannot repair either fault. The monitor may use the label after the pulse has arrived. The receiver must have no such wire. Random routing must sample the same preparations, including the same losses upstream of the comparison.

## Why certainty about number is expensive

Let $\epsilon$ upper-bound the mean of $1-F$ for the two fair labels. Treat the label as a classical register. The root fidelity with the ideal labeled state is the average of the two square roots, so its square can be **less** than $1-\epsilon$. Instead apply the probability bound to each label and use the following direct argument, which also covers unequal errors. Let $q_y,p_y$ be the ideal and actual expected scores divided by $W=1+9/32$, each in $[0,1]$. The score is a binary effect by paying out a hypothetical yes with that probability on each record. For each label,
$$
 F_y \le (\sqrt{p_yq_y}+\sqrt{(1-p_y)(1-q_y)})^2.
$$
This is [the binary fidelity bound](twocounters-protocol.md), also obtained by purifying and applying Cauchy–Schwarz to both effects. The right side is jointly concave in the two binary probabilities. Indeed, it is $1-p-q+2pq+2\sqrt{p(1-p)q(1-q)}$. Its Hessian has nonpositive diagonal, and negative semidefiniteness reduces to
$$
 \left|4\sqrt{p(1-p)q(1-q)}+(1-2p)(1-2q)\right|\le1,
$$
the dot product bound for unit vectors. Extend by continuity. Average over labels. With $q$ the [91Z ideal lower bound](blanklimit.md) divided by $W$, the actual mean is therefore at least
$$
 W\left[\max\{0,\sqrt{q(1-\epsilon)}-\sqrt{(1-q)\epsilon}\}\right]^2 .
$$
This expression increases with the ideal probability. No equality claim for a physical meter is needed. The square-root sensitivity can already be attained for an arbitrary binary effect by rotating one pure input toward its orthogonal direction. [Examples](twocounters-coherence.csv) compare a coherent rotation and a mixture with identical counters. With a predeclared independent replacement probability $\epsilon$ common to both labels and no coherence, a lower bound is simply $(1-\epsilon)Wq$. Applying that stronger correction to coherent leakage fails.

## Reproduction and decision

Run **python3 -B LocalExchange/twocounters.py** in the [pinned environment](README.md#replay), seed 92001. Occupation recursion checks inclusion–exclusion for 0 through 500 target photons and up to five extra, including weakened B and asymmetric gates, within $10^{-9}$. [Selected sectors](twocounters-data.csv) show the failure of reducing the necessary penalty. [Classical coherent illumination](twocounters-classical.csv) has Poisson counts and single-target probability at most $1/e$ at fixed waveform. These predictions assume conventional detection, including the mapping from field to counts.

For the [single registered test](twocounters-protocol.md) use exact one-sided binomial limits $A_L,C_U,\delta_U$ and a score limit, each at risk .00125. Subtract $10^{-6}$ from $A_L$, add $10^{-6}$ to $C_U$ and .0005 to the blank upper limit, clipping probabilities. Use $\epsilon=\operatorname{clip}_{[0,1]}(1-A_L/a+KC_U)$ after adjustment. Count lost monitor records against A and for C, lost blanks as starts and lost load logs at $W$. Reject only if the score mean plus $.0015+W\sqrt{\log(800)/(6\times10^6)}$ lies below the adjusted bound. Calibrate the entire monitor effect, including mode selectivity, unknown additional modes, efficiency drift, gate timing, backgrounds and detector recovery within those budgets. Use [91Z's blank and load limits](blanklimit.md). These are demanding specifications, with no claim that available hardware meets them.

[5000 simulated runs per setting](twocounters-power.csv) give .987 power with a billion monitor trials and no lost logs, falling to .139 with ten lost monitor logs per million. This is a conditional test of a restricted meter. The monitor itself assumes ordinary quantum optics. Neither its count law nor the origin of the fixed action follows from it. A simpler route would make the sign choice only at the end and audit which portions of the wave could have arrived together.

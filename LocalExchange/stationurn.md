# 92P · Which click tables fit a list of local answers?

[Index](README.md) · [Prior work and test design](stationurn-protocol.md) · [Program](stationurn.py) · [Data](stationurn-data.csv) · [Finite correction](stationurn-finite.csv) · [Leak](stationurn-leak.csv) · [Power](stationurn-power.csv) · [Replay](README.md#replay)

**Imagine five stations and choose three of them at random.** Each selected station sees one third of the same wave. Suppose it can use all the local detail of that wave, its own electronics and even instructions agreed with all the other stations. For a particular launch, write on five slips how the stations would respond if chosen. Draw three slips. The number of yes answers has to follow the same law as the observed number of marks.

This removes the detector threshold assumption. Now the laser in [92O](threecaps.md) passes. A source that launches vacuum or two photons with equal probabilities can pass the pair experiment with any number of available stations. With 75% efficiency it fails for three out of five. The difference comes from the information a station would need about its partners.

**Classification.** With ever more active stations and an even larger pool so the selected fraction tends to zero, the ordinary optical count targets admit these local response tables exactly for mixtures of Poisson number distributions. In plain language, the rate of an ordinary Poisson source may fluctuate arbitrarily. No amount of prearranged coordination extends the class in this limit. This concerns number statistics only. Optical states with different phases can have identical number statistics.

![Three active stations can expose a conflict invisible to pairs. A finite bound controls the silent probability.](stationurn.png)

## Premises and finite result

Choose $2\le k\le M$ and a uniform subset of $k$ stations independently of the launch and of all instructions. Each receives an equal output. At fixed hidden information an active station's **entire local input and response** must be unchanged as its partners change. All randomness can be assigned in advance. No station needs to respond the same way as any other. We allow different models for different array sizes. Keep all launches and score all active bits. Keep inactive bits as diagnostics. No background in the theorem.

The target has one populated optical input, vacuum elsewhere, arbitrary proper total number distribution with generating function $G$, a balanced passive splitter and independent uniform efficiency $0<\eta\le1$. Each photon reaches each selected gate with probability $\eta/k$ or is lost. An on/off detector marks when at least one reaches it. The same prediction follows from independent particle routing. This is a comparison of predictions for this instrument. It makes no assertion about a hidden route being real.

If $R$ of the $M$ slips are positive, the number $L$ among the $k$ drawn has law
$$
 H_{lr}=\Pr(L=l\mid R=r)
 =\frac{\binom rl\binom{M-r}{k-l}}{\binom Mk}.
$$
Thus the target count vector must be a convex combination of these $M+1$ columns. Conversely choose $R$ by the mixing weights and a uniform $R$-subset of all stations for the positive answers. This reproduces every active bit pattern in every chosen subset because the target is permutation symmetric. This is the [known finite exchangeability criterion](stationurn-protocol.md) applied to the physical setting constraint. The necessity for the aggregate count uses uniform selection, even for unequal response laws.

**One example without a numerical optimizer.** For vacuum or two photons with equal probabilities put $t=\eta/k$. A given gate fires with probability $p=t-t^2/2$ and a given pair with probability $b=t^2$. With $k=2$, $p^2\le b\le p$. Mix independent Bernoulli responses of rate $b/p$ with weight $p^2/b$ and zero otherwise. This works for every pool size at that pair setting. With $k=3$ there are no triple marks. Thus $R\le2$ almost surely and $R(R-1)\le R$. This demands $(M-1)b\le p$. At $\eta=.75$, $p=7/32,b=1/16$. Four stations pass and five fail. The four-station weights for $R=2,1,0$ are $6/16,1/8,1/2$. A robust score must also handle occasional triple marks.

## The growing-array proof

Let $q$ be the fraction of quiet slips. For $1\le j\le k$ the conditional probability $H_j$ that $j$ sampled sites are all quiet is the product without replacement. Set $H_0=1$. With $H_i=0$ once the quiet slips are exhausted,
$$
 H_{i+1}=q H_i-\frac{i(1-q)}{M-i}H_i.
$$
It follows by telescoping and $H_i\le q^i$ that
$$
 0\le q^j-H_j
 \le\frac{j(j-1)}{2(M-j+1)}(1-q)q^{j-1}
 \le\frac{j-1}{2(M-j+1)} .
$$
The last step uses $j(1-q)q^{j-1}\le1$. The data table also uses its exact maximum $(1-1/j)^{j-1}$ for $j\ge2$. This direct estimate on one observable needs only $k/M\to0$.

Suppose exact matches exist along any sequence with $k\to\infty$ and $k/M\to0$. Pass to a weakly converging subsequence of the distributions of $V_k=q^k$ on the compact unit interval, with limit $V$. For fixed $0<t\le1$, set $j=\lfloor tk\rfloor$. The optical probability that these sites stay silent equals $G(1-\eta j/k)$. The bound above and uniform convergence of $v^{j/k}$ to $v^t$ on $[0,1]$ give
$$
 G(1-\eta t)=\mathbb E V^t .
$$
As $t\downarrow0$, continuity of $G$ at 1 gives $\Pr(V=0)=0$. Put $\Lambda=-\log V/\eta$. Then $G(z)=\mathbb E e^{-\Lambda(1-z)}$ on $1-\eta<z<1$. Both are analytic inside the unit disk so they agree there. The coefficients are a mixture of Poisson probabilities, with no finite-mean requirement. The argument also permits approximation with total variation error tending to zero.

Conversely, draw $\Lambda$ in advance. Have each station independently stay quiet with probability $e^{-\eta\Lambda/k}$ when active. This realizes all the desired tables at every size by ordinary Poisson splitting. This direction is an existence construction. The response restriction in the necessity proof assumes neither exponential silence nor independence. At zero efficiency all sources agree. With positive efficiency a source outside the class must fail at some finite size, although the proof alone gives no convenient sample size for that failure.

## What can go wrong

A switch revealing its selected group changes the local input. A shared seed then suffices to sample a full valid result within that group, handing each station its bit. [A simple leak](stationurn-leak.csv) gives correct single statistics where fixed slips fail. A slight delay or spectral shift could carry such a label. Matching only the average power or timestamp distribution cannot rule it out. This experiment changes the distribution of input light. It is not a Bell test. A local model of actual particles arriving at a subset need not satisfy the identical-wave condition.

Run **python3 -B LocalExchange/stationurn.py**, seed 92016, in the [pinned environment](README.md#replay). [205 finite problems](stationurn-data.csv) compare a direct occupancy recursion and linear optimization with combinatorial columns. Thermal and Poisson mixtures pass. For the three-out-of-five example the smallest maximum change of an individual count probability is .0078125. Numerical feasibility is reported at $10^{-8}$. The [finite correction check](stationurn-finite.csv) maximizes over all integer quiet counts at each size.

For the [registered regression](stationurn-protocol.md), choose two out of four with one incident excitation, efficiency .75 and dark probability .0001 per active gate. Score one selected mark as +1, none as zero, two or a missing log as −1. [30N's pair inequality](../Absorption/locality-proof.md) gives mean at most .5. At 5000 independent launches reject only above $.5+.01+\sqrt{2\log(200)/5000}=.55604$ given .01 calibrated adverse bias, risk .005. The predicted intact mean is .74990 and all [10,000 simulated repetitions](stationurn-power.csv) cleared it. At 12% missing only 5.17% cleared it.

**Decision.** Geometry of equal local inputs plus sampling suffices for a classification of optical count tables. This is an application of known probability theory. The number distribution and detector law remain in the benchmark. The test does not derive a physical action quantum or a causal model of a single event.

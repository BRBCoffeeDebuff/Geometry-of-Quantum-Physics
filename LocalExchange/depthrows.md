# 85J · How far can light travel before counting?

[Index](README.md) · [Prior work and test design](depthrows-protocol.md) · [Program](depthrows.py) · [Data](depthrows-data.csv) · [Checks](depthrows-checks.csv) · [Long links](depthrows-long.csv) · [Replay](README.md#replay)

Line up 64 receivers. Allow neighbors to mix their light in parallel four times before counting. How much can finally reach one counter? **At most eight sites can contribute to one output.** The best design gathers each consecutive group of eight into one mode and leaves the other modes with background only.

This same design is best for every allowed false-alarm probability. Given its complete count record, a reader could generate the statistics of any other allowed four-layer design by a random rearrangement of the count labels. This last step is a simulation of a less informative **record**. Changing labels alone cannot concentrate incoming light.

![Best achievable count contrasts at each nearest-neighbor depth and cumulative shares on thirteen sites](depthrows.png)

## Model

Keep the three inputs of [85F](warmfront.md), vacuum, an equal-amplitude single photon with known phases, and a dephased photon uniformly mixed over sites. Uniform thermal loss gives the same transmission $\eta$ and mean background $\mu>0$ in every mode. Precompensate known phases. On the returned modes allow $d$ layers of passive gates on disjoint nearest-neighbor pairs, plus single-mode phases. Then count all outputs and compare the records later. No other modes, references, feedback or intermediate measurements. Each mixing layer takes one calibrated gate interval. Later communication is separate. All couplers are ideal. A long physical wire does not count as one adjacent gate.

## Exact optimum

Write $b=\min(n,\max(1,2d))$, $n=kb+r$, $0\le r<b$. Up to permutations the most informative design gives the wave the output intensity weights

$$
 p_*=(\underbrace{b/n,\ldots,b/n}_{k\ \mathrm{times}},r/n,0,\ldots,0)
$$

omitting the remainder entry when $r=0$. We need three elementary facts.

**Travel.** Trace an output backwards. After one layer it touches at most two adjacent sites. Each additional layer extends the enclosing interval by at most one at either end. For $d=0$ it touches one. Thus for the normalized uniform input $u$ each row of any permitted unitary $U$ gives $p_j=|(Uu)_j|^2\le b/n$ by Cauchy–Schwarz, with $\sum p_j=1$. This is a bound on the share of *added mean light*, independent of random thermal counts.

**Attainment.** Partition the line into groups of $b$ and the last shorter group. In each group of length $l>1$, collect from both extremes toward the central pair in parallel. At each step combine an accumulated equal mode of $h$ sites and the next site with relative amplitude weights $\sqrt h,1$ normalized by $\sqrt{h+1}$. Keep the combined mode on the inward site. The final central coupling weights the halves by the square roots of their sizes. For odd $l$ let the smaller side idle for one step if necessary. This takes $\lceil l/2\rceil$ layers. A singleton requires none. The orthogonal outputs carry zero added mean signal, leaving $p_*$. For instance 13 sites after three layers give weights $(6,6,1)/13$ followed by zeros.

**Record comparison.** Every distribution with $0\le p_j\le b/n$, $\sum p_j=1$ is a mixture of permutations of $p_*$. To see it, if two entries lie strictly inside their intervals, move equal mass in opposite directions until one reaches an endpoint. The original vector is a convex combination of the two boundary choices. Iterate until at most one entry is interior. These are precisely the permutations above.

For output counts $K_j$ the blank law $P_0$ is an exchangeable product of geometric laws. The [known likelihood](warmfront.md) for the wave is

$$
 P_p(K)=P_0(K)\left[1+\frac{\eta}{\mu(1+\mu)}\sum_j p_j(K_j-\mu)\right].
$$

The uniform site lottery gives this same expression with weights $1/n$ after any such unitary. Both comparator laws are unchanged by permutations. Randomly permuting the optimal count record according to the mixture therefore simulates the other receiver under **all three hypotheses simultaneously**. This proves the claim for arbitrary decisions based on these counts. It does not simulate other circuits' output fields or an unknown incident phase pattern. See [prior work](depthrows-protocol.md) for the standard locality and majorization ingredients.

## Finite tests and a broken control

The reader needs just three count sums. Under the blank, the sum $X$ in the $k$ full bright modes, count $Y$ in the remainder mode if present, and sum $Z$ elsewhere are independent negative binomial variables, each a sum of as many geometric variables as there are modes. Use score $(bX+rY)/n$. The optimal event against a blank is score above $\mu$, against the random site it is score above $(X+Y+Z)/n$. Equal scores may be assigned arbitrarily for maximum contrast.

| Layers on 64 sites | Largest number of contributing sites | Wave versus blank | Wave versus random site |
|---:|---:|---:|---:|
| 0 | 1 | .05323 | 0 |
| 4 | 8 | .14496 | .13977 |
| 6 | 12 | .17893 | .16987 |
| 32 | 64 | .38400 | .37800 |

Here $\eta=.6,\mu=.25$. Plateaus are allowed because counts are discrete. [Allowing increasingly long links](depthrows-long.csv) merges all 64 modes in six mixing stages. The last stage spans 32 site spacings. This changes the permitted travel. Independent unrecorded random input phases already convert the wave to the uniform mixture and hence zero out the second contrast at any depth.

Run **depthrows.py** as indexed, seed 8510. The gates evolve amplitudes without using the target output vector. Check local supports, unitarity and cumulative weights under aligned and random circuits. The [full enumerations](depthrows-checks.csv) include every count vector through the total cutoff on lines of length two through five. The cutoff is one beyond a $1-10^{-12}$ quantile for one extra geometric term, controlling also the size-biased total. The [grouped method](depthrows-data.csv) checks all three retained masses and agrees within $10^{-8}$. The circuit ensemble tests constraints. It provides no experimental confidence intervals.

For one primary four-layer comparison count the eight concentrated ports and alarm on at least three total photons. The calibrated model predicts .32220 on blanks and .46716 on a coherent wave. Use 50,000 independent launches per arm and a two-sided .001 Hoeffding margin .01233 on the difference. Propagate separately measured phase errors, gate-dependent insertion loss, noise covariance, input purity, saturation and missed counts through the two laws. Reject this implementation only outside that range plus the margin. Preserve timeouts in worst-case intervals. Longer links or an uncounted reference invalidate the depth model. The proof relies on ordinary single-photon propagation, with no extra time coordinate or outcome mechanism.

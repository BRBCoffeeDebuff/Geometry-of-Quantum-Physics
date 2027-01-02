# 67S · Repeated heating and finite storage

[Index](README.md) · [Prior work and test design](repeatheat-protocol.md) · [Program](repeatheat.py) · [Data](repeatheat-data.csv) · [Checks](repeatheat-check.csv) · [Optics](repeatheat-optics.csv) · [Trials](repeatheat-trials.csv) · [Controls](repeatheat-controls.csv) · [Resources](repeatheat-scale.csv) · [Replay](README.md#replay)

**A receiver with a unit saved can pay once in the dark. What if it pays twice?** Keep one thermometer total for each receiver over a block, and a separate measurement of the energy entering the whole apparatus. A receiver that gets hotter than its starting reserve plus a specified fraction of this budget must have received an unusually large share of at least one launch.

With 2,048 receivers and 96 launches we find a probability **below .50%** for a class of divisible waves. For one photon on every launch with only half absorbed we get **42.57%** for the corresponding repeat. This is the familiar coincidence of birthdays. Each arrival has many possible destinations, yet it takes surprisingly few arrivals before two choose the same one.

![The repeat probability and the wave bound as the gate count grows. The number of modes sufficient for a stronger guarantee rises steeply with storage.](repeatheat.png)

## What the instrument would report

Independently choose a fresh uniformly random complex basis of $d$ modes on each launch after the incoming fields are committed. Apply the corresponding physical lossless mixer. The same $d$ isolated receivers remain in place. No extra income, transfer or reuse of withdrawn energy. Keep all gates. The source may choose any finite pulse energy, polarization in the admitted modes and dependence on previous records. Require the optics to act in the same way on all unresolved components. The [earlier optical argument](brightest.md) gives the covariance description for such inputs.

The reported data are a block upper bound $U$ on total incident energy and lower bounds $H_i$ on irreversible local withdrawals in the same units. Include [lost light and storage changes](alltheheat.md). Each receiver can start with at most $K$ usable units. Count one success if
$$
 \max_i H_i>K+tU.
$$
We do not divide by $U$ or remove dark blocks. If a block cannot be audited, count no success. The photon power calculation requires the audit to work. In particular, bounding unknown final stores by $dK$ on top of the measured heat would generally destroy the margin. Separate measurements of **net** storage and all exits matter.

For the main example use $K=1$, $t=.009$ and $U\le100$ under the photon preparation. Two absorptions at one receiver with heat credit at least .96 each suffice since $1.92>1.90$. The test may work with continuous readings. It need not identify either individual absorption time.

## Why variable brightness does not defeat it

Let $T_j$ be the input energy on launch $j$, and $q_{ij}$ the fraction incident at receiver $i$ before loss, zero for an empty launch. A local ledger gives $H_i\le K+\sum_j T_j q_{ij}$. If every $q_{ij}\le t$, every $H_i\le K+tU$. A success therefore requires a large fraction on some launch. This is a one-way implication. No single overbright arrival guarantees that the block succeeds.

For a pure fixed direction the fraction $X$ in one output of a complex Haar mixer has tail $(1-t)^{d-1}$ on $[0,1]$ by [uniform simplex volume](brightest.md). A general normalized input covariance is a convex mixture of pure directions. The fractions for them can be dependent. With $a<t$, convexity gives
$$
 \Pr(q_{ij}>t)\le\frac{\mathbb E(q_{ij}-a)_+}{t-a}
 \le\frac{\mathbb E(X-a)_+}{t-a}
 =\frac{(1-a)^d}{d(t-a)} .
$$
The last equality integrates the pure tail. Choose $a=(dt-1)/(d-1)$ for $1/d<t<1$. Applying the estimate conditionally on each committed field, then adding over all receivers and launches, gives the block bound
$$
 p_{\rm wave}\le\min\{1,nd[d/(d-1)]^{d-1}(1-t)^{d-1}\}.
$$
Use one at $t\le1/d$ and zero at $t\ge1$. There is no independence assumption between receivers, launches of the source, or blocks of the wave model. In particular a strategy of increasing the energy after seeing past choices is allowed. The positions of the current bright outputs must remain unknown when committing the incoming wave.

## Ordinary photon calculation

Each independent launch contains one narrowband photon. Whatever its direction, averaging the fresh basis gives uniform output labels. Loss is independent and equal at every port. A photon heats a receiver with probability $\eta$ and otherwise escapes. All escaping energy is audited. There is no interference between launches. With $m$ successful absorptions, the probability of **no repeat** is $(d)_m/d^m$ with a falling factorial, zero for $m>d$. Thus the exact probability of a repeat is
$$
 p_{\rm repeat}=1-\sum_{m=0}^n\binom nm\eta^m(1-\eta)^{n-m}(d)_m/d^m .
$$
This lower bounds the success probability under the specified heat and audit guarantees. For the benchmark with exactly .96 credited per absorption and $U=100$ it equals it. It is distinct from simultaneous [bosonic bunching](repeatheat-protocol.md).

## Any fixed reserve and any positive efficiency

Assume the same photon guarantee with a fixed positive credit $h$ per absorption and $U\le Cn$ for a fixed finite $C>0$. Take $r=\lfloor K/h\rfloor+1$ and $b=rh-K>0$. Choose any exponent $1-1/r<\beta<1$, $n=\lceil d^\beta\rceil$ and $t=b/(2Cn)$. Then $r$ absorptions at one site suffice. The wave bound tends to zero because it is at most $e\,n d\exp[-(d-1)t]$ where $e$ is Euler's number.

For the other direction let $Z$ count sites with at least $r$ absorptions. Its mean is at least
$$
 \mu_0=d\binom nr(\eta/d)^r(1-\eta/d)^{n-r}.
$$
This tends to infinity for each fixed $\eta>0$ by the choice of exponent. Two distinct site indicators have nonpositive covariance. Conditional on $s$ hits at the first site, the second count is binomial with $n-s$ draws and probability $\eta/(d-\eta)$, so its chance of reaching $r$ decreases with $s$. Its covariance with the increasing first indicator is nonpositive, as is seen by subtracting an independent copy of $s$ in both factors and averaging their product. Hence $\operatorname{Var}Z\le\mathbb E Z$. Cauchy–Schwarz on $Z\mathbf1_{Z>0}$ gives
$$
 \Pr(Z>0)\ge\frac{\mathbb E Z}{1+\mathbb E Z}\ge\frac{\mu_0}{1+\mu_0}\longrightarrow1 .
$$
This proves an existence claim for each **fixed** capacity and efficiency. The apparatus grows with the problem. The proof cannot cover unlimited reserve, zero absorption or a calibration whose uncertainty grows faster than the allowed heat margin.

## Finite resources and attempted failures

[Exact comparison](repeatheat-check.csv) for $d=2048,n=96$. The wave bound is .0049042 rounded up. The repeat probability is .4256524. Count 64 blocks and reject at 10 or more successes. The wave risk is below $9.6\,10^{-13}$, since a conditional success bound on each block implies binomial upper-tail domination by sequential coupling. The independent photon miss risk is below $9.1\,10^{-7}$. These risks exclude calibration failure. A total adverse change of .02 in $H_i-K-.009U$ on a repeating site can remove the guarantee. Independently calibrate all stores, thermal crosstalk, recovery and the actual optics, including every frequency and polarization. A uniformly certified row projector error $\delta$ reduces the usable wave threshold to $t-\delta$. The continuous Haar assumption is demanding.

[Simulation](repeatheat-trials.csv), seed 67019, 40,000 blocks. A separate recursion tracked the number of occupied sites before a repeat. It agreed with the factorial sum within $10^{-9}$.

| Input | Predicted repeat | Simulated success |
|---|---:|---:|
| One photon, 50% absorption | .42565 | .42608 ± .00247 |
| One photon, 25% absorption | .12934 | .12768 ± .00167 |
| .001 each vacuum and pair, 50% absorption | | .42430 |

The pair simulation draws both photons in the same pure mode, uses $2/(d+1)$ for landing together conditional on both surviving, and allows four extra units over actual incident energy in the audit. It is a sensitivity check. [Independent optical tests](repeatheat-optics.csv) propagate orthogonal complex inputs, compare the pure maximum to inclusion-exclusion and sample rank-two mixtures. [Controls](repeatheat-controls.csv) verify the energy implication with adaptive bursts. A source knowing the mixer can target one receiver. A hidden two-unit store can fund a false success. Discarding the other ports' energy in a uniform illumination example lowers the apparent budget from 96 to about 1.05 and also gives a false success. A credit of .94 per absorption loses the guarantee for two hits.

**A costly theorem.** For at least .90 photon success and at most .01 wave success, a conservative [power-of-two construction](repeatheat-scale.csv) at 50% absorption uses 131,072 modes for $K=1$, over 67 million for $K=2$, and over 137 billion for $K=3$. The calculation establishes sufficiency only. The [block scan](repeatheat-data.csv) uses $t=.90/[(100/96)n]$ to keep the required net heat fixed. More launches can weaken the wave guarantee.

**Decision.** Repeated destinations remove the half-unit storage restriction in principle. This calculation uses ordinary occupancy and a wave concentration estimate. It has not derived quantization. The next question is whether a physically simpler phase mixer or a stronger use of the same energy measurements can cut the cost.

# 85N · Which early answers preserve interference?

[Index](README.md) · [Prior work and test design](softalarm-protocol.md) · [Program](softalarm.py) · [Data](softalarm-data.csv) · [Policies](softalarm-policy.csv) · [Cutoffs](softalarm-checks.csv) · [First optimizer](softalarm-first.csv) · [Replay](README.md#replay)

Halfway through the optical pulse the receiver must give an answer. We want that answer to keep half of the best possible early distinction between light and a blank. How much information about the relative phase of the two halves can still be read later?

The answer depends on **which events the early alarm emphasizes**. At mean background .25 and transmission .6, the simple probe from [85M](earlyink.md) gives a late phase contrast of .36166. The optimized receiver reaches **.38457**, close to the .40000 available with no early report. Both early alarms have contrast .096. Contrast means the difference between the probabilities of a yes answer on the two preparations.

![Two performance curves and the early alarm probabilities at each occupation. Dashes show the original probe.](softalarm.png)

In the simple design the early alarm says yes with probability .25 for vacuum and .75 for any positive photon number. In the better phase design the first three probabilities are about .168, .446 and 1. This distinction matters. The components with zero and one photon in the first half need to interfere later. The improved design lets them give similar early answers and extracts more of the early evidence from larger occupations. **Counting first and randomizing the report afterward would destroy that interference.** Instead couple a bit coherently to the occupation, then read just the bit.

## Scope and results

Keep one receiver and two arrival times as in [85M](earlyink.md). It may keep unlimited memory and must make its early binary answer accessible before the late mode arrives. The permitted late decisions may use that answer. Denote maximum early contrast by $d=\eta/[2(1+\mu)^2]$ for $0<\mu<1$. Specify early contrast $sd$ with $0\le s\le1$. Optimize opposite phases or light against blank separately. These two optimization problems need not give the same measurement.

| Background | Early fraction | Late phase, simple | Late phase, best | Late light, simple | Late light, best |
|---:|---:|---:|---:|---:|---:|
| .25 | .50 | .36166 | .38457 | .36968 | .37397 |
| .25 | .75 | .30284 | .33273 | .34906 | .35405 |
| .60 | .50 | .25469 | .26922 | .22582 | .23157 |
| .60 | .75 | .22695 | .26048 | .21321 | .22412 |

The formula below characterizes the entire tradeoff exactly. The entries are numerical evaluations. At the tested fractions the computed lower and upper scores differ by less than $9\times10^{-9}$, including the photon tail allowance. The arithmetic here uses floating point. Data between the sampled fractions are not independently optimized by drawing a line through the points.

## Reduction to one probability per occupation

The [universal sequential measurement principle](softalarm-protocol.md) is prior work. Here is the reduction for the actual return. Let $E$ act on the first arrived mode $A$, let $B$ be the later mode and let $F_y$ be the joint effect of early answer $y$ and late yes. Then

$$
 0\le F_y\le E_y\otimes I,\qquad E_1=E,\quad E_0=I-E .
$$

All three input density operators are invariant under simultaneous phase rotation of $A,B$. Average **the joint effects** over this rotation. All scores stay fixed, the constraints survive and $E$ becomes diagonal in $A$ occupation, with entries $e_j\in[0,1]$. The late effects split into blocks of constant total $m$. With $q=\mu/(1+\mu)$ the early constraint becomes

$$
 \sum_{j\ge0}a_j e_j=s,\qquad a_j=q^j(j-\mu)/\mu .
$$

Indeed $a_0=-1$ and the positive coefficients sum to one. In the $m$ block write $D_1=\operatorname{diag}(e_0,\ldots,e_m)$, $D_0=I-D_1$. For either late difference $\Delta_m$ given in [85M](earlyink.md), the answer is

$$
 V(s)=\max_{a\cdot e=s}\sum_{m=0}^\infty\sum_{y=0}^1
  \operatorname{tr}\left(\sqrt{D_y}\Delta_m\sqrt{D_y}\right)_+ .
$$

The positive part keeps positive eigenvalues only. For the upper bound write $F_y=\sqrt{D_y}G_y\sqrt{D_y}$ on each block with $G_y$ a positive contraction, using the inverse on the support. The maximizing $G_y$ projects on the positive eigenspace. For attainment, map $|j\rangle$ to $|j\rangle(\sqrt{1-e_j}|0\rangle+\sqrt{e_j}|1\rangle)$, store the bit as a classical record, then measure that branch's $G_y$. This works on one launch with the early report truly available. The maximum exists because the countable box is compact in the product topology, the constraint is continuous by summability, and the thermal tails vanish uniformly. The function is concave by mixing entire instruments. It is nonincreasing for positive $s$ since independently obscuring a copy of the earlier bit can lower its contrast while preserving the full memory for the late decision.

## Supporting lines independent of the search algorithm

Fix any interior test vector. In each retained branch let $D$ be its effect and define

$$
 Z=D^{-1/2}\left(D^{1/2}\Delta_m D^{1/2}\right)_+ D^{-1/2}.
$$

Both $Z$ and $Z-\Delta_m$ are positive. Thus for **any** candidate early effect $D'$ and $0\le F'\le D'$ the late contribution satisfies
$\operatorname{tr}\Delta_m F'\le\operatorname{tr} Z D'$.
Equality holds at the test vector with its positive-space decision. This gives an affine upper bound $b+\sum g_j e'_j$ on all retained contributions by taking the diagonals of the two $Z$ matrices with opposite signs and adding the no-branch constant. For any real slope $\lambda$,

$$
 V(s)\le b+\lambda s+\sum_{j\ge0}(g_j-\lambda a_j)_+ +\epsilon_N .
$$

After a cutoff $m\le N$, all $g_j$ beyond it vanish and $\sum_{j>N}a_j=(N+1)q^N$. The omitted contribution is at most $\epsilon_N=2\Pr(K\ge N)$ with $K$ the sum of three independent geometric blank counts of mean $\mu$. This follows from the two-mode blank count distribution and its size bias, which is one plus $K$. Each input's tail is bounded by that shifted law. This tail is conservative. The upper bound allows **arbitrary** behavior above the cutoff. The lower construction sets $e_j=e_N$ for $j\ge N$ and uses no late alarm above the cutoff. We minimize the piecewise-linear upper bound over breakpoints $g_j/a_j$ including zero. Endpoints use [the separate exact argument](earlyink.md). Vacuum uses the visibility circle there.

## Checks and a proposed joint test

Run **softalarm.py** under the indexed Python 3.12 environment. No sampling or seed. We used direct joint effects, checked their upper and lower matrix inequalities, and compared their traces to the branch eigenvalue sums. The [first optimizer](softalarm-first.csv) missed the $10^{-5}$ target on five phase comparisons. Its largest gap was .000558. The problem was near saturated entries. The second search kept all entries interior with a decreasing logarithmic barrier and a Newton step on the early-contrast hyperplane. The supporting-line bound checks the returned policies regardless of that search's stopping behavior. [Cutoff checks](softalarm-checks.csv) vary $N$ separately. The full [probabilities](softalarm-policy.csv) include tail ties for reproduction. Large occupations with tiny thermal weight are poorly identified. Their displayed values are feasible choices, with no uniqueness claim. A broken control that accesses $B$ early could use the best full light decision at both times and retain its yes answer with probability $s/2$ in the early report. It meets the early score and beats the halfway light bound, violating the specified schedule.

For one primary test use $\mu=.25,\eta=.6$ and the phase design at $s=.5$. Use the same device on random blanks, plus waves and minus waves. Keep both bits, including silent gates. Estimate early plus versus blank and late plus versus minus. At 500,000 independent shots per preparation subtract .00390 from both contrasts for simultaneous lower limits at total error .001 by Hoeffding and union bound. A test of the receiver class uses the supporting line near the design point,
$V(s')\le .384567-.09831491(s'-.5)$
with slack for displayed rounding. Use the lower early contrast divided by $d$ for $s'$ and compare to the lower late contrast. Recompute the worst line over independently calibrated return parameters and include uncertainty from source impurity, phase offsets, counters, missed reports and causal leakage. This is a numerical design for falsifying a calibrated description. A failure to reach the bound in a laboratory need only reflect imperfect control. An independently verified numerical enclosure is desirable before treating the last digits as thresholds.

The improvement is an ordinary quantum prediction. The construction prescribes an occupation-dependent rotation and a quantum memory. It cannot explain why nature prepares the photon or writes the bit.

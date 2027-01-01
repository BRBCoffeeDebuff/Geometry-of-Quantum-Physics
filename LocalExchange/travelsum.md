# 78W · The timing test in 34 sums

[Index](README.md) · [Prior work and test design](travelsum-protocol.md) · [Program](travelsum.py) · [Data](travelsum-data.csv) · [34 sums](travelsum-sums.csv) · [Broken controls](travelsum-controls.csv) · [Calibration](travelsum-calibration.csv) · [Replay](README.md#replay)

**Measure eight timing differences. Add them in 34 specified ways.** The largest spread of the resulting numbers tells us how much timing information a classical reader could exploit in the [seven-setting test](twotimes.md). It works for arbitrary real differences, including irrational ratios, and takes the same amount of work however fine the calibration.

![Three ranges obtained from sums of the measured delays. With one femtosecond uncertainty on each difference the exact interval is much smaller than the earlier bounds.](travelsum.png)

For example, take delays in picoseconds in the order shown below. The widest range goes from $-6$ to $6+2\sqrt2$. This immediately gives the exact duration $B=12+2\sqrt2$ ps that we previously enclosed by successively smaller time cells. If each measured delay difference can independently be wrong by up to a femtosecond, the possible values of $B$ span **16 femtoseconds**. The previous 1.378 ps and 4.337 ps enclosures were valid but conservative.

This is an exact calculation of the best possible **error count** in a particular classical family, conditional on pure time translations, independent random arrival times and exactly matched repetitions at station A. It does not calculate which receiver will answer or why action should be quantized.

## How to use it

In the [selected wiring](reroute-wiring.csv) call settings 4, 5, 7 the plus side and 1, 2, 3, 8 the minus side. For each path in the table measure the delay in the plus setting minus the delay in the minus setting, after subtracting the controlled common time. All inputs are signed durations.

| Path | 15 | 17 | 24 | 25 | 34 | 37 | 48 | 78 |
|---|---|---|---|---|---|---|---|---|
| Example $x_e$ in ps | $2\sqrt2$ | $-2$ | 4 | −4 | 2 | 0 | 2 | −2 |

1. Open the [34 sums](travelsum-sums.csv). Each row lists paths whose **signed differences are simply added**. For each group of rows with the same first column, subtract the smallest sum from the largest.
2. Take the largest of the three ranges. That is $B$. In the example the top sum is $x_{15}+x_{24}+x_{37}+x_{48}$, and the bottom sum is $x_{17}+x_{25}+x_{34}+x_{78}$.
3. If the random delay range has width $W>0$, the infimum of the classical mean cost per scheduled gate is
$$
 \boxed{\frac{\max(0,1-B/W)}7.}
$$
At one nanosecond the example gives .1407388 to the displayed precision. A zero infimum need not be attained and concerns only the cost. The single-photon comparator still comes from the projection and time-window integral in [78R](twotimes.md).

## Where the list comes from

Let $P=\{4,5,7\}$ and $Q=\{1,2,3,8\}$. The paths form a bipartite graph between them. Station A has two other names 13 and 28, both within $Q$. As shown in [78T](countends.md), it suffices to consider three fixed choices for A. Remove settings already covered by a private mark from the public matching problem. There is a larger side $H$ and a smaller side $R$ in each remaining graph.

| A answers on | $H$ | $R$ | Distinct sums |
|---|---|---|---|
| neither | 1, 2, 3, 8 | 4, 5, 7 | 16 |
| 13 | 4, 5, 7 | 2, 8 | 9 |
| 28 | 4, 5, 7 | 1, 3 | 9 |

Match every member of $R$ to a different neighbor in $H$. This leaves one $H$ member over. From this last member optionally take **one** additional original public path. It may lead to a setting removed by A. Add the signed timing differences over the resulting set. Remove duplicate sums with identical path lists. This produces the table. Taking a path to an already marked setting in this calculation may seem surprising. Such a path limits where an arrival can stand alone at a window end, even when the other end is already marked.

## Proof

**First use integer units.** Suppose the differences in units of a common step are integers and the interval contains $N$ steps. The [cell construction](clockgraph.md#exact-reduction) is exact for continuous target times. A time $t$ at $i\in H$ corresponds along a public path to $t+g_{ij}$ at its opposite end $j$. Thus $g=-x$ when $H=Q$ and $g=x$ when $H=P$, in the units chosen. The whole list may be negated without changing its range.

For each private choice, [78T](countends.md#proof-of-the-width-law) gives the number of unavoidable errors over the $7N$ cells as $(N-K)_+$ for a fixed integer $K$. We need only identify this number at sufficiently large $N$. Use half-open intervals starting at 0. A point is required if **all** its original time partners lie inside the window. Otherwise it can be marked singly. Partners at settings already covered by A still affect this requirement.

Every proper subset of $H$ can be matched into $R$. To check it, remove each possible single member of $H$ in turn and use the two-neighbor lists $1\mapsto57$, $2\mapsto45$, $3\mapsto47$, $8\mapsto47$. Similarly all of $R$ can be matched into $H$. Each base matching gives an injection for the corresponding required points at all times, since translation on each edge preserves distinct times. Therefore the only possible positive deficiency is on $H$, and a set with positive deficiency must use every type of vertex in $H$.

**Why intervals suffice.** For time window $I$ choose the inclusion-largest set $S_I$ maximizing
$$
 |S|-|\Gamma(S)|
$$
over required points of $H$. Neighbors here are surviving points of $R$. The union of two maximizers is again a maximizer by supermodularity, so the largest one exists. If $I\subset J$, the same inequality applied to $S_I,S_J$ shows their union maximizes for $J$ and their intersection for $I$. Hence $S_I\subset S_J$. Shifting a window shifts its largest maximizing set by the same amount.

For each type $i$ consider all appearances in these largest sets on windows $[0,N)$ of any size. There is a smallest distance $l_i$ from the left endpoint ever reached, and a smallest number $r_i$ of cells left to the right. They exist because positive deficiency eventually requires every type. Fix finite windows witnessing those minima. By placing every translate of each witness window inside a sufficiently long window, nesting supplies every point of type $i$ from $l_i$ to $N-1-r_i$. The two ranges of translates overlap once the new window is long enough. By definition no further point is possible. Thus the largest maximizing set eventually consists of **one interval per type**. This step explains why arbitrary gaps in a receiver's firing schedule do not require a long optimization here.

**Separate the two ends.** At the left end we must have
$$
 l_i\ge L_i=\max(0,\max_{j\ {\rm original}}-g_{ij}).
$$
The corresponding right bound is obtained by negating $g$. For large $N$ the translated intervals reaching a surviving neighbor $j$ all overlap. Their union begins at $u_j=\min_{i\sim j}(l_i+g_{ij})$. Since $|H|-|R|=1$, subtraction of the union lengths gives
$$
 K=A(g)+A(-g),\qquad
 A(g)=\min\left\{\sum_{i\in H}l_i-\sum_{j\in R}u_j:
 l_i\ge L_i,\quad u_j\le l_i+g_{ij}\text{ for }i\sim j\right\}.
$$
Indeed the actual maximizing set supplies feasible endpoints. Conversely any two fixed feasible endpoint lists supply intervals for sufficiently large $N$, with the best $u_j$ given by the displayed minimum. Improving either end alone would then improve the maximal deficiency. This proves the separation without assuming that an optimal reader itself fires in single intervals.

**Solve a small assignment.** The dual of the left-end minimum puts nonnegative weights on the surviving links, summing to one at each $j$ in $R$ and at most one at each $i$ in $H$. Its objective is
$$
 \sum_i L_i\Big(1-\sum_j w_{ij}\Big)-\sum_{ij}g_{ij}w_{ij}.
$$
These are the ordinary fractional assignments. One may fill the missing unit with a dummy column. The resulting doubly stochastic matrices are convex combinations of permutations respecting the support, so a best integral assignment exists. The endpoint minimum has an integral optimizer as well. For any feasible real endpoints take common random rounding $\lfloor z+\theta\rfloor$ with uniform $0\le\theta<1$. It preserves the integer difference constraints and the mean objective, hence some rounding is at least as good. Feasibility and boundedness follow from the lower bounds on starts and the existence of a matching. Finite linear programming duality therefore applies with no integer gap.

For an assignment leaving $i$ unused, its dual value is the negative sum of its delays plus $L_i$. The latter chooses the best of zero or one extra negated original delay. So $A(g)$ is the negative of the smallest allowed sum, and $A(-g)$ is the largest sum. Their sum is precisely the range. Maximizing $K$ over the three A choices proves the rule. [78T](countends.md) gives arbitrary widths. For real profiles take commensurate approximations. The left side is continuous by [78V](clockerror.md) and so is the finite maximum on the right. No physical time rounding is required.

## The sharp calibration rule

Every difference of two allowed sums has coefficients in $\{-1,0,1\}$. The duration $B$ is the maximum of 201 distinct linear forms after duplicates are removed. It follows at once that
$$
 \boxed{|B(x)-B(y)|\le\sum_e |x_e-y_e|.}
$$
A single displaced path attains equality, as in [78V](clockerror.md). Unlike a bound on averaged responses, this bound applies directly to the time scale. It replaces the square-root estimate and supersedes the mesh search for this exact private case.

In the example the winning coefficients are $(1,-1,1,-1,-1,1,1,-1)$. The next distinct linear form is 2 ps lower. Independent errors of at most .001 ps cannot change that winner. Moving all inputs to opposite corners in its signed direction attains both extrema $12+2\sqrt2\pm.008$ ps. If the second entry is instead $2\sqrt3$ ps, the winner drops that coordinate. The answer is $10+2\sqrt2$ ps with width .014 ps under the same allowances. The [calibration file](travelsum-calibration.csv) certifies the separation from every competing form using rational enclosures. Common-mode calibration errors may give a smaller range.

## Checks and limits

Run **python3 LocalExchange/travelsum.py** in the [recorded environment](README.md#replay), seed 78023, with the two saved 78T tables present. All three ranges agree exactly with the 384 old profiles. For 150 fresh cases the code solves the two endpoint linear programs independently and checks a separate time-expanded assignment at 2,241 profile, private choice and width combinations. Each integer cost agrees. In the combined 534 comparisons, forcing the extra path changes the answer in 262, ignoring deleted neighbors in 18 and fixing A silent in 18. These are mathematical checks, not additional laboratory trials.

The conventional photon calculation is still shorter for predicting counts. The main simplification is on the classical side. What looked like an optimization across all possible response functions now uses a fixed list of sums of eight measured differences. It does **not** handle arbitrary waveform changes, imperfect independence or a private path with unequal travel times. The [more conservative 78R decision](twotimes.md#falsification-and-limits) remains in place. Can we price errors on the two private paths just as directly?

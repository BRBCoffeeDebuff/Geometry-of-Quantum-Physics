# 78T · One time scale for every window

[Index](README.md) · [Prior work and test design](countends-protocol.md) · [Program](countends.py) · [Data](countends-data.csv) · [Unequal shifts](countends-trials.csv) · [Noninteger widths](countends-widths.csv) · [Replay](README.md#replay)

**One length of time describes a whole family of experiments.** In [78S](clockgraph.md) we drew a new timing diagram every time the experimenter changed the range of random delays. With the private paths exactly repeated, we can solve one diagram and predict all those best possible scores.

Imagine making the range of delays wider. Near the ends a particular arrival can belong to only one setting and can give away the answer. In the middle it might belong to either. The wiring gives a fixed amount of time $B$ by which the readers can reduce their mistakes. For a range of width $W$ the smallest average cost is
$$
 \boxed{\min\mathbb E L=\frac{1}{7}\max(0,1-B/W).}
$$
Here $B$ and $W$ are durations. $L$ counts missing or extra reports as in [78Q](threecounts.md). This is a bound on a classical imitation. It does not describe the travel time of a photon.

![Minimum score versus range of delays for three arrangements. A count of the 256 sign patterns shows the spread of possible time savings.](countends.png)

For example let each of eight public timing differences have magnitude 4 ps. Depending on the signs, $B$ ranges from 4 to 32 ps. At $W=1$ ns the examples on the left give 14.23, 14.11 and 13.83 errors per hundred launches. The best scoring strategy may change with the range. The formula makes no prediction that an arbitrary actual detector attains it.

## Precise domain and the one calculation

Use the four receivers, two independent target times and seven settings of [78R](twotimes.md). Require zero difference at the two occurrences of each of A's private names 13, 28. For now write the public delay differences as $x_e h$, with $x_e$ integers and $h>0$ a common time unit. The range $W>0$ can be **any** real number. All timing and response assumptions of [78S](clockgraph.md) remain, including a local clock able to distinguish time and a generic classical probe for attaining the bound.

Take $H=\max(1,\sum_e|x_e|)$. Build the diagram at width $Hh$. The exact number $C$ of unavoidable uncovered setting-time points in that diagram gives $B=(H-C)h$. A smaller unit for the same delays makes a larger diagram but must give the same $B$ by the formula. We give a direct way to find $C$ below.

## Proof of the width law

Start with width $Nh$. The fractional part of the common time within a step is independently uniform. For each such part, [78S](clockgraph.md#exact-reduction) reduces the problem to covering the seven sets of $N$ points with disjoint pairs or singletons. Divide the number of uncovered points by $7N$ at the end. Write $P=457$ and $Q=1238$ for the two sides. At each private name a minimum is attained with a fixed bit, because its two probabilities coincide and the objective is affine in that probability. The private clock remains independent of the common one.

**Fix the two private bits.** Delete vertices of $Q$ already marked by A. A public answer incident to one such vertex can be removed, since this saves one error there and costs at most one at its other end. Crucially, such a deletion does *not* create a free answer at the surviving end. Free answers occur only when the corresponding time is actually **outside** the window.

Consider a finite set of allowed integer times $I$ in the infinite translated graph, in which every public edge connects $(q,j)$ to $(p,j-x_e)$. A surviving vertex is required if it has no free answer, that is, it and **all** its original neighbors have times in $I$. For a subset $S$ of required vertices on one side let $\Gamma(S)$ be its neighbors in the infinite graph after private deletions. They all have times in $I$. By the deficiency form of Hall's theorem, the smallest possible number missed on that side is
$$
 d(I)=\max_{S\ \mathrm{required\ on\ this\ side}}\{|S|-|\Gamma(S)|\}.
$$
Indeed one can add this many universally available dummy partners, apply Hall and remove the dummies. The empty set is allowed. The two sides' minima hold simultaneously. Combine matchings optimal on each side using their alternating chains. On an even path both endpoints are on the same side, so take that side's matching. On an odd path one matching covers both endpoints. On cycles either works. Fill any uncovered optional points with their free answers. Thus the total deficit $C(I)$ is the sum of the two side deficiencies.

**Shift the window by one cell.** If $S,T$ maximize the one-side expression for time sets $I,J$, then $S\cup T$ is eligible for $I\cup J$ and $S\cap T$ for $I\cap J$. The neighbor set of the union is the union of the neighbors. For the intersection it is contained in the intersection of the neighbors. Consequently
$$
 d(I\cup J)+d(I\cap J)\ \ge\ d(I)+d(J).
$$
This is the [standard supermodularity of deficiency](countends-protocol.md) applied with moving time boundaries. For consecutive intervals of length $N$ offset by one, translation symmetry and addition over both sides give
$$
 C_{N+1}+C_{N-1}\ge2C_N.
$$
Here $C_0=0$. Thus the successive increments are nondecreasing integers.

**Only zero and one are possible increments** for either zero or one private name switched on. For no private marks one may always cover six settings with 17, 25 and 34. With 13 on, use 25 and 48. With 28 on, use 15 and 37. Choosing a name here means firing at every time on both appearances. These give $0\le C_N\le N$. The first increment is nonnegative. If any increment exceeded one, sufficiently long windows would contradict the upper bound. Conversely, in the signed count, a public edge can contribute an imbalance of at most $|x_e|$ cells. The [78R argument](twotimes.md#the-cost-of-finite-time-windows) or a direct count gives $C_N\ge N-\sum_e|x_e|$. So the increments must eventually equal one. For each fixed case
$$
 C_N=(N-K)_+,\qquad 0\le K\le H,
$$
where $(x)_+=\max(x,0)$. This also proves that $K$ is known by width $H$ even if $C_H=0$.

Both private names on cannot do better. All of $Q$ is then marked. At $P$ only vertices with a free answer can be covered without penalty. Turn off 28 and cover its two settings with 25 and 48. This covers 5 and 4 as well, keeping any free answers needed at 7. Thus it suffices to choose the **largest** $K$ from the first three cases. In [mixed profile 42](countends-trials.csv), silently ignoring A would give seven steps saved instead of eight.

**Fractional widths.** Write $W/h=N+f$ with $0\le f<1$. A fractional coordinate $u\in[0,1)$ has $N+1$ available integer positions if $u<f$ and $N$ otherwise. Integrating the minimum number of uncovered positions gives $(1-f)C_N+fC_{N+1}$. The same private bits maximize $K$ at both sizes. The readers can choose their public schedules separately for the two ranges of $u$. Normalization is $7(N+f)$. Because $K$ is integral, the interpolation equals $(N+f-K)_+$. This proves the formula including $W<h$.

## Counting a diagram without a matching solver

Each unmarked point of $Q$ has only two public possibilities. Keep $P$ points as vertices and process each $Q$ point once.

1. Mark a $P$ vertex as available for free if it has an appearance with no time partner. Do this before private deletion.
2. A $Q$ point with fewer than two actual partners can take a free answer. If it has one actual partner, that $P$ vertex may instead be covered with it. Mark that $P$ vertex as available for free too. No such $Q$ point can be claimed by two different $P$ vertices.
3. A $Q$ point with two partners becomes an edge between them. Assigning an edge to an endpoint covers both the original point and that vertex.

In a connected group with $a$ edges and $b$ vertices, if $a\ge b$ the unavoidable deficit is $a-b$. Use a spanning tree plus one extra edge. Direct the resulting cycle around itself and the trees outward. Every vertex then receives an edge. If $a=b-1$, root the tree at a free vertex if one exists and direct every edge away from the root. The deficit is zero with a free root and one otherwise. Include isolated vertices. These counts are sharp by the number of available endpoints. This specializes a [known degree-two matching argument](countends-protocol.md) with an extra boundary rule. Incorrectly omitting these free roots can give ten errors in the aligned eight-step example, for which the exact answer is seven.

## Checks, simplicity and limits

Run **python3 LocalExchange/clockgraph.py** first if its saved data are absent, then **python3 LocalExchange/countends.py** in the [recorded environment](README.md#replay), seed 78020. No matching implementation is imported from 78S. The component counter agrees with its 768 reference results, and with separate dense assignments for all four bit patterns at widths 1 through 8 on all 256 sign patterns. Additional checks cover widths through 24, 128 profiles with shifts of magnitude up to three, and a held-out width of 127. Integrating the fractional residue by 100,000 uniform samples per case agrees within .00014 in mean cost. This integration checks the fractional-width argument, not independent photon trials.

The [edge-balanced loop route](countends-protocol.md) suggested a way to study the middle of a long strip. It became unnecessary. The short deficiency proof gives the exact change at **every** width. This is a real simplification of the comparison. It still assumes the temporal structure of the fields and private control. No new statistical decision is claimed. The photon gate must be calibrated for each changed range. What remains when the delays have no exact common unit?

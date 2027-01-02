# 78U · A clock without a common tick

[Index](README.md) · [Prior work and test design](uncutclock-protocol.md) · [Program](uncutclock.py) · [Data](uncutclock-data.csv) · [Rational tests](uncutclock-rational.csv) · [Calibration](uncutclock-calibration.csv) · [Controls](uncutclock-controls.csv) · [Replay](README.md#replay)

**The time unit in the diagram can go away.** The [previous calculation](countends.md) joined arrivals in cells of equal duration. Real travel times need not be whole multiples of any common step. We can still describe the best possible error rate by one duration $B$.

![Using progressively smaller auxiliary cells to enclose the duration B. Input calibration errors eventually limit what the calculation can tell us.](uncutclock.png)

There is a trap. A receiver could alternate yes and no every picosecond. Move the pulse one picosecond and nearly every answer changes. Give the reader finer timing and the same thing can happen with an arbitrarily small shift. The proof controls the **best cost among all allowed readers**. It gives no such protection to the answer of one fixed device.

## Statement

Keep [78T's experiment and assumptions](countends.md#precise-domain-and-the-one-calculation), including exactly repeated private paths at A and pure time translations everywhere. Write $x\in\mathbb R^8$ for the eight public timing differences in physical units, in path order 15, 17, 24, 25, 34, 37, 48, 78. A positive difference means later at the end in $P=457$ than at the end in $Q=1238$. For every $W>0$ use independent continuous uniform target delays of width $W$. There exists $0\le B(x)\le\sum_e |x_e|$ such that
$$
 \boxed{\inf_{\rm readers}\mathbb E L=\frac{(W-B(x))_+}{7W}.}
$$
The infimum is over the waveform family in [78S](clockgraph.md), with an arbitrary readable pulse and measurable local decision functions. There is no proof here that a minimizing measurable rule exists for every real profile. This distinction matters for [measurable matching problems](uncutclock-protocol.md).

For instance choose $x=2(\sqrt 2,-1,2,-2,1,0,1,-1)$ ps. The [rational enclosures](uncutclock-data.csv) give $14.8041<B<14.8527$ ps. At a width of one nanosecond the best error cost lies between .1407353 and .1407423. If each input difference can be off by one femtosecond, the [same method](uncutclock-calibration.csv) gives a wider enclosure from 12.6650 to 17.0016 ps. This is a certified outer range, with no assertion that all its values occur.

## Proof in two directions

Define $F_x(W)=7W\inf\mathbb E L$. At a fixed prior state the private responses can be set to fixed bits as in [78S](clockgraph.md). The remaining decision for each public name can be described by a measurable binary function $f_e(t)$ of local arrival time. Translate the coordinate separately for each name so its $Q$ end sees $f_e(t)$ and its $P$ end sees $f_e(t+x_e)$ for $0\le t<W$. The lower bound allows every such function. The upper construction can realize finite interval functions using the distinguishable pulse of 78S. To express the infimum one may equivalently give each name arbitrary measurable time responses, since a classical input with distinguishable path powers and a readable timestamp implements them in this idealized model. Suppress guards for the minimum.

### A finite comparison

Choose an auxiliary $h>0$ and profile $y$ with $y_e/h$ integral. Take $W=Nh$ for now. Then
$$
 \left| F_x(W)-F_y(W) \right|
 \le W\sum_e\min(1,|x_e-y_e|/h). \tag{1}
$$

**An upper construction.** Use the exact $y$-optimal cell schedule from 78S, constant throughout each cell of size $h$ and extended with zeros on unused cells. At a $P$ occurrence the change $x_e-y_e$ can move a decision to another cell only on the indicated fraction of time, at most. The $Q$ end is unchanged. Changing one flag changes the cost by at most one. Integrate and sum to obtain the upper direction of (1).

**A lower bound that permits arbitrary oscillations.** Start with any responses under $x$. Store their **averages** on each length-$h$ arrival cell. In a setting-time cell the mean cost is at least the absolute deviation of the mean number of marks from one. At the $Q$ end these means use the stored cells directly. At the $P$ end replace the shifted average by the corresponding $y$ cell average. The two intervals overlap except for length at most $|x_e-y_e|$ at each unmatched end. A function between zero and one has means differing by at most $\min(1,|x_e-y_e|/h)$. This requires no regularity of its point values. The total cost correction is at most the right side of (1).

What remains is a fractional assignment on the $y$ diagram. Its total absolute deviation cannot improve on the exact integral minimum. To see this, keep the fixed private bits and reduce fractional answers until all vertex loads are at most one. Removing weight at an overloaded vertex down to one saves the amount removed there and increases cost by at most that amount at the other end. Remove links into already occupied private vertices by the same argument. Unpaired links are allowed only at genuine boundaries. For any required set on one side, its total coverage cannot exceed the number of neighbors since each has capacity one. Its uncovered weight is therefore at least its Hall deficiency. Adding the two sides' maxima gives the exact integral optimum for those private bits by [78T](countends.md#proof-of-the-width-law). Minimize over the bits. This proves the lower direction of (1).

### Passing to real travel times

Choose a fixed time $A>\sum|x_e|$. There are arbitrarily large positive integers $q$ such that the eight numbers $qx_e/A$ are simultaneously as close to integers as desired. For completeness, place the fractional parts of $j x/A$ for $0\le j\le m^8$ into $m^8$ equal boxes of side $1/m$ on the unit cube. Two lie in the same box. Their index difference works with error at most $1/m$. If the resulting positive integers stay bounded along a subsequence, some fixed integer gives exact equality, and its multiples suffice.

Put $h=A/q$ and round $x$ to the closest profile $y$ on this mesh. Along such a sequence $h\to0$ and the sum of the eight **relative** rounding errors tends to zero. Since $\sum|y_e|<A$ eventually, [78T](countends.md) and (1) at $W=A$ show
$$
 B(y)=A-F_y(A)\longrightarrow A-F_x(A)=B.
$$
In particular $0\le B\le\sum|x_e|$.

For any other positive width $W$ choose integer multiples $W_q$ of the same $h$ approaching $W$. The integrated cost of a fixed choice of responses and private bits changes by at most $14|W-W_q|$, since there are seven integrals with integrands between zero and two. Taking an infimum preserves that Lipschitz bound. The private target interval causes no extra change because the optimal bits can be constant. Apply (1) at $W_q$. It follows that $F_x(W)$ is the limit of $(W_q-B(y))_+$, giving the claimed formula. The construction proves equality of values without extracting any limiting reader.

### What the numbers certify

Whenever both profiles have total absolute delay at most $A$ and $A/h$ is integral, (1) gives
$$
 |B(x)-B(y)|\le A\sum_e\min(1,|x_e-y_e|/h).
$$
For the example the program takes $A=28$ ps and $h=2/q$ ps, checks exact square-root brackets by integer squaring and intersects successive rational enclosures. It adds each calibration allowance before division by $h$. At $q=408$ the exact-input interval has width below .049 ps. Replacing the second coefficient by $\sqrt3$ gives a weaker certified interval from 12.4020 to 13.2548 ps at the searched resolutions.

**Important distinction.** Choosing a small mesh is insufficient by itself. The mismatch relative to that mesh matters. The argument leaves the physical target times continuous. It cannot justify digital random controls against arbitrary readers. An actual reader can see the small residues directly in that separate experiment.

## Reproduction and decision

Run **python3 LocalExchange/uncutclock.py** in the [recorded environment](README.md#replay), seed 78021. A sparse connected-component calculation and an independent full assignment agree on the coarse cases. The 144 fine rational profiles use denominators 3 through 37, with fractional window tests. In one case simple rounding predicts six time units saved and the exact answer is $19/3$. All exact values fall in their certified intervals. The [timing control](uncutclock-controls.csv) checks alternating flags with 100,000 independent times. Even a shift of $2^{-20}$ times the range can flip every answer.

This removes a mathematical restriction on the public travel times. It leaves the assumptions of exactly matched private arrivals, continuous independent controls and pure translations. There is no new experimental decision. The [78R](twotimes.md) test remains the conservative design when the private timing errors are also nonzero. Can a direct regularity bound on $B$ replace the increasingly expensive search for a favorable mesh?

# Bounding a shared phase ambiguity by the cost of zero settings

[Reader](anchorpaths.md) · [Literature](anchorpaths-protocol.md) · [Checks and data](anchorpaths-check.md)

## 1. Problem and results

Use the conserved-total model of [46T](movingmean-proof.md) on $d$ paths. A column $c_j$ of the profile array has nonnegative entries and Euclidean norm one. Columns are distinct. The maximum phase $q$ is in radians at target energy $E$. Row $r$ couples to $Y_r(s)=\sum_k c_{rk}P_k(s)$ where the local fractions are nonnegative, jointly commuting at each time and sum to at most $I$ in each fixed-total sector. Unmonitored spill contributes zero. In particular $\sum_rY_r^2\le I$. No commutation across time is needed. At $H/E=\lambda$, $t=q\lambda$ is the angle budget. The generator on the unit interval is $itY_r(s)$.

Assume a single calibrated mean $\sum_j w_j\mathbb E_j\lambda\le1$ with all $w_j>0$, $\sum_j w_j=1$. The optical experiment separately verifies a baseline and the diagonal phase targets $D_r|j\rangle=e^{iqc_{rj}}|j\rangle$ by the [46N Choi projections](arcaddress-proof.md). The optical reference remains maximally entangled. The weights are for the energy account only.

* With $q=\pi/2$, a uniform mean and two circular rows, exact passes **do not suffice in general**. Section 2 gives an equally spaced example.
* With $q=.25$, two circular rows containing both axes and weights .4 on each axis, .2 distributed positively over the others, exact passes force whole routing throughout the undisturbed hold, almost everywhere. Two active rows are minimal with spill in this positive class. One row permits a smaller label to be reproduced by diluting the largest with spill. For $d=2$ use [46T](movingmean.md).
* With $q=.10$ and a uniform mean, three rows suffice for every $d\ge3$. This is an upper bound. The failure of a particular two-row design is not a general lower bound.

## 2. A stationary counterexample at 32 paths

Write $c_j=(\cos j\Delta,\sin j\Delta)$, $\Delta=\pi/62$, $j=0,\ldots,31$. Here the index zero is the first **named** path. Let $q=\pi/2$ and
$$
 h=.8\sin\Delta,\quad p=(1-\sqrt{1-2\sin^2(qh)})/2,\quad
 u=\arctan(p/(1-p))/q .
$$
Give each tagged path a coherent superposition of two joint energy eigenstates. In either eigenstate the effective phase coordinates, in units of $q$, are $y=c_j+(\xi,\xi)$. Use the following probabilities for the offset $\xi$.

| Input | First offset and weight | Second offset and weight |
|---|---|---|
| Either axis | 0 with $1-p$ | 3 with $p$ |
| Interior | $-h-u$ with $1/2$ | $h-u$ with $1/2$ |

All coordinates are nonnegative since $h+u<\sin\Delta$. The weighted mean of $e^{iq\xi}$ is the **same** $g=1-p-ip$ on every path. Indeed the interior average is $e^{-iqu}\cos(qh)$, with the stipulated magnitude and argument. The extra phase is common to the two rows on a given eigenstate.

Realize $y$ by nonnegative energy amounts on the two directions bracketing it. Its least total cost is the sum of the two coefficients. A supporting line on the circle proves optimality. Let $v$ be the vector of square roots of the two weights and $f$ its entrywise product with the two phase factors. The vectors $v,(f-gv)/\sqrt{1-|g|^2}$ are orthonormal in each tag. One fixed retrieval maps them respectively to the correct label times environment states 0 and 1. Thus on the baseline the environment is 0 and on either active row it is $g|0\rangle+\sqrt{1-|g|^2}|1\rangle$, independent of label. All three optical channels are exactly correct, including coherences. The extra room in the apparatus and coherent decoding are permitted. The phase interventions preserve the total. No energy-preserving restriction is imposed on the subsequent readout.

For an analytic upper bound on the mean, realize the extra 3 on each axis using those axes, at cost 6 on that branch. For the interior let $C=\cos j\Delta$, $S=\sin j\Delta$. The shifted direction lies between the neighboring directions on either side of $c_j$ because $|\xi|\le h+u<\sin\Delta$. Indeed $|\xi|\,|\cos((j\pm1)\Delta)-\sin((j\pm1)\Delta)|\le\sin\Delta$ controls the corresponding determinant. The adjacent chord cost is
$$
 1+\xi(C+S)+|\xi|\,|C-S|\tan(\Delta/2).
$$
Hence the total excess summed over inputs is bounded above by
$$
 12p-u(\cot(\Delta/2)-1)+h\tan(\Delta/2)\sqrt{30(30-\cot\Delta)}<0 .
$$
Here $\sum_{\rm int}(C+S)=\cot(\Delta/2)-1$ and $\sum_{\rm int}(C-S)^2=30-\cot\Delta$. Use Cauchy–Schwarz. For instance $p<.00204$, $u>.00128$, $\cot(\Delta/2)-1>38$, $h<.04056$, $\tan(\Delta/2)<.0254$ and the square root is below 17.7, by the elementary sine and cosine series. The [least-cost realization](anchorpaths-levels.csv) averages .9994458. To require mean exactly one, use the slack on unmonitored spill.

There is an easier but less symmetric example. At 16 paths place the interior angles within .055 of $\pi/4$. Subtract .6 from both coordinates of every column, adding 4 to any negative result. Realize the resulting coordinates on the two axes. Both rows acquire only the common phase $-.6q$. Each endpoint costs 3.8, each interior at most $\sqrt2-1.2$. The uniform mean is below .67. This fails when the endpoints carry the larger calibration weights.

## 3. A supporting inequality for a moving system

With exact optical passes, $W U_r V|j\rangle=e^{ia_{rj}}|j\rangle f_r$, $a_{rj}=qc_{rj}$, for one unit environment vector per setting. Include $U_0=I$ as baseline. For each sector write $z_r=\langle v|U_r(1,0)|v\rangle$ on the normalized component of the input path. Then $\mathbb E_j(e^{-ia_{rj}}z_r)=g_r=\langle f_0|f_r\rangle$ is independent of label. Define
$$
 B(z)=k(1-\Re z)-\Im z,\quad
 L_a(z)=a-B(e^{-ia}z).
$$
Use $(q,k)=(.25,.10)$ or $(.10,.05)$. If $\theta=\arccos\Re z$, then
$$
 L_a(z)\le a+\sin(\theta-a)-k(1-\cos(\theta-a))\le\theta .
$$
For the first inequality maximize the positive coefficient $\cos a+k\sin a$ of $\Im z$ at fixed real part in the unit disk. For the second use $\sin x\le x$ for $x\ge0$. For $-a\le x<0$, use $(y-\sin y)/(1-\cos y)\le (y/3)/(1-y^2/12)<k$ at $y=-x\le q$. Equality requires the phase $z=e^{ia}$.

By the backward curves of [46Q](during-proof.md), $\sum_r\theta_r^2\le t^2$ for $\theta_r=\arccos\Re z_r$. Thus for the current input $j$,
$$
 P_j=\sum_r c_{rj} L_{a_{rj}}(z_r)\le t.
$$
Equality for positive $t$ requires $\theta_r=qc_{rj}$ on every positive coordinate, zero angle on the rest, $t=q$ and equality of the shortest arcs at constant speed. This implies $Y_r(s)v=c_{rj}v$ at almost every time, including the zero coordinates since their squared speeds must vanish. The unit column exposes itself among the other unit columns and spill. Hence exactly the named receiver holds all the energy. At $t=0$ equality is impossible because a positive coordinate has $\theta_r=0<a_{rj}$.

## 4. What a zero coordinate costs

Assign nonnegative numbers $Z_{rj}$ only to coordinates with $c_{rj}=0$, with $\sum_r Z_{rj}\le1$. They allocate a portion of the slack in $t-P_j$. For any row and $t\le\pi-2\arctan k$, $B(z_r)\le0$. In fact the curve centered at half the phase budget as in [46Q](during-proof.md) gives
$$
 \Re(e^{-it/2}z_r)\ge\cos(t/2)
$$
for this range, hence $\Im z_r\ge\cot(t/2)(1-\Re z_r)$ when $t>0$. The zero case follows directly.

At larger $t$, use $B(z)\le k+\sqrt{1+k^2}$ and $P_j\le q+(\sqrt{1+k^2}-k)\|c_j\|_1$. For the two-row array only axis inputs are assigned credit, with norm one. For the three-row array below every norm is at most 1.05. Substitution gives
$$
 t-P_j\ \ge\ 1.6\sum_r Z_{rj}\max(0,B(z_r)).
$$
For clarity in the first case the available slack at large $t$ exceeds $2.94-1.155=1.785$, greater than $1.6(1.105)$. In the second it exceeds $3.04-1.10=1.94$, greater than $1.6(1.052)$. Unassigned columns need only the basic inequality.

Write $C_r=\sum_j w_j c_{rj}$, $A_r=\sum_j w_j Z_{rj}$. Average the inequality and use the common $g_r$ and convexity of the positive part to obtain
$$
 q\ge \mathbb E t\ge q+\sum_r\left[1.6 A_r B(g_r)_+-C_r B(g_r)\right].
$$
If $0<C_r<1.6 A_r$ on each row, every bracket is nonnegative and vanishes only at $B(g_r)=0$. Thus $\mathbb E P_j$ averaged over the input weights equals $q$ and $t=P_j$ almost surely. Section 3 proves the conclusion. The finite number of columns permits a common full-measure set of times. Born probabilities on superpositions then follow as before.

## 5. Designs and costs

* Two rows. Put zeros on the opposite axes and allocate each axis fully to its zero coordinate. With weights .4 on each end and .2 total in the interior, $C_r\le.6<1.6(.4)$.
* Three rows. For $d=3$ or $d\ge6$, assign inputs cyclically to three groups of sizes differing by at most one. In group $i$ use distinct columns $\cos u\,e_i+\sin u\,e_{i+1}$ with $0\le u\le.04$, including zero angle, indices cyclic. Assign credit to the unused coordinate $i+2$. With equal weights the ratio $C_r/A_r$ is at most $1.5(1+.04)<1.6$. For $d=4,5$ take the axes and one or two further columns in the first two coordinates, each .04 radians from its respective axis. Assign the extra columns to row 3, axes 1 and 2 to rows 2 and 1, and axis 3 to row 1 for four paths or equally between rows 1 and 2 for five. Direct substitution gives the strict ratio condition.
* Binary alternative. Give each label its own bit string. For each bit with both values test that grouping and its complement as in 46T. For any two distinct labels one grouping separates them. The pairwise proof gives the sum of their two mean totals at least two. Averaging pairs and using the uniform cap gives equality in every pair. Applying the two-path result on each separating row fixes each label's entire bit string. With both complementary groups controlled no spill can remain. This costs $2\lceil\log_2 d\rceil$ active patterns using labels $0,\ldots,d-1$.
* Remove the first axis from the clustered example, leaving 15 columns. Let $v$ be the remaining direction nearest that missing axis. Subtract $.8v$ from every column. On the remaining axis add $(4,4)$ to compensate by full turns. All resulting points are in the cone spanned by $v$ and the remaining axis. In these two coordinates each clustered point uses at most $.2$ on $v$ and $\sin(.11)/\cos(\pi/4-.055)<.15$ on the axis. The adjusted axis point costs less than 9 in total. Thus the mean remains below one with only a common phase change in each row. Coarse rounding can also duplicate columns as in [46N](arcaddress-check.md). These examples do not prove necessity of each axis for every design.

These are exact comparisons. The real control precision, the reliability of the prior energy bound and the cost of resolving nearby columns are separate concerns.

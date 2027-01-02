# 85P · When three early responses suffice

[Index](README.md) · [Prior work and test design](saturation-protocol.md) · [Program](saturation.py) · [Data](saturation-data.csv) · [Perturbations](saturation-trials.csv) · [Replay](README.md#replay)

A receiver is halfway through a pulse. It must put one answer on record now and will be tested on the phase of the whole pulse later. Can it treat two, three and every higher number of early photons exactly alike?

**Yes, for a range of demands.** At half the available early contrast it suffices to make the early yes probabilities .167749 for vacuum, .446248 for one photon and exactly 1 for all higher occupations, with the first two numbers rounded. The late contrast reaches .38456617 out of .40000000. The same grouping is optimal from 49.5% through 50.5% with the first two settings adjusted. At 25% it fails. A receiver with five response levels beats every receiver that always answers yes from two photons up.

![Best grouped responses and changes in phase contrast on lowering one early probability at a time. The shaded interval is certified.](saturation.png)

The right panel shows a trap. **All the isolated changes tried at 25% hurt.** But changing several probabilities together helps. The two statements fit together because a pair of adjacent occupations can start interfering in the no branch only when both have some probability of answering no.

## What was fixed

Use the [85N optical model and reduction](softalarm.md). Transmission is .6 and background is .25 photons per mode. One photon is prepared in the plus or minus combination of two successive modes, or the input is blank. The early yes probability difference between plus and blank is $.192s$. The later yes probability difference between plus and minus is $L$. Retain the early bit and quantum memory. All trials enter. The late test is optimized for phase. This problem allows an arbitrary ideal instrument.

Write $q=1/5$, $a_j=(4j-1)q^j$, $w_m=1.2288q^m$. At total occupation $m\ge1$ let $X$ have only symmetric neighboring entries $X_{j-1,j}=\sqrt{j(m+1-j)}$ in the basis with $j$ early photons. Let $D=\mathrm{diag}(e_0,\ldots,e_m)$ and $F(D)=\mathrm{tr}[(\sqrt D X\sqrt D)_+]$, where the subscript keeps the positive eigenvalues. Then

$$
 a\cdot e=s,\qquad L(e)=\sum_{m\ge1} w_m[F(D)+F(I-D)] .
$$

The $e_j$ are diagonal entries of the early yes effect. Global phase averaging preserves them and both contrasts. A coherent rotation conditioned on $j$ followed by reading just the bit attains the optimum with suitable later tests. The grouping rule sets $e=(y,x,1,1,\ldots)$ with $y=.6x+.4-s$. We prove uniqueness of the maximizing diagonal entries on the stated interval. Several instruments can implement those entries.

## Supporting the two branches

For any $Y\ge X$ and $Y\ge0$, $F(D)\le\mathrm{tr}(DY)$ by maximizing over tests. At a grouped point in the box below take

$$
 Y=D^{-1/2}(\sqrt D X\sqrt D)_+D^{-1/2}.
$$

This gives equality. The no branch has zero weights above one. Simply inverting on its support and filling the rest with zeros fails the constraint at the link from one to two. Instead put

$$
 a=\sqrt m,\quad b=\sqrt{2(m-1)},\quad t=\sqrt{(1-x)/(1-y)},\quad
 v=(\sqrt{at},\sqrt{a/t},b\sqrt{t/a},0,\ldots)^T,\quad
 Z=vv^T/2+(X_{2:m,2:m})_+ .
$$

Embed the inclusive tail block with zeros and omit unavailable entries. Then $Z-X$ is the same outer product with component 1 of $v$ negated, plus the positive part of the negative tail block. Both inequalities follow. Its weighted trace on $I-D$ is exactly $a\sqrt{(1-x)(1-y)}$.

Thus $g_j=\sum_{m\ge\max(j,1)}w_m(Y-Z)_{jj}$ gives a global upper plane for $L$ at this profile. The sums converge absolutely by geometric decay and polynomial bounds below. In the two free entries these are the partial derivatives, since the yes matrix has fixed rank and the no formula is smooth. An interior grouped maximum has $g_1+.6g_0=0$. If also $g_j/a_j>-g_0$ for all $j\ge2$, any other feasible profile has

$$
 L(e')-L(e)\le\sum_j(g_j+g_0a_j)(e'_j-e_j)\le0 .
$$

The inequality is strict if any pinned entry falls. Along the line the $m=1$ term alone is strictly concave since $\sqrt{xy}$ has strictly negative second derivative there ($s\ne.4$). All other terms are concave by the upper planes or [85N](softalarm.md).

## Exact interval check

Take $s\in[.495,.505]$, $x\in[.42,.48]$, hence $.147\le y\le.193$. The [verifier](saturation.py) covers the rectangle by 120 by 20 cells of width .0005. It uses rational arithmetic and integer square roots rounded outwards on a $10^{-10}$ lattice.

* For $m\le4$ each yes matrix has at most two positive eigenvalues, paired with their negatives by alternating signs. Their positive sum is $\sqrt{T+2\sqrt P}$, where $T$ sums the squared links $h_j=j(m+1-j)e_{j-1}e_j$ and $P$ sums products $h_i h_j$ for disjoint links $j\ge i+2$. This follows by expanding the tridiagonal characteristic determinant recursively. Bound the polynomials and their partial derivatives by opposite corners since their coefficients are nonnegative. Bound the divisions separately, omitting the $P$ term for $m<3$. Subtract the no costs $\sqrt m/(2t)$ in $x$ and $\sqrt m\,t/2$ in $y$.
* For $m\ge5$, $0\le Y_{00}\le\sqrt{mx/y}/2$ and $0\le Y_{11}\le\sqrt{m(y+2)/x}/2$. For $A=\sqrt D X\sqrt D$, use $2(A_+)_{jj}=|A|_{jj}\le\sqrt{(A^2)_{jj}}$. Sum the tails with $\sum_{m\ge5}w_m\sqrt m\le w_5\sqrt5[(1-q)^{-1}+q/(10(1-q)^2)]$ by the tangent at five.

The lower bound on $g_1+.6g_0$ at the left edge exceeds .00142. Its upper bound at the right edge is below −.00254. Throughout the box $g_0>.0930$. Hence the unique stationary point lies inside for each $s$.

For the infinite set of pinned entries use $\|A\|\le m$ since rotating the two modes diagonalizes $X$ to occupation differences $-m,-m+2,\ldots,m$. Thus $|A|\ge A^2/m$. At $j\ge3$, $r=m-j$,

$$
 Y_{jj}\ge [j+(2j+1)r]/(2m)\ge1/2,\qquad Z_{jj}\le\sqrt{j+(2j+1)r}/2 .
$$

The geometric average of $r$ is $1/4$. Concavity of the square root gives $g_j/a_j\ge-.768(\sqrt{1.5j+.25}-1)/(4j-1)>-.083$ since the magnitude decreases from $j=3$ by differentiation.

At $j=2$, $Z_{22}\le\sqrt{3r}/2+(m-1)t/\sqrt m$. For $r=0$, $Y_{22}=\sqrt{x/[2(1+y)]}$. Otherwise $Y_{22}\ge[2(r+1)x+3r]/(2m)$. Bound at $x=.42,y=.193$ for $r=0,\ldots,4$ and use $Y_{22}-Z_{22}\ge-2(r+2)$ thereafter. Summing with weights $1.2288 q^r/7$ gives $g_2/a_2>-.08314$. This closes every inequality. The interval is sufficient. Its endpoints have no claimed transition significance.

## Counterexample at one quarter

At $s=.25$ the restricted scores at $x=.64,.66,.68$ put the middle strictly above both neighbors. Concavity puts the maximum between the neighbors and bounds it by twice the middle upper bound minus the smaller outer lower bound, by extending the opposite secant. The result is **below .396305**. The feasible profile

$$
 (.3396,.45,.76,.85,1,1,\ldots)
$$

scores **above .397136**. To enclose these four scores the program counts positive pivots of the tridiagonal matrix shifted by a rational trial value. The recursion starts at $-u$ and takes $p\mapsto-u-h_j/p$ with a changed trial on zero pivots. Inertia counts eigenvalues above $u$. Bisect each positive eigenvalue through total ten. Bound the remaining contribution by the unused part of the unrestricted $.4$ after subtracting $\sum_{m=1}^{10}w_m\sum_{k=m,m-2,\ldots>0} k$. This proof needs neither a fitted transition nor a numerical optimum.

## Replay and possible measurement

Run **python3 -B -S LocalExchange/saturation.py --check** for both proofs. The ordinary [replay](README.md#replay) also solves the scalar stationarity equation through total 16, checks scores and slopes through 24 and tries three perturbation sizes on three levels. At .50 the score agrees with [85N](softalarm-data.csv) within $10^{-6}$. The plotted slopes outside the box and finite perturbations are exploratory.

For a single held-out .25 comparison, first calibrate the channel on independent blanks and known inputs, including phase stability and mode overlap. Estimate the two contrasts on independent randomized preparations. For a measured early fraction within $\delta$ of .25 including uncertainty, the grouped ceiling is at most $.396305(1+4\delta)$. Indeed mix toward the all-yes rule or toward $(0,1,1,\ldots)$ to restore .25, using concavity. With $10^{10}$ independent shots per arm of each difference the joint error is at most $\sqrt{\log(3000)/10^{10}}$ per contrast at 99.9% coverage for two early tails and one lower phase tail by Hoeffding. Divide the early error by .192. Reject only the grouping constraint if the lower phase bound exceeds that adjusted ceiling including independent channel and readout tolerances. This is a demanding precision illustration. No hardware data were taken. Conventional quantum measurement supplies both predictions.

The simplification is three probabilities and one free setting after the constraint. The apparatus still owes a physical realization of those probabilities without learning the exact occupation. No action unit or individual outcome follows.

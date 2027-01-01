# 79N · One more calculation on the same record

[Index](README.md) · [Prior work and test design](fifthcheck-protocol.md) · [Program](fifthcheck.py) · [Data](fifthcheck-data.csv) · [Planning](fifthcheck-plans.csv) · [Selected](fifthcheck-chosen.csv) · [Mixtures](fifthcheck-mixtures.csv) · [Integration](fifthcheck-angular.csv) · [Samples](fifthcheck-trials.csv) · [Replay](README.md#replay)

**The same angle and the same yes/no record can do more work.** In [79M](thirdgap.md) the first angular average fixes the gross slope of the response. The third reveals an error that cannot vanish at 80% mean alignment. A receiver that comes closest to evading that test bends the curve in another way. A small contribution from the fifth angular polynomial makes that bend count too.

![The new lower bound and the planned sample totals for two equally sized confidence budgets](fifthcheck.png)

At mean forward polarization .8 and unit slope, the guaranteed discrepancy increases from .009722 to .014872 in score units. With the same concentration inequalities, the same target error probability and the same range of planning choices, the conservative requirement falls from **11.55 million to 5.04 million launches**. Neither number is a fundamental limit on sample size. The larger illustrative design in 79M had tighter tolerances and a different confidence budget.

## What to calculate

Keep all [79M assumptions](thirdgap.md), especially fully polarized individual inputs, one fixed nondecreasing response, independent uniform analyzer settings and binary records. Put $A=E r_3$, $z=n_3$, $Y=\pm1$, $L=3E[zY]$. For Legendre polynomials $P_j$ write $D_j=(2j+1)E[P_j(z)Y]$. Compute one score
$$
 S=-D_3+.03D_5 .
$$
The conventional signed projection rate $z$ gives zero. In the classical receiver class choose $b=2L/(3A)$ and define
$$
 f(x)=P_3(x),\quad p(x)=P_5(x)=x(63x^4-70x^2+15)/8,
$$
$$
 g(b)=7b(5b-4)/8,\qquad q(b)=11b(8-28b+21b^2)/16 .
$$
On the whole registered box $.794\le A\le.806$, $.991\le L\le1.009$,
$$
 \boxed{S\ge f(A)g(b)+.03p(A)q(b).}
$$
It is sharp for each $(A,L)$ in this box. Take one ring with $r_3=A$ and thresholds of magnitude $\sqrt{1-b}$. No exact fit to the quantum curve on that ring is implied.

## Why a small weight is safe

As in 79M, set $U=r_3$ and $B=1-T^2$ for the independent random threshold $T$. The addition formula and the integral of $P_5$ above threshold give
$$
 S=Ef(U)\,Eg(B)+.03\,Ep(U)\,Eq(B).
$$
In particular $P_4(T)-P_6(T)=q(B)$. Write the two nonnegative excesses as $X=Ef(U)-f(A)$ and $Z=Eg(B)-g(b)$. The tangent remainders from 79M are $\tfrac52(U-A)^2(U+2A)$ and $\tfrac{35}8(B-b)^2$. For the fifth terms, division by the respective remainders gives
$$
 R(u)=\tfrac{63}{20}\left(u^2+3A^2-\frac{2A^3}{u+2A}\right)-\tfrac72,\qquad
 H(v)=\tfrac{11}{70}[21(v+2b)-28].
$$
Use continuous values at repeated arguments. Therefore $Ep(U)=p(A)+xX$ and $Eq(B)=q(b)+yZ$ for weighted averages $x,y$ of these ratios, taking any permitted value at zero excess.

On the box, $-3.5\le x\le4.6$ and $0\le y\le4.5$. Indeed $u+2A>0$, $3A^2\ge2A^3/(2A-1)$, and for the upper bound use $u^2\le1$ and the endpoint bounds on $A$. The second ratio is linear. Also $f>.060$, $g>.070$, $-.41<p<0$ and $-.48<q<0$ there. All these comparisons are checked in rational arithmetic by the [program](fifthcheck.py). Subtracting the claimed floor leaves
$$
 (g+.03xq)X+(f+.03yp)Z+(1+.03xy)XZ\ge0.
$$
Each bracket is positive. This is why simply adding a much larger fifth-order weight can fail. For example keep $U=.8$, $b=5/6$ and split $B$ equally between $2/3$ and 1. Then $X=0$, $Z>0$ and $y=3.85$ by evaluating the affine ratio at the mean. At weight .1 the second bracket is negative.

## Checking a full tolerance box

For weight $k=0$ or $.03$ write $s_k=f(A)g(b)+kp(A)q(b)$. For fixed $A$ this increases with $L$ by the polynomial derivative bounds in the program. For fixed $L$ write $v=2L/3$. The second derivative in $A$ at weight zero is $-105v^2/(8A^3)-35v/2$. At weight .03 it is
$$
 v^3\left(\frac{43659}{6400}+\frac{6237}{1280A^4}\right)
 -v^2\left(\frac{43659 A}{1600}+\frac{4893}{320 A^3}\right)
 +v\left(\frac{6237 A^2}{400}-\frac{1631}{80}\right).
$$
This is below $20v^3-50v^2-10v<0$. Hence the minimum on any sub-box occurs at one of the two extreme alignments and the smallest slope.

## A single test and the budget comparison

[Planning table](fifthcheck-plans.csv) · [Selected designs](fifthcheck-chosen.csv). For the fifth-order design collect 1,723,608 independent classical polarimeter readings in $[-1,1]$ and 3,317,743 independent binary launches. At the fixed end reject the common response claim for the joint event
$$
 |\widehat A-.8|\le.003,\qquad |\widehat L-1|\le.004,\qquad
 \widehat S<.00624906343587
$$
using the unrounded half-floor in the code. The underlying box has half-widths .006 and .008. Bound absolute systematic errors in $A,L,S$ by .00015, .00035 and .0008 respectively, including any loss of purity, response calibration, angle error and missed launches. Without these limits the precision calculation does not apply. Independent source polarimetry must refer to the same input ensemble.

Orthogonality gives a variance bound $7+11k^2$ for the score per record and its absolute value is at most $7+11k$. Thus the extra term increases the variance bound by less than .15%. For $L$ both bounds are 3. With variance bound $V$, magnitude bound $C$ and random allowance $r$, use $\lceil14(V+2Cr/3)/r^2\rceil$ by Bernstein. Use $\lceil14/r^2\rceil$ by Hoeffding for $A$. The allowances are half the box widths or half the score floor minus the respective systematic errors. The joint error bound is $5e^{-7}<.00456$ by two tails each for $A,L$ and one for $S$. The same bound holds for a miss at $A=.8,L=1,S=0$ under the same allowances.

For each score we considered 42 pre-data budget boxes with alignment half-width .001 to .006 and slope half-width .003 to .009 in .001 steps. The cubic-only systematic limit on its score is .00075. The exact cost formula chose the lowest total for each method. Only the fifth-order test is proposed here. The planning grid does not represent repeated testing on experimental outcomes. These sizes do not include separate instrument calibration work.

## Attempts to disprove it

Run `python3 -B LocalExchange/fifthcheck.py` with [pinned versions](README.md#replay). In [80,000 independently constructed pairs of two-point spreads](fifthcheck-mixtures.csv) at seed 79014, no violation appeared for .03, while .1 failed 4,456 times. A sign reversal did not fail this scan but weakened the nominal floor. [Azimuthal integrals](fifthcheck-angular.csv) through 3,000 nodes use the direct decision rule. [700,000 independent launches per case](fifthcheck-trials.csv) cover the ring, a source flag, partial polarization and the standard angular label. An initial missing weight argument in the table writer was corrected before recording the runs.

**Decision.** A modest fifth-degree contribution improves a finite receiver test using no new input channel. The proof still needs an independent wave calibration and the same action-independent scalar meter. It gives no reason for one detector to be paid a universal amount.

# Exactly one missing direction in the number law

[Reader](missingterm.md) · [Literature and protocol](missingterm-protocol.md) · [Independent checks](missingterm-check.md)

## The restricted record

Use three input times, four output times at one exit, balanced one-tick $C$, identical transfer on all internal states and vacuum ancillary inputs. The total number cap is four. For arbitrary inputs average over independent time phases **before the collector** using fifth roots of unity. This preserves number weights and removes coherences between time occupations. Do this also in the added measurement. For direct timing, independent link phases alone implement the same average by moving row phases to the outputs where they are invisible. A coherent processor after a random link phase would require compensating the known output phases. Occupation mixtures such as the worked examples need no randomization. Assume a stable source across settings. Work at ideal efficiency or invert the known positive thinning of the finite probability tables.

Let $L(D)$ be the expectation of the operator with blocks $D^{\otimes n}$ on the time indices, identity on internal labels, restricted to the boson subspace. For Hermitian tridiagonal $D$ with diagonal $A,B,C_3$ and off-diagonals $X,Y$, the average just described gives a polynomial

$$P(A,B,C_3,|X|^2,|Y|^2)$$

of degree at most four counting each square with weight two. Any surviving time string has the same input and output occupations. Every crossing of either edge is paired in the opposite direction, including for internally entangled states. For the direct clock put $x_j=(z_j-1)/4$ with $z_j$ marking the output count at time $j$. Then $A=1+x_1+x_2$, $B=1+x_2+x_3$, $C_3=1+x_3+x_4$, $X=x_2$, $Y=x_3$. Complete clock data give this restriction as a polynomial. In particular $A,C_3$ can vary independently of $X,Y$.

The only ambiguity in $P$ is a constant multiple of

$$H=(B-1)^4-2(B-1)^2(|X|^2+|Y|^2)+(|X|^2-|Y|^2)^2.$$

Indeed work formally with real $X,Y$. A difference that vanishes on $B=1+X+Y$ is even in both variables, so all four factors $B-1\pm X\pm Y$ divide it. Degree leaves only a constant multiplier. Conversely [48R](fullclock-proof.md) realizes a nonzero multiplier. At $D=zI$, $L(D)$ is the incoming number generating polynomial. Therefore clock-equivalent inputs differ in it by $\lambda(z-1)^4$. The number-law ambiguity is exactly one-dimensional even though the hidden states can have much larger ambiguities.

## Completing the clock

For an observed temporal mode $v$, put $a=C^\dagger v$, $t_i=|a_i|^2$. The counting matrix is $D=I+(z-1)aa^\dagger$. If $a_3=0$ it is tridiagonal. The difference in the two count laws is

$$\lambda(z-1)^4 t_2^2(t_2-t_1)^2.$$

Consequently the probability of four at that projection suffices whenever $t_2>0$ and $t_2\ne t_1$. Reflecting times exchanges 1 and 3. Solve the linear equations for any polynomial compatible with the clock, correct the coefficient of $H$ using this one probability and divide out the nonzero scalar, then evaluate at $D=zI$. The center projection $v=(-1,1,1,-1)/2$ gives $a=(0,1/2,0)$, a multiplier $1/256$. The 48R example proves that at least one additional statistic is necessary.

### Why the outer cancellation is necessary for one fixed mode

Suppose $t_1t_3>0$. For each $m=1,2,3$ form the signed difference $J_m$ of two inputs with $m$ quanta at time 1 and one at time 3. In the first all polarizations coincide. In the second the lone quantum has orthogonal polarization. Each difference has zero incident number law and zero clock record at every link phase, since the original outputs of times 1 and 3 are disjoint.

After projecting onto $v$, let $s=z-1$. The signed polynomial is $m(1+s t_1)^{m-1}s^2 t_1 t_3$, by exchanging the lone quantum with one of the $m$. Thus $J_1-J_2+J_3/3$ contributes exactly $s^4 t_1^3 t_3$. Subtract a suitable multiple of this difference from 48R's signed pair to cancel its entire projected count law. Positive and negative parts have equal mass. Normalize them separately to get physical mixtures with different incoming weights. This proves failure with the clock plus the **entire histogram** at one such mode, including the smooth optimum. The obstruction uses two polarizations and persists under additional thinning. This is for a single fixed projection after phase averaging. Observing many different effective projections is a separate resource.

### Strongest response to the missing direction among universal one-mode completions

For $a_3=0$ let $s=|a_1/a_2|$. A necessary and sufficient norm condition is $a^\dagger(C^\dagger C)^{-1}a\le1$ by the minimum-norm solution and the spare output dimension. The top two by two block of the inverse is $\left(\begin{smallmatrix}3&-2\\-2&4\end{smallmatrix}\right)$. Equal phases maximize $t_2$ at $1/(3s^2-4s+4)$. For $s\ge1$, $t_2(t_1-t_2)\le t_1^2/4\le1/16$, already reached in magnitude at $s=0$. For $s\in[0,1]$ maximize $(1-s^2)/(3s^2-4s+4)^2$. Its derivative has the sign of $3s^3-10s+4$, strictly decreasing on this interval. The root is $1-1/\sqrt3$. Squaring the optimum gives .01029349, versus .00390625 at zero. This optimizes response to the missing coefficient, not the full estimation variance.

## Two removal tests

For the **specific 48R pair**, measuring a total over multiple coherently filtered modes gives an effect $T=C^\dagger Q C$ for $0\le Q\le I$. Only $T_{22},T_{12},T_{23}$ enter the difference by [48T](shortmix-proof.md). If $T_{22}>0$, projecting instead onto the possibly attenuated vector $Q C e_2/\sqrt{T_{22}}$ preserves that column and has norm at most one since $Q^2\le Q$. Normalizing it can only increase the absolute quartic difference. When $T_{22}=0$ the signal vanishes. So total counting across modes cannot beat the 48T optimum on that pair. This says nothing about retaining separate counts.

At four input times project onto $(-1,1,1,-1,0)/2$. Place the 48R sources on input times 2,3,4. The new response to time 3 is zero, and hence the projected histogram difference vanishes by 48T, irrespective of its responses to times 2 and 4. The original time probabilities still agree. This breaks that specific extension and leaves other completions open.

# 41X · A sharp number of decay settings under a rank bound

[Reader's guide](widths.md) · [Protocol and references](widths-protocol.md) · [Numerics](widths-check.md)

## Statement

On $\mathcal H=L^2(0,\infty)$ let $\rho,\sigma$ be positive trace-one operators, each of rank at most $r\ge1$. A row is the [41W storage probability](polescan-proof.md) $Q(a,b)$ for all pitches $a$ in any nonempty open positive interval at a fixed positive decay $b$. Intervals may differ. Identical copies, common calibration, a common deadline and exact data are required.

* The $2r$ rows with $b_j=b_0+j\Delta$, $0\le j<2r$, $b_0,\Delta>0$, determine the state among these candidates.
* For **any** list of at most $2r-1$ positive decay rates there are two rank-$r$ states with orthogonal supports having identical rows, even with identical unfiltered Fourier time densities. They can be supported in a common bounded positive frequency band.

This settles the minimum over designs of this kind. It does not claim that arbitrary unequal spacings always work. The pure two-row result is covered by [Mallat and Waldspurger](widths-protocol.md).

## Why consecutive shifts work

Let $L_g(z)=\int_0^\infty g(x)/(x-z)\,dx$. It is analytic off the nonnegative real axis. It is injective on either open half-plane by the [jump argument](polescan-proof.md).

**Lemma.** For independent $g_1,\ldots,g_d\in\mathcal H$ let $v(z)=(L_{g_j}(z))_{j=1}^d$. The columns $v(z),v(z+ih),\ldots,v(z+(d-1)ih)$ have nonzero determinant except at isolated points in the upper half-plane, for any real $h>0$.

If the determinant vanished identically, let $k<d$ be the largest size for which the first $k$ columns have a minor not identically zero. Choose one upper-half-plane point $z$ where that minor is nonzero at every shift $z+inh$, $n\ge0$. The excluded set is countable. Each $k$-column block spans the same space as the next, since the intervening $k+1$ columns have rank $k$. Thus some nonzero linear combination $g$ of the independent $g_j$ has $L_g(z+inh)=0$ for every $n$.

In the [41U Fourier convention](twogates-proof.md), with $\widehat g$ the time wave, these equalities read

$$
 0=i\sqrt{2\pi}\int_0^\infty e^{izt}\widehat g(t)(e^{-ht})^n\,dt .
$$

The identity follows by integrating the decaying exponential and then by $L^2$ continuity. The integrand without the power is integrable by Cauchy–Schwarz. Push this complex measure forward by $t\mapsto e^{-ht}$ onto $[0,1]$. All its polynomial moments vanish. Polynomial density makes the measure zero, hence $\widehat g=0$ at almost every positive time. The same integral gives $L_g=0$ throughout the upper half-plane and injectivity gives $g=0$, a contradiction. This proof avoids assuming independence over arbitrary periodic coefficient functions.

**Application.** If $D=\rho-\sigma\ne0$, take its nonzero eigenvalues $\lambda_l$, orthonormal eigenfunctions $f_l$, and $d=\mathrm{rank}\,D\le2r$. Put $F_l=L_{f_l}$ and $G_l=L_{\bar f_l}$. For each measured $b$ the row equality is

$$
 \sum_{l=1}^d\lambda_l F_l(z)G_l(z+2ib)=0,\qquad z=a-ib.
$$

On that line the two factors are conjugates. The expression is holomorphic for $-2b<\mathrm{Im}\,z<0$ and therefore zero throughout that strip. On the common strip $-2b_0<\mathrm{Im}\,z<0$ the first $d$ equations have an invertible coefficient matrix away from isolated points, by the lemma at $z+2ib_0$ with step $2\Delta$. Consequently all $\lambda_l F_l$ vanish identically. This contradicts the eigenfunction norms. The argument actually excludes **any** invisible nonzero Hermitian operator of rank at most the number of equally spaced rows.

## Why one fewer can never guarantee recovery

Pad any shorter list to $m=2r-1$ rates $b_1,\ldots,b_m$. Repetitions are allowed. Choose $c=2$ and $h(x)=P_{2r}(x-c)$ for $|x-c|\le1$, zero elsewhere, with $P_n$ the Legendre polynomial. Then $h$ is real, even about $c$ and orthogonal to all polynomials of degree below $2r$. Consider the integral operator with kernel

$$
 D(x,y)=h(x)h(y)(x+y-2c)
             \prod_{j=1}^{m}\big[2b_j-i(x-y)\big].
$$

It is Hermitian. Its range lies in the $2r+1$ dimensional span of $(x-c)^k h(x)$ for $0\le k\le2r$. Conjugating and reflecting about $c$ on the support interval sends $D$ to $-D$. Nonzero eigenvalues therefore occur in opposite pairs. Its rank is at most $2r$.

To see equality, in centered coordinates $t,u$ the homogeneous term of degree $2r$ is $(-i)^m(t+u)(t-u)^m$. Its anti-diagonal coefficients are nonzero except at $t^ru^r$, since adjacent binomial coefficients agree only there. Drop row and column $r$ of the coefficient matrix. The remaining $2r$ by $2r$ minor is triangular after column reversal and has nonzero diagonal. The generating functions $t^kh$ are independent, so the operator has this rank. Divide the positive and negative parts by their common trace to obtain two orthogonally supported rank-$r$ density operators.

Let $H=L_h$. For every polynomial $p$ of degree $\le2r$,

$$
 L_{ph}(z)=p(z)H(z)
$$

by polynomial division, since the quotient has degree at most $2r-1$. Evaluate the two Cauchy factors of the storage signal at $z=a-ib$ and $\bar z=a+ib$. With $M=\mathrm{tr}\,D_+$ the difference for the normalized pair is

$$
 \boxed{Q_+-Q_-=\frac{b}{\pi M}|H(a-ib)|^2
 \,2(a-c)\prod_{j=1}^{m}2(b_j-b).}
$$

Every prescribed row vanishes. A new row generally separates the two, although pitch $c$ remains blind. For time intensity integrate $D(x,y)e^{-is(x-y)}$ over the square. The substitution $(x,y)\mapsto(2c-y,2c-x)$ preserves $x-y$ and changes the sign of $x+y-2c$, giving zero for every time.

The two frequency **densities** differ on the diagonal. Adding direct spectrometry changes this lower-bound problem. Discarding positivity or allowing one candidate unlimited rank changes the upper-bound question. A finite set of individual pitch samples fails already at rank one by [41W](polescan-proof.md). No extrapolation to discrete noisy data follows from the identity theorem.

# 41Y · Exact rank verification with and without known trace

[Explanation](rankrow.md) · [Protocol](rankrow-protocol.md) · [Boundary refinement](rankrow-boundary.md) · [Tests](rankrow-check.md)

## Result

In the [41X setup](widths-proof.md), compare a positive operator of rank at most $r$ to **any** positive trace-class competitor. Each row gives absolute storage at all pitches on an open interval at one fixed positive decay, with common time zero. Let $\Delta>0$.

| Input information | Sufficient decay rates | Minimum number over designs |
|---|---|---|
| Same known total on both sides | $\Delta,2\Delta,\ldots,2r\Delta$ | $2r$ |
| Unknown totals | $b_0,b_0+\Delta,\ldots,b_0+2r\Delta$ for any $b_0>0$ | $2r+1$ |

A total is the trace, proportional to calibrated input norm in the emulator. Even the weaker premise that the competitor has **no greater** trace suffices in the first line, with a nonzero reference. These are exact identifiability statements for equal ideal readings. There is no claim that testing a finite number of pitches can certify rank.

## What one row encodes

Represent the reference by a vector of component waves $f(x)=(\sqrt{\lambda_l}f_l(x))_l$ from its spectral decomposition. Define $g(x)$ similarly for the competitor, allowing countably many coordinates. Extend by zero to negative frequencies. Denote by $F(z)=L_f(z)$ and $G(z)=L_g(z)$ the componentwise [Cauchy transforms](polescan-proof.md). Use the inner product linear in its second argument. The observed row divided by $b/\pi$ is $\|F(a-ib)\|^2$.

Analytic continuation of this real function to complex pitch $z$ gives

$$
 \langle F(\bar z-ib),F(z-ib)\rangle,\qquad |\mathrm{Im}\,z|<b .
$$

The series converges locally uniformly by Cauchy–Schwarz and finite trace. If a row agrees on any open real interval it agrees throughout the strip. For positive $u,v$ put $b=(u+v)/2$ and $z=x+i(v-u)/2$. We recover the Gram entry $\langle F(x-iv),F(x-iu)\rangle$ at every real $x$. It equals the corresponding entry for $G$. This is analytic continuation of a probability function. Complex pitches are never experimental settings.

## Unknown trace, one extra row

For the second design use $u_j=b_0+2j\Delta$, $0\le j\le r$. Every pairwise average is measured. The Gram matrices of these $r+1$ vectors therefore agree at every $x$, and have rank at most $r$. If the competitor has more than $r$ nonzero eigenvalues, restrict to any $r+1$ of its coordinates. The [41X consecutive-shift lemma](widths-proof.md) reflected into the lower half-plane gives independent columns except at isolated pitches. This contradicts the Gram rank bound. Both ranks are now at most $r$ and the [41X uniqueness proof](widths-proof.md) applies.

## Equal trace supplies the missing boundary information

Take the actual nonzero reference rank $k\le r$. Use the first $2k$ rows in the first design. At almost every real $x$, the $k$ vectors $F_j=F(x-2ij\Delta)$ for $1\le j\le k$ form a basis by the same shift lemma. Their Gram matrix agrees with that of the corresponding $G_j$. Hence an isometry $U_x$ sends $F_j$ to $G_j$. It can be taken measurably by inverting the finite basis matrix off the exceptional set.

Write $F_\pm(x)$ for the boundary values from the upper and lower half-planes. Since $f$ has finite squared norm, in $L^2$ we have

$$
 F_+-F_-=2\pi i f,\qquad
 \int_{\mathbb R}\langle F_-(x),F_+(x)\rangle\,dx=0 .
$$

In fact, the Fourier representation in the [shift lemma](widths-proof.md) gives $F_+$ as $2\pi i$ times the inverse Fourier transform of the positive-time part of the Fourier transform of $f$. Reflection gives $F_-$ as $-2\pi i$ times the complementary part. Plancherel gives both formulas, also for $G$. The limits exist in norm by dominated convergence. A common subsequence gives pointwise limits almost everywhere.

For each $j$, the row at $j\Delta$ compares the boundary with $F_j$. Both sides of the boundary are accessible mathematically. In detail, the analytic identity in the variable $w$ compares

$$
 \langle F(\bar w-2ij\Delta),F(w)\rangle
 \quad\text{with}\quad
 \langle G(\bar w-2ij\Delta),G(w)\rangle.
$$

It first holds for $-2j\Delta<\mathrm{Im}\,w<0$. The plane with the two rightward rays starting at $0$ and $-2ij\Delta$ removed is connected. The identity therefore continues around the left endpoints to the upper side as well. The **one-sided frequency support** makes this step possible.

It follows that $G_\pm=U_x F_\pm+R_\pm$ with $R_\pm$ perpendicular to the range of $U_x$. Subtract the two boundary values. Pythagoras gives

$$
 (2\pi)^2(\|g(x)\|^2-\|f(x)\|^2)=\|R_+(x)-R_-(x)\|^2 .
$$

Integrating identifies the left side with $(2\pi)^2$ times the trace difference. If that difference is nonpositive, it must vanish and $R_+=R_-=R$ almost everywhere. Apply the orthogonality identity to both operators. Subtraction now gives $\int\|R\|^2=0$. Thus **both** remainders vanish.

On the negative real axis the boundary values are ordinary analytic evaluations. The $k+1$ competitor columns at $x,x-2i\Delta,\ldots,x-2ik\Delta$ are dependent for almost every negative $x$. If the competitor had $k+1$ independent nonzero spectral components, the determinant formed from them would then vanish identically by analytic continuation, contradicting the shift lemma. Thus its rank is at most $k$. Invoke 41X again. A zero reference follows immediately by totality or zero trace.

## Lower bounds and a bad choice of rates

For equal traces, [41X's two orthogonal states](widths-proof.md) already rule out every shorter list. For unknown totals take any $2r$ rates $b_j$ and the same Legendre factor $h$ of degree $2r$ on $[1,3]$. Use

$$
 D(x,y)=h(x)h(y)\prod_{j=1}^{2r}[2b_j-i(x-y)] .
$$

By the same polynomial division its readings vanish. In centered monomials its coefficient matrix is anti-triangular with nonzero anti-diagonal. Its inertia is $(r+1,r)$, since one can continuously scale all rates to zero without losing rank, leaving $r$ opposite pairs and a positive middle coefficient $\binom{2r}r$. Congruence preserves inertia on the independent functions. The positive and negative parts are therefore different positive sources sharing the rows. Their traces differ by $\prod_j(2b_j)\|h\|^2>0$. They may be scaled together to respect an upper brightness bound. Renormalizing each separately breaks equality.

For a normalized failure at $r=1$ choose $.2,.8$. Center the variables $u=x-2,v=y-2$ and take $h=P_4(4u)$ on $|u|\le1/4$, zero elsewhere. Put $s=\int u^2 h^2/\int h^2$, $t=.45$, $P(d)=(.4-id)(1.6-id)$. Take the kernel

$$
 h(x)h(y)P(u-v)[uv-it(u-v)-s].
$$

Its trace vanishes and both rows vanish by division. In the four monomial coordinates the highest power has zero diagonal and pairs nontrivially with the linear coordinate. Splitting off this opposite-sign pair leaves the restriction on its orthogonal complement modulo the highest power. Use the evaluation row at $u=-it$ and the quadratic coefficient row. Their matrix is

$$
 \begin{pmatrix}
  -(t^2+s)P(-2it) & t^2+s\\ t^2+s&2
 \end{pmatrix}.
$$

Indeed $uv-it(u-v)-s=(u+it)(v-it)-(t^2+s)$, so evaluation kills the coefficient of $v^3$. Here $P(-2it)=-.35$ and $t^2+s\le .265<.70$, giving a positive definite restriction. Thus inertia is $(3,1)$. The positive and negative parts have equal trace and, after common normalization, are an invisible rank-three and rank-one pair. Two distinct widths still separate two **pure** states by 41X. The alternative here uses a mixture.

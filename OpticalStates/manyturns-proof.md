# Matching every halving costs a fourth root

[Reader](manyturns.md) · [Protocol](manyturns-protocol.md) · [Reproduction](manyturns-check.md)

## Setup and claim

Take the [49J ideal events](darkturn-proof.md) at the common center and steps $h_j=0.1\,2^{-j}$ radians. Let $m_j=K_{10}=K_{01}$ and $w_j=K_{11}$ for each rectangle, $K_{00}=0$ and $H=3/16$. Suppose a single law of shared instructions, independent of the later settings, gives these probabilities with private independent readers. Write $X_j,Y_j$ for the square roots of the first two minus probabilities at the moved dials, $X_*,Y_*$ at the centers, $r$ for the third minus probability. Thus $H=E r$.

Consider the smallest common bound $C$ on both $|X_j-X_*|/\sqrt{h_j}$ and $|Y_j-Y_*|/\sqrt{h_j}$ for the first $n$ steps, almost surely. For these readings alone the infimum over shared laws is **of order $n^{1/4}$**. The root change relative to a square-root dial displacement cannot stay bounded through infinitely many halvings. A common statistical angle bound of that regularity would imply the excluded root bound.

## Lower bound from positive probabilities

Work under the measure $r\,dP$ of mass $H$. Its almost sure support satisfies $X_*Y_*=0$. Choose $0<\lambda<1$, set $D_j=2\lambda m_j-w_j$ and let $d_j$ bound both absolute root changes at step $j$. Suppose $d_{j+1}^2\le\rho d_j^2$, $0<\rho<1$, with positive bounds. Then

$$
\sum_j\frac{[D_j]_+}{d_j^4}
\le H\,\frac{1+\sqrt\rho}{(1-\sqrt\rho)(1-\lambda)}. \tag{1}
$$

For example, where $Y_*=0$, the integrand of $D_j$ is $Y_j^2(\lambda X_*^2-X_j^2)$. Its positive part divided by $d_j^4$ is bounded above by

$$\big[2u_j-(1-\lambda)u_j^2\big]_+,\qquad u_j=X_*/d_j.$$

Indeed $Y_j\le d_j$ and $X_j^2\ge X_*^2-2X_*d_j$. The opposite case exchanges the readers. When both roots start at zero the integrand is nonpositive. For a fixed instruction keep only indices with positive bracket. Their $u_j$ grow geometrically by at least $1/\sqrt\rho$ unless all vanish. Expanding the squared sum and bounding preceding terms geometrically gives

$$
(\sum u_j)^2\le\frac{1+\sqrt\rho}{1-\sqrt\rho}\sum u_j^2.
$$

Maximizing $2\sum u_j-(1-\lambda)\sum u_j^2$ using this inequality proves (1) after integration. Apply first to finite prefixes and use monotonicity.

Set $\lambda=4/5$. From [the rates](darkturn-proof.md),

$$
D_j/h_j^2=\frac{8(1-\cos h_j)-(\sqrt3\sin h_j+1-\cos h_j)^2}{128 h_j^2}.
$$

This tends to $1/128$ and stays positive throughout $0<h\le.1$, by $1-\cos h\ge h^2/2-h^4/24$, $\sin h\le h$, $1-\cos h\le h^2/2$. Taking $d_j=C\sqrt{h_j}$, $\rho=1/2$ in (1) proves the lower bound. More generally if $d_j=C_j\sqrt{h_j}$ with the indicated geometric shrinkage, then $\sum_j C_j^{-4}<\infty$ is necessary.

## Shared construction

At a single step [49J](darkturn-proof.md) gave two equally likely orientations of the root pairs $(x_j,z_j),(0,t_j)$, where

$$
t_j^2=Q_j=(\sqrt{2m_j}-\sqrt{w_j})/\sqrt H,\quad
x_j=\sqrt{2m_j/H}/t_j,\quad z_j=x_j-t_j.
$$

For $0<h\le.1$, $.09 h<Q<.11 h$. These follow by bounding $2\sin(h/2)$ between $h-h^3/24$ and $h$ and applying the same sine and cosine bounds as above, with $\sin h\ge h-h^3/6$ for the upper estimate. Thus $x_j^2<3h_j$ using $2m_j/H\le5h_j^2/24$.

Draw a single shared index $j$ with probability $p_j$ and a fair orientation. Set $r=H$. Multiply all roots of this instruction by $p_j^{-1/4}$. Use its moved value only at step $j$, and the center value for every other step. All roots are admissible if $p_j\ge9h_j^2$. On a tested rectangle only its own index can contribute a triple. The four root factors cancel $p_j$ exactly. This gives a single law for the requested family, determined before the angle choices.

For $n$ steps give each index $9h_j^2$ and divide the remaining mass equally. The initial sum is at most .12, hence $p_j\ge.88/n$. The common cap is at most $\sqrt{.11}(n/.88)^{1/4}$. This proves the order, without claiming the optimal constant.

For infinitely many steps one choice is $p_j=9h_j^2+.88/((j+1)(j+2))$. This sums to one and has finite Shannon entropy by comparison with $\sum \log(j+2)/(j+1)^2$. More generally allocate the .88 proportionally to $C_j^{-4}$ whenever that series converges. This suffices up to a constant multiplier for the specified sequence of caps. In particular for envelopes $C_j=(j+1)^\gamma$, feasibility up to constants is equivalent to $\gamma>1/4$. For necessity the geometric condition holds eventually, which suffices in (1).

## Boundary of this result

The construction predicts $m_i+m_j$ for two different nonzero steps $i,j$. It fails on the actual [unequal settings](manyturns-check.csv). It supplies neither the remaining sign probabilities nor a law for the entire continuous angle range. The lower bound applies to any such extension. If a background fills $K_{00}$ the disjoint support argument itself must be revisited. No nonzero frequency of a new physical process was inferred.

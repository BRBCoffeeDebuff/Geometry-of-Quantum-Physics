# 41Q · Exact cost for an arbitrary three-by-three promotion matrix

[Reader introduction](oneangle.md) · [Screen](oneangle-protocol.md) · [Checks](oneangle-check.md)

## Statement

Keep the assumptions, global spectral cost $T$ and local success criterion of [41P](helpers-proof.md). Let $M$ be any three-by-three complex particle-vacancy amplitude matrix with $\mathrm{tr}\,M^\dagger M=1$ on the [41M register](six-proof.md). Independent unitary choices of upper and lower orbital frames reduce it by singular value decomposition to

$$
 W_s=\sum_{i=1}^3 s_i E_i R,\qquad E_i=p_i^\dagger h_i,\qquad s_1=m\ge s_2\ge s_3\ge0 .
$$

Conjugating the generator by this fixed coordinate change preserves its body order and spectral range. All initial determinants are available by assumption. Then

$$
 \min T=\arccos m .
$$

The angular distance to the **best single replacement** sets this cost. A full unrestricted Slater preparation can have a smaller ray distance.

## 1. Attain the angle

For $m=1$ use that replacement. Otherwise start with $D=E_1 R$ and let $L=(s_2E_2+s_3E_3)/\sqrt{1-m^2}$. Run $K=i(LE_1^\dagger-E_1L^\dagger)$. The state is $D\cos t+(LR)\sin t$ in the cost clock. The two links have squared strengths summing to one. The interaction is an exchange of a single promotion or, in the two-promotion sector, of the missing promotion. Both have eigenvalues $0,\pm1$. With two singly occupied orbital pairs at most one link survives, of strength at most one. All remaining blocks vanish. This proves the budget on the entire sector even with auxiliaries, following [41P](helpers-proof.md).

## 2. What replaces the unweighted sum of minors?

For any local determinant $D$ with three particles and its complementary determinant $\bar D$, put $A=|\langle D|W_s\rangle|$, $B=|\langle\bar D|W_s\rangle|$. We claim

$$
 A^2-B^2\le m^2 .
$$

Divide the singular amplitudes by $m$ and write $u=(1,a,b)$, $0\le a,b\le1$. In the graph chart of [41O](detour-proof.md), let $Z$ be the upper block, $z$ its diagonal, $c$ the three principal cofactors indexed by the deleted row and column, and $L_Z=\det(I+Z^\dagger Z)$. Then

$$
 A=m |u^Tz|/\sqrt{L_Z},\qquad B=m |u^Tc|/\sqrt{L_Z}.
$$

Newton's identity for $\mathrm{diag}(u)Z$ uses $v^Tc$ where $v=(ab,b,a)$, generally different from $u^Tc$. For instance $u=(1,.9,.8)$, $Z=I$ gives $2.42$ versus $2.7$. The direct substitution fails.

Instead define $G=I+uu^T$. Matrix inversion gives, with $x=a^2,y=b^2$,

$$
 v^T G^{-1}v=x+y+xy-\frac{9xy}{2+x+y}\le1.
$$

The expression is convex in each variable separately. For fixed $y$, the only nonlinear term is $-9yx/(2+y+x)$ with nonnegative second derivative, and similarly for fixed $x$. Its maximum is at a corner of the unit square where the four values are $0,1,1,3/4$. Thus

$$
 2|v^Tc|\le1+|v^Tc|^2\le1+\|c\|^2+|u^Tc|^2.
$$

Since $\|\mathrm{diag}(u)Z\|_F\le\|Z\|_F$ and $\|c\|^2\le\|\wedge^2 Z\|_F^2$, Newton's identity gives

$$
 |u^Tz|^2\le\|Z\|_F^2+2|v^Tc|\le L_Z+|u^Tc|^2 .
$$

This proves the claim by division and continuity. Complex phases need no reality restriction on $Z$.

## 3. Extra modes and time

If $m^2\ge1/2$, the [known free overlap bound](whichwave-proof.md) gives maximal initial local success $m^2$ even after tracing hidden modes. The ordinary angle proves the result. Indeed, for $T\le\arccos m$ the sharp success ceiling in this case is $\cos^2(\arccos m-T)$, by the triangle inequality to the target subspace and Part 1.

Otherwise $1/3\le m^2<1/2$. For a global determinant and any pure state with the successful local marginal, denote their overlap by $A$ and the norm of the successful state on configurations differing by at least three substitutions by $B$. Follow the [auxiliary argument](helpers-proof.md), with $p$ the probability of three local particles initially. The initial projection now gives $A^2\le p/2$ by [41K](whichwave-proof.md). If $p\le2/3$ this suffices. If $p>2/3$ the largest natural pattern has probability $p_*\ge\sqrt{2p-1}$ and must have three particles. Again $p-p_*\le(1-p)/3$ since $(1-p)/(p+\sqrt{2p-1})<1/3$ on this interval. The same annihilation of the complementary triple gives

$$
 A^2-B^2\le p_*m^2+(p-p_*)\le m^2 .
$$

Suppose $T\le\arccos m$. Then $T\le U=\arccos(1/\sqrt3)$ and [41P's speed calculation](helpers-proof.md) gives $A^2-B^2\ge\cos^2 T$ for exact success. Combining the inequalities proves $T\ge\arccos m$. Allowing random mixtures of starting determinants cannot improve certainty.

## 4. Traveling-wave example

For $g=\sqrt{1-x}\,g_1+e^{i\phi}\sqrt{x}\,g_3$, the [Laguerre identity](whichwave-proof.md) gives $M=a e_0e_0^T+b e^{i\phi}J_3$ where $J_3$ here reverses the basis order, $a=\sqrt{1-x}$ and $b=\sqrt{x/3}$. The middle orbital has singular value $b$. The outer block has squared singular values summing to $a^2+2b^2$ with product $b^4$. The largest singular value is

$$
 m=\frac{\sqrt{a^2+4b^2}+a}{2}.
$$

At $x=3/4$ this is $\cos(\pi/5)$. At zero the cost vanishes and at one the cost is $U$. Width and time shifts act unitarily on the orbital functions, while the phase cancels in these two block invariants. This independence of $\phi$ is specific to the example. An arbitrary particle-vacancy matrix need not be the kernel of a traveling density wave. Realization of the orbital interaction by a temporally local device is a separate physical constraint.

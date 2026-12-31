# An exact local model on three continuous circles at 98% visibility

[Reader](switches.md) · [Screen](switches-protocol.md) · [Interpolation screen](switches-design.md) · [Reproduction](switches-check.md)

## Statement

Take the [49C state for phase zero](phaseprice-proof.md), mixed with the uniform three-qubit state $I/8$ with replacement probability $1-v$. For $0\le v\le49/50$ every triple of independently chosen equatorial projective measurements admits a Bell-local model with finite shared support and private randomness. The construction covers single-site and pair probabilities as well. The interval $32/35<v\le49/50$ violates [49E's stronger projected-arrow bound](twodials-proof.md). No statement is made here about the ideal $v=1$ case or arbitrary measurements on the sphere.

Write $e(u)=(\cos u,\sin u)$ and let $x(A)$ denote the first component of a vector $A$. The desired expectations on one, two and three distinct sites are the multilinear forms below evaluated on their analyzer vectors.

$$
F_1(A)=v\tfrac58 x(A),\qquad F_2(A,B)=v\tfrac12 A\cdot B,
$$
$$
F_3(A,B,C)=v\tfrac3{16}\big[x(A)B\cdot C+x(B)A\cdot C+x(C)A\cdot B\big].
$$

This follows from the Kraus calculation in [49E](twodials-proof.md) by the cosine addition law. The three signs are binary, so their full distribution follows by expanding $\prod_i(1+s_i S_i)/2$ for outcomes $s_i$ and random signs $S_i$.

## Positive angular interpolation

Choose six directions $e(\lambda_i)$ on a half-circle as follows, in order, and add their opposites for the second half.

$$
(1,0),\ (15,8)/17,\ (8,15)/17,\ (0,1),\ (-8,15)/17,\ (-15,8)/17.
$$

Indices wrap modulo twelve. At each angle $\theta$ lying between two adjacent nodes $l,r$, use just the two positive coefficients $\sin(r-\theta)/\sin(r-l)$ and $\sin(\theta-l)/\sin(r-l)$. They give $e(\theta)$ exactly as a linear combination of $e(l),e(r)$ by resolving along the two axes. Let $H_i(\theta)$ be the resulting periodic coefficient for node $i$. These coefficients are not normalized probabilities. The mass of one is

$$
m_i=\int H_i(\theta)d\theta
=\tan\!\left(\frac{\lambda_i-\lambda_{i-1}}2\right)
+\tan\!\left(\frac{\lambda_{i+1}-\lambda_i}2\right)
$$

using the positive angular gaps. Given label $i$, draw a private direction with ordinary angular density $H_i/m_i$. Output the sign of $\cos(\phi-\theta)$ at the local dial $\phi$. The two tie points have zero probability. Denote the mean by $L_i(\phi)$. Then $L_{i+6}=-L_i$.

A direct integral gives $\int_0^{2\pi} e(\theta)\operatorname{sgn}\cos(\phi-\theta)d\theta=4e(\phi)$. Substitute the interpolation and combine opposite labels. The result is

$$e(\phi)=\sum_{i=0}^5 d_i L_i(\phi),\qquad d_i=\tfrac12 m_i e(\lambda_i).$$

All $d_i$ are rational since $\tan(\Delta/2)=\sin\Delta/(1+\cos\Delta)$. The first three are $(1/4,0),(45/184,3/23),(3/23,45/184)$, the fourth is $(0,1/4)$ and the last two are reflections of the third and second in the vertical axis.

## A finite certificate

Use $v=49/50$. Draw an unordered triple with the probabilities in [switches-rules.csv](switches-rules.csv), permute its three entries uniformly and supply one label to each site. The private angles are drawn independently. A label $j$ determines its basic direction $i=j\bmod6$ and sign $h=+1$ for $j<6$, $-1$ otherwise.

For a site carrying $j$ define $B_{-1}(j)=1$ and $B_i(j)=h\,\mathbf1_{j\bmod6=i}$ for $0\le i<6$. The certificate is the following finite list of rational identities. For every $(a,b,c)\in\{-1,0,\ldots,5\}^3$,

$$
E[B_a(j_1) B_b(j_2) B_c(j_3)]
=F_k(d_{i_1},\ldots,d_{i_k}),
$$

where $i_1,\ldots,i_k$ are the nonnegative entries of $(a,b,c)$ in order and $F_0=1$. The exact verifier in [switches.py](switches.py) expands all six permutations, checks positivity and normalization and verifies all $7^3$ identities by rational arithmetic. The solver is unnecessary for checking a supplied list.

By multilinearity and the reconstruction of $e(\phi)$, the same identities give every desired moment for arbitrary independent angles. This proves the result without an angular discretization error. Smaller visibilities follow by mixing with independent fair signs. The signs are generated locally from a shared finite variable and private randomness, not from copies of the measured input label. To simulate another known source phase, rotate the direction convention together with that phase. This does not supply an affine law over general unknown preparations.

## Two limits of the construction

First, for a projected arrow the conditional means on any pair of perpendicular axes obey a squared-sum bound of one. Here the narrow arc for label zero ensures a certain plus on both dials at $\pm\pi/4$. On the full ensemble the ideal stronger 49E raw score has excess

$$v(10/9+5/48)-10/9,$$

which is positive precisely for $v>32/35$. Thus a finite classical shared model can exceed that test's ceiling. There is no contradiction because its private responses violate the premise.

Second, a noiseless application of the finite certificate would contradict the [zero lemma](localdial-proof.md). The finite interpolation has to fail somewhere as $v$ increases. Its failure leaves the question of an infinite shared distribution unanswered.

## A weaker test of arbitrary switching laws

Fold each direction onto an unoriented line at angle $u\in[0,\pi)$ and keep its sign $h$. For a subset of $k$ sites the marginal line measure weighted by the product of its signs is uniquely determined by the corresponding observed moment. Indeed the kernel $\operatorname{sgn}\cos(\phi-u)$ has nonzero Fourier coefficients at every odd order and no even orders. Antipodal extension with odd signs and Fourier uniqueness of finite measures then give injectivity for the signed measure in each variable. In the present first-harmonic case the density relative to independent uniform half-circle angles is $(\pi/2)^k F_k(e(u_1),\ldots,e(u_k))$, as direct integration confirms.

The unsigned marginal must dominate the absolute signed density. It must also dominate the projection of the absolute higher-order densities. In [the mass calculation](switches-mass.csv) the two-site lower envelope at $v=1$ is the greater of the absolute two-site density and

$$\frac3{16}(\pi/2)^2\sqrt{(2\cos u\cos w+\cos(u-w))^2+\sin^2(u+w)},$$

obtained by integrating the absolute three-site density over the last direction. Project this maximum and compare to the absolute one-site density. The resulting numerical lower bound is about .8984 of the allowed total mass. This inconclusive test retains some constraints on the unsigned distributions but loses simultaneous compatibility. The exact positive certificate above does not rely on the quadrature estimate.

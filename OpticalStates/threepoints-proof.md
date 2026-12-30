# 43Y · Four-setting consistency and one averaged calibration

[Reader guide](threepoints.md) · [Closest results](threepoints-protocol.md) · [Numerical checks](threepoints-check.md)

## Assumptions and exact result

Let $P(n,t)\in[0,1]$ be a continuous binary probability for preparation $n$ and matched test $t$ on $S^2$. Put $K=2P-1$ and assume $K(t,t)=1$. A trine $a,b,c$ has pairwise dot products $-1/2$, so $a+b+c=0$. Use a uniform random rotation of a fixed ordered trine. The mean of each directed edge probability is the same, denoted $p$. Define

$$
 D_t=K(a,t)+K(b,t)+K(c,t),\qquad
 W=3+2[K(a,b)+K(b,c)+K(c,a)] .
$$

The geometric assumption used is just

$$
 D_t^2\le W \quad\text{for each oriented trine and every } t. \tag{1}
$$

A symmetric positive semidefinite contrast matrix on each trine plus $t$ suffices. Its diagonal entries are one, so represent it by four real unit vectors on that set and apply Cauchy-Schwarz to the sum of the first three against the last. A global embedding is unnecessary. Reciprocity, antipodal complementation and covariance are unnecessary for the exact inference if (1) itself is assumed. The rotation distribution specifies the calibration measure, without imposing isotropy of $P$.

Since $\mathbb E W=12(p-1/4)$, $p\ge1/4$. At equality continuity and full support force $W=0$ everywhere. Thus $D_t=0$ for every trine and test. This is the zero-sum version of the established [trine frame argument](threepoints-protocol.md). The next section proves explicitly that $K(n,t)=a_t\cdot n$. Its range forces $|a_t|\le1$, and $a_t\cdot t=1$ forces $a_t=t$. Conversely $K=n\cdot t$ works. In complex wave coordinates $n,t$ are the Bloch directions of normalized pairs $g,h$ and direct expansion gives $P=|h^\dagger g|^2$. We have derived this for the measured table **conditional on** (1), self-match, continuity and saturation.

If $K$ is only measurable, changing the output vector assigned to one setting in the ordinary dot product construction preserves positive semidefiniteness and the mean, while changing a row and column. The pointwise conclusion then fails. With continuity and exact saturation, $W=0$ controls the edges, and self-match can actually be dropped as shown below.

## Rotation calculation

For a real function $f$ let $Tf(n)$ be its average at dot product $-1/2$ from $n$. Averaging a spherical harmonic about $n$ retains only its zonal component, so the multiplier in degree $l$ is $P_l(-1/2)$ for the Legendre polynomial $P_l$. Expanding the square gives, with normalized area,

$$
 \mathbb E[f(a)+f(b)+f(c)]^2
 =\sum_{l\ge0}(3+6P_l(-1/2))\|f_l\|_2^2 .
$$

Only degree one has zero weight. The sharp gap off that degree is $81/64$ at $l=4$. Through eight the Legendre values are $1,-1/2,-1/8,7/16,-37/128,-23/256,331/1024,-457/2048,-2413/32768$. For $l\ge9$ [Bernstein's inequality](https://arxiv.org/pdf/1803.00336#page=2) gives $|P_l(-1/2)|^2<4/(\pi\sqrt3(l+1/2))<(37/128)^2$. Applying the identity to each column proves linearity, everywhere by continuity.

**Redundant self-match in the exact scalar formulation.** After linearity, $|a_t|\le1$. For fixed $b$, the conditional mean of $a$ is $-b/2$. Hence $\mathbb E K(a,b)=-\tfrac12\int b\cdot a_b\,d\mu(b)$. At saturation this requires $b\cdot a_b=1$ everywhere. Thus the perfect diagonal follows even if it was not assumed, provided (1) with its fixed constant three is retained. A positive matrix argument with unknown diagonal would instead require bounding its diagonal by one, which also suffices for (1).

## Robust version

Here assume reciprocity, a perfect diagonal and $D_t^2\le W+e$ for a common error allowance $e\ge0$. Put $\rho^2=12(p-1/4)+e\ge0$. Write $K(n,t)=a_t\cdot n+g_t(n)$ by orthogonal projection. The gap gives $\|g_t\|_2\le 8\rho/9$ **for every test**, without assuming a common embedding. This is already a useful response-linearity bound.

A weaker but explicit bound for the full law is

$$
 \left\|P(n,t)-\frac{1+n\cdot t}{2}\right\|_{L^2(d\mu(n)d\mu(t))}
 \le 8\rho . \tag{2}
$$

The diagonal has measure zero in this norm, so it needs a separate argument. Condition on $a=n$ in the trine comparison. With $d(n)=\mathbb E[\sqrt{W+e}\mid a=n]$, Jensen gives $\|d\|_2\le\rho$ and $|h_t(n)|\le d(n)$ for $h_t=(I+2T)g_t$, since $I+2T$ kills the linear term. Use

$$
 g_t=(I-2T+4T^2)h_t-8T^3g_t .
$$

At $n=t$ the first contribution is bounded in absolute value by $d(t)+2Td(t)+4T^2d(t)$, of norm at most $7\rho$. On the complement of linear functions the norm of evaluation after $T^3$ is at most $6/5$. Indeed, the addition theorem bounds its square by

$$
 1+\sum_{l\ge2}(2l+1)P_l(-1/2)^6
 \le 1+2\left(\frac4{\pi\sqrt3}\right)^3
 \sum_{l\ge2}(l+1/2)^{-2}< (6/5)^2 ,
$$

using the midpoint bound by $\int_2^\infty x^{-2}dx$. This argument extends from harmonics to continuous functions by uniform polynomial approximation. Thus $\|1-a_t\cdot t\|_2\le(7+8(6/5)(8/9))\rho$.

Projecting in both variables gives $n^TMt$ with $M$ symmetric by reciprocity. The two projections commute, so the squared error is at most $2(8\rho/9)^2$ and $\|a_t-Mt\|_2\le\sqrt3(8\rho/9)$ since $\int nn^T=I/3$. For $B=M-I$ the fourth moment gives

$$
 \|n^TBt\|_2=\|B\|_F/3\le\sqrt{5/6}\,\|t^TBt\|_2 .
$$

Combining these estimates by the triangle inequality and dividing by two yields (2). The coefficient is conservative. It often gives only the trivial probability bound. This is an average control, with no assertion about arbitrary individual pairs at nonzero error.

## A table passing every triple

For a pair at spherical distance $\theta\in[0,\pi]$ use $K=\cos d(\theta)$ where

$$
 d(\theta)=
 \begin{cases}
 2\theta & 0\le\theta\le\pi/6,\\
 \pi/3 & \pi/6\le\theta\le\pi/3,\\
 \theta & \pi/3\le\theta\le\pi/2,
 \end{cases}
 \qquad d(\pi-\theta)=\pi-d(\theta).
$$

This continuous reciprocal law has perfect match and complementarity. It agrees with the required trine rate. Any triple of unit-vector angles can be realized if the three triangle inequalities hold and the perimeter is at most $2\pi$. This follows by placing the third vector at a feasible azimuth relative to the first two, or by the cosine Gram determinant.

If all original separations lie in $[\pi/6,5\pi/6]$, the transformed angles lie in $[\pi/3,2\pi/3]$ and the conditions hold. Otherwise flip an endpoint to its antipode if necessary so one side $c$ is at most $\pi/6$. The flip amounts to a sign change of one vector. Since $d$ is 2-Lipschitz, $|d(a)-d(b)|\le2c=d(c)$. Also $d(a)+d(b)\ge d(c)$, immediate if either side is at least $\pi/6$ and otherwise by doubling. Flipping the vertex opposite $c$ proves the perimeter bound by this same sum inequality. Every three-setting Gram test therefore passes, including degeneracies.

For the trine $(1,0,0),(-1/2,\pm\sqrt3/2,0)$ use $t=(\sqrt3/2,0,1/2)$. Then $W=0$ but $D_t=(1-\sqrt3)/2$. No room of any dimension realizes these four vectors together. This disproves replacement of the four-setting premise by positive semidefiniteness of **every triple**. It makes no assertion about every conceivable three-setting postulate.

Finally, the restriction to one great circle admits the Gram kernel $\cos(5(\phi-\psi))$, which passes the calibration there. In contrast the entire sphere admits the cube $(n\cdot t)^3$ through the tensor cube and the degree-five Legendre kernel by the addition theorem. These satisfy (1) but miss saturation. A minimum or calibration is doing physical work even in globally consistent geometry.

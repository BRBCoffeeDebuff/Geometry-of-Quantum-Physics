# Spectrum of the mean disk on great circles

[Reader](realcircles.md) · [Checks](realcircles-check.md) · [Literature and protocol](realcircles-protocol.md)

## Claim and observables

Let $F:S^{d-1}\to S(\mathcal H_{\mathbb R})$, $d\ge3$, be measurable, with reproducible real components. Take a uniformly distributed orthonormal pair $x,y$ and let $g(t)=F(x\cos t+y\sin t)$. Average the harmonic filling energy $\sum_n|n|\|\widehat g_n\|^2$ of [55S](signeddisk-proof.md) over frames, calling it $C$. Also use the bounded port

$$
Z=E_{x,y,t}\|g(t)+g(-t)-2\cos t\,g(0)\|^2/16
$$

with uniform independent $t$. Put $\delta=\|EF\|^2$ and $R=\min_A E_x\|F(x)-Ax\|^2$ for real linear $A$. Then

$$
C\ge1-\delta+\frac{R-\delta}{d-1},\qquad
R\le\frac{16(d-1)}{d+2}Z .
$$

The first estimate has a gap shrinking with dimension. The second has a constant below 16. For a centered map the minimum one is attained by isometries, provided the output dimension is at least $d$. Equality implies $F(x)=Ax$ almost everywhere, everywhere if continuous, and $A^\top A=I$ since the continuous quadratic form $\|Ax\|^2$ equals one on a full-measure subset of the sphere. No existence claim in smaller output dimension.

## Resolving the averaged disk

Write $w_\ell$ for the mean squared norm of the degree $\ell$ spherical harmonic projection of $F$. These sum to one, $w_0=\delta$ and $R=1-w_1$ since linear functions form degree one. With $\lambda=(d-2)/2$, rotation invariance gives

$$
E_{x,y}\langle g(t),g(0)\rangle=\sum_{\ell\ge0}w_\ell
\frac{C_\ell^\lambda(\cos t)}{C_\ell^\lambda(1)}.
$$

Here $C_\ell^\lambda$ is the Gegenbauer polynomial. This is the [Funk–Hecke identity](realcircles-protocol.md) for the conditional uniform latitude at angle $t$. It follows also by taking thin bands and passing to the limit first on polynomials, then by the $L^2$ contraction of the averaging operation. Rotation of the frame makes $g$ stationary, so the Fourier coefficients on the left are $E\|\widehat g_n\|^2$.

Factor the generating function $(1-2z\cos t+z^2)^{-\lambda}$ into the two factors with $e^{\pm it}z$. On normalizing at $t=0$, degree $\ell$ assigns weight

$$
\binom{\ell}{j}\frac{(\lambda)_j(\lambda)_{\ell-j}}{(2\lambda)_\ell}
$$

to frequency $2j-\ell$, using rising factorials. Equivalently draw $P$ from the beta distribution with equal parameters $\lambda,\lambda$, then add $\ell$ independent signs with conditional positive probability $P$. Denote the sum by $L_\ell$. The beta integral gives exactly these weights. This auxiliary random walk computes a correlation. It is not a model of the physical wave's path.

The cost per degree is $E|L_\ell|$. This follows by nonnegative summation, allowing infinite cost. It is zero at degree zero and one at degree one. For a fixed bias $p$, the expected increment of the absolute sum given its current value $s$ is one at zero and $(2p-1)\operatorname{sgn}(s)$ otherwise. The more likely sign of the sum agrees with the bias, by pairing opposite binomial outcomes. Thus the mean absolute sum is nondecreasing. In particular every degree from two on costs at least

$$
E|L_2|=2E[P^2+(1-P)^2]=d/(d-1).
$$

This proves the first bound. The underlying geodesic operator has prior art. Indeed the real-line squared increment integral with weight $1/t^2$ gives a multiple of $|n|$ on each periodic mode by scaling, the order-one instance of the [geodesic form](realcircles-protocol.md).

## Bounded filter

Averaged over starting angle, the port multiplier is zero for $|n|=1$, $3/8$ at zero and $1/4$ otherwise. Every even degree thus costs at least $1/4$ at the port. At odd degree $2j+1$ the conditional probability of $|L|=1$ is

$$
\binom{2j+1}{j}[p(1-p)]^j .
$$

Successive ratios are at most $(2j+3)/(2j+4)$, so among odd degrees above one the smallest port response occurs at degree three. It is

$$
\tfrac14 E[P^3+(1-P)^3]=\frac{d+2}{16(d-1)}.
$$

This proves the second bound. The two gaps are attained respectively by the vectors of all degree-two and all degree-three real orthonormal harmonics scaled to unit length. The sum of their squares is constant by invariance of the full degree space.

## A fresh sign measurement

Fix any orthogonal projections $P_i$ with pairwise orthogonal ranges summing to the identity. For a fresh uniform $x$, prepare all equally weighted control histories

$$
F\left(\sum_j(-1)^{b_j}P_jx\right).
$$

Apply the Walsh transform on the control bits. The linear part $A x$ contributes only amplitude $A P_j x$ at singleton $j$. Each sign change preserves the sphere measure. Parseval and contraction after projection off singletons bound the mean invalid fraction by $q\le R$. At the centered minimum the singleton fractions are exactly $\|P_jx\|^2$. These are powers in a vector interferometer, probabilities given the usual quantum readout. The finite-error control is averaged and does not control every prepared input.

For a normalized quadratic response $F(x)=\sqrt{d/(d-1)}(xx^\top-I/d)$ with Frobenius norm, every component is degree two and the vector is centered with unit norm. Evenness eliminates every odd number of minus marks, so $q=1$ and $C=1+1/(d-1)$. Thus a dimension-independent small-error conclusion based solely on excess cost is false.

## A surviving freedom

In four dimensions take the identity response and choose $J=\operatorname{diag}(R,R)$ or $K=\operatorname{diag}(R,-R)$, where $R$ here denotes an ordinary plane quarter-turn. Either transports correctly. For $x=(1,0,1,0)/\sqrt2$, $Jx$ belongs to $\operatorname{span}(x,Jx)$ and is orthogonal to $\operatorname{span}(x,Kx)$. The two ray projectors yield one and zero on the same real input. Both satisfy the surface criterion. In odd dimension $\det(J)^2=\det(-I)$ is impossible over the reals. A preferred global phase cannot be inferred from linearity alone.

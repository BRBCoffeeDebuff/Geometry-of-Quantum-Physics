# Two first moments and the sharp score of an internal clock

[Reader](insideclock.md) · [Checks](insideclock-check.md) · [Literature and protocol](insideclock-protocol.md)

Use the [registered model](insideclock-protocol.md). Pinch any joint input by total order $k$ since every effect respects that decomposition. Only the signal carries the phase $e^{ij\theta}$. Write $p_k$ for sector weights, and $u_j$ for the nonnegative square roots of the conditional probabilities of signal order $j$ in each occupied sector. Here $0\le j\le n=\min(k,2)$.

By the [adjacent-block argument](clockfuel-proof.md), each first coefficient is drawn from coherences within these blocks. The trace norm of each neighboring block is at most the geometric mean of its two diagonal traces, by factoring through the positive square root. Thus both optimal gains are
$$
g_s=\frac23 F,\qquad g_c=F/\sqrt3,\qquad
F=\max\sum_k p_k u^T C_n u ,
$$
where $C_n$ has off-diagonals $1/2$ between neighbors and zeros elsewhere. Equality in the optimization follows by using the pure vectors $\sum_j u_j|j,k-j\rangle$ within sectors and the Fourier effects from [51Z](sixclock-proof.md) compressed to the present orders. No choice of phases across different totals matters. Treating a joint input as a product of its marginal states would lose precisely the needed coherence.

### Optimal allocation

Write $Q_n=\mathrm{diag}(0,\ldots,n)$. Penalize the signal order by $z\ge0$. The top eigenvalues of $C_n-zQ_n$ are
$$
\lambda_0=0,\quad \lambda_1=(\sqrt{1+z^2}-z)/2,\quad
\lambda_2=\sqrt{1/2+z^2}-z.
$$
These follow from the quadratic and the cubic centered at $-z$. The slopes of the broken line through these three points and then horizontal are decreasing. Indeed $\lambda_1\le\lambda_2\le 2\lambda_1$, by compression and direct comparison. Every sector pays at least its order in the total budget. Jensen's inequality applied to this nondecreasing concave line bounds the objective by its value at $L$ plus $z/2$.

* For $0\le L\le1$, take $z=0$. Mix the vacuum with probability $1-L$ and the balanced order-one pair with probability $L$. This attains $F=L/2$ at mean signal $L/2$.
* For $1\le L\le2$, use weights $a=2-L$ and $1-a$ on totals 1 and 2. Set
$$
a\frac{1-z/\sqrt{1+z^2}}2+(1-a)(1-z/\sqrt{1/2+z^2})=1/2 .
$$
The left side decreases strictly and the solution lies in $[0,1/\sqrt6]$. These are the two mean signal orders of the positive top eigenvectors, by differentiating their eigenvalues. Use those two vectors to attain
$$
F(L)=z/2+a\lambda_1(z)+(1-a)\lambda_2(z).
$$
* At and above 2 a total of two suffices. Use $z=1/\sqrt6$ and the vector $(3,\sqrt6,1)/4$. The value is $\sqrt6/4$. It cannot occur at smaller mean total because the slope $\lambda_2-\lambda_1$ at this multiplier is strictly positive. Equality requires zero weight below two. With mean total at most two, all weight must be at two. For nondegenerate arms the three populations and both saturated adjacent block moduli fix the pure state up to diagonal phases. This last claim follows by representing the density matrix as a Gram matrix and using equality of Cauchy–Schwarz on both links.

The switched gain crosses the unrestricted common benchmark at $F=3\sqrt2/8$. There is a unique crossing since each segment below two increases strictly. The first order and second order here refer to eigenvalues, not spatial directions or a presumed number of detector hits.

### Which correlations matter?

With a pure signal marginal, support lies in that ray tensored with the reference, by positivity on its orthogonal complement. The product requirement then follows. Pinching a coherent product by total order is a mixture of common phase rotations, hence separable, and it preserves every allowed score. It can have two diagonal local marginals and a good joint score. Diagonal marginals alone cannot prove entanglement.

With reference support on $d$ consecutive orders, every separable input obeys
$$
F_{\mathrm{observed}}\equiv3g_s/2\ \le\ \cos(\pi/(d+1))\,\sqrt6/4 .
$$
For a product use the two factors in 52A, with signal factor at most $\lambda_2(z)+z\langle Q\rangle$ for any $z$. Average this affine inequality over the decomposition, take $z=1/\sqrt6$ and use the mean cap. Bounded support passes to almost every product in the decomposition by positivity. The bound is attained at the indicated width with no extra total constraint. The same averaging over a probability measure of products works in separable Hilbert spaces. Even with an unbounded ladder no normal product at positive signal sharpness can attain unit reference visibility. Equality at the absolute optimum is thus impossible for a separable mixture. An extra uncharged reference invalidates this comparison.

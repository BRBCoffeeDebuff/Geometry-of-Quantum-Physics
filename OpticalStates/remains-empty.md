# 39V · Can any rare yes event leave vacuum?

[Reader](remains.md) · [Branch wave and notation](remains-proof.md) · [Screen](remains-method.md) · [Checker](remains_cert.py) · [Bounds](remains-bounds.csv)

## 1. Complete vacuum

For a one-photon input write the outgoing yes wave as $(az|0_r\rangle+c|1_r\rangle)g(z)$ in Gaussian measure. Projection of the **whole field** on vacuum gives the vector $a\int zg\,d\gamma$. Its squared norm is the joint probability of yes and vacuum. After dividing by the photon yes probability $p=\int m\|g\|^2d\gamma$, Cauchy–Schwarz gives two bounds
$$
P(0_{\rm all}\mid1,\mathrm{yes})\le
\min\left(\frac{b d}p,\ b\int\frac{z^2}{j+bz^2}\,d\gamma\right).
$$
The second bound equals $1-j M$ with $M=\int 1/(j+bz^2)\,d\gamma$. It lies between 0.53796866 and 0.53796867. Over arbitrarily rare events it is the exact supremum. The maximizing unrestricted scalar multiplier is proportional to $z/m$. See §3 for approximation by the actual pointer.

## 2. The original mode alone

An even weaker requirement is vacuum in $v$ while allowing arbitrary excitations in $s$. Write $g_n$ for the vector coefficients of $g$ in $e_n=\mathrm{He}_n/\sqrt{n!}$. For total occupation $k$, the branch coefficients of $|k,0\rangle_{u,r}$ and $|k-1,1\rangle_{u,r}$ are
$$
x_k=a(\sqrt k\,g_{k-1}+\sqrt{k+1}\,g_{k+1}),\qquad y_{k-1}=c\,g_{k-1},
$$
with negative indices absent. Use $u=a v+c s$, $r=c v-a s$. Their combined amplitude with the entire $k$ in $s$ is $c^kx_k-a\sqrt k\,c^{k-1}y_{k-1}=a c^k\sqrt{k+1}\,g_{k+1}$. The terms in $g_{k-1}$ cancel. Hence
$$
P(0_v,\mathrm{yes}\mid1)=\sum_{n\ge1} b n j^{n-1}\|g_n\|^2.
$$
For the cubic, $2j<1$, so successive weights decrease and this sum is at most $bd$. This supplies a directly useful test at known rates. It forces at least $p-bd$ of **all photon trials** to give both a yes and at least one outgoing excitation of $v$. There is no need to know which spectral value of the field occurred.

To remove any restriction on rate, take the largest quotient of this series by $p$. Vector-valued functions cannot improve it since each coordinate obeys the same bound. Truncate to $1\le n\le N$. The map from $L^2(m\,d\gamma)$ to the weighted coefficients has squared norm equal to the largest eigenvalue of
$$
G_{kl}=\sqrt{w_k w_l}\int e_k e_l/m\,d\gamma,\qquad w_k=b k j^{k-1}.
$$
The omitted ratio is at most $w_{N+1}/j$ by Parseval and $m\ge j$. At $N=18$ the [rational enclosure](remains-bounds.csv) gives the supremum in
$$
\boxed{\quad 0.5697266030 < \sup P(0_v\mid1,\mathrm{yes}) <0.5697266033 .\quad}
$$

## 3. Why the suprema apply to this meter

Every finite pointer superposition as a rank-one effect gives a scalar $g$ equal to a polynomial times $\exp[-(w-1)z^2/4]$ up to scaling, by the [overlap formula](recognize-proof.md#3-the-state-that-a-position-reading-discards), $w=\sqrt{1+V}$. Conversely every such polynomial is available because $q>0$ and the Hermites span all polynomials of finite degree. Scaling the pointer vector to unit norm does not change the ratios.

These functions are dense in $L^2(m\,d\gamma)$. Orthogonality to all of them would give a finite measure, obtained by multiplying the candidate by the extra Gaussian and $m\,d\gamma$, with every moment zero. Its transform is entire by the Gaussian envelope and Cauchy–Schwarz, hence identically zero. Fourier uniqueness forces the candidate to vanish. Both numerator maps are continuous in that norm since $j>0$. Approximation proves sharpness as a supremum without any prescribed success rate. We claim no exact finite-probability maximizer. With exact overlap $b=1$ the missing spectator and singularity at $z=0$ require a separate argument. In that case total vacuum still cannot be certain at positive rate, since $zg(z)$ would have to be a nonzero constant with $g$ bounded.

## 4. Checking without a floating-point eigensolver

Use $B=0.773454712248635$ and $J=1-B$ for the arithmetic. The true $b$ differs by less than $10^{-15}$ by the [$\pi$ interval](afford-proof.md). The derivative of any numerator weight in §2 is bounded by the sum $1/b^2+2/b^2<6$ in this range, summing the magnitudes of the two derivative terms over all $n$. The denominator changes by at most relative $5\,10^{-15}$ and is at least $0.226\|g\|^2$. An added $50\,10^{-15}$ in either direction covers the quotient, using that the probability is at most one. The truncated numerator is smaller than the full one.

With $\alpha=J/(2B)$ direct Gaussian integration gives
$$
M_B=e^\alpha\left[\sqrt{\frac{\pi}{2BJ}}-\frac1B\int_0^1e^{-\alpha x^2}dx\right].
$$
For example use the Laplace integral for $1/(J+Bz^2)$ and substitute $\sqrt{1+2Bt}$ in the resulting integral over $t$. The [checker](remains_cert.py) uses the [enclosed digits](afford-proof.md), integer square roots and 22 Taylor terms. The positive exponential tail is at most twice its first omitted term and the negative exponential integral has the alternating remainder. Compute $\mu_0=M_B$, $\mu_{2k+1}=0$ and $\mu_{2k+2}=((2k-1)!!-J\mu_{2k})/B$ with $(-1)!!=1$ for the moments of $d\gamma/(J+Bz^2)$.

To test whether $G<tI$ by positive definiteness, remove the square roots by congruence. Subtract the Gram matrix of the **unnormalized** Hermites under this measure from the diagonal with entries $t(n-1)!/(B J^{n-1})$. Use exact rational symmetric elimination and require every pivot positive. Positive definiteness at both endpoints of the interval for $M_B$ implies it throughout by affinity. For a lower certificate use only the odd block. There increasing $M_B$ subtracts a positive rank-one matrix from the Gram, because the derivative of the moment of $z^{2k}$ is $(-J/B)^k$. Equivalently take the imaginary parts of the odd polynomials evaluated at $i\sqrt{J/B}$ and negate their outer product. Failure of positive definiteness at the larger endpoint therefore gives a lower bound for the whole interval. The first row $N=1$ is also the independent complete-vacuum result in §1.

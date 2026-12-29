# 41F · Sharp blank bound with a coherent mean

[Reader](neverpair.md) · [Checks](neverpair-check.md) · [Predecessors](neverpair-protocol.md)

## Result

A pure filled sea in finitely many channels undergoes a smooth pointwise unitary multiplication. Use the smooth orthonormal diagonal density modes and the frequency split of [41D](resolved-proof.md), on the ring or in its specified line chart. Let $N$ be the total in a finite accepted bank. Suppose $\Pr(N\ge2)=0$.

Use a unitary mode change so that $\langle b_i^\dagger b_j\rangle=\lambda_i\delta_{ij}$. Retain the $r$ positive eigenvalues. Put $\gamma_i=\langle b_i\rangle$, $p=\Pr(N=1)=\sum\lambda_i$ and
$$
 \beta^2=1-\sum_{i=1}^r|\gamma_i|^2/\lambda_i .
$$
For $r=0$ the source is silent. Otherwise $\beta^2>0$, every $\lambda_i<\beta^2$ and
$$
 \boxed{\quad\sum_i\frac{\lambda_i}{\beta^2-\lambda_i}\le1,\qquad
 p\le\beta^2\frac{r}{r+1}\le\frac{r}{r+1}.\quad}
$$
In particular at least $1/(r+1)$ of the probability is blank. The last bound is sharp for every $r$ by [41E](several-check.md) with $m=r+1$. The first bound is attained there and also with a nonzero mean for $r=1$ in [the partial rotation](neverpair-check.md). Exact deterministic total one is ruled out as a corollary, independently of the earlier arguments. Equivalently, for $r=1$ with $\lambda>0$ one must have $2\lambda^2+|\gamma|^2\le\lambda$.

## 1. Keep the scalar from normal ordering

Use the multiplier $F_i=U^\dagger\operatorname{diag}(f_{ia})U$ and its occupied, empty blocks $A_i,D_i,C_i,B_i$ as in 41D. Pulled back to the vacuum, $b_i$ acts as $\gamma_i I+d\Gamma_P(F_i)$. A scalar matters now because vacuum and one can interfere.

Pair exclusion gives $b_i b_j\Psi=0$ for every pair. Any linear combination has a crossing of rank at most one by the two-pair minors. No nonzero combination of the active $C_i$ can vanish. If it did, the corresponding annihilator would act on $\Psi$ by a scalar, which would have to vanish by squaring. This contradicts strictly positive occupation on the active subspace.

As in [41E §1](several-proof.md), the crossings have a common bra or ket, and one shared clock. The necessary one-pair and vacuum equations are
$$
 B_i C_j-C_j A_i+\gamma_i C_j+\gamma_j C_i=0,\qquad
 \operatorname{tr}(D_i C_j)+\gamma_i\gamma_j=0 .
$$
To turn a common ket into a common bra, transpose the symbols, exchanging the occupied and empty blocks under level reversal, and replace $\gamma_i$ by $-\gamma_i$. These equations and the occupation Gram matrix are preserved. We can therefore use the common bra case throughout. In the shared disk coordinate from 41D, with $y=z^{-1}v$, $\|v\|=1$,
$$
 C_i=|t_i\rangle\langle y|,\qquad F_{i,1}=t_i v^\dagger,\qquad F_{i,n}=0\quad(n>1).
$$
The $t_i$ are independent constant vectors, perpendicular to $v$ by tracing. They need not be orthogonal. Set $R=\operatorname{span}(v,t_1,\ldots,t_r)$.

## 2. Put the lost amplitude back into the geometry

The one-pair equation on $y^\perp$ gives $A_i^\dagger y=\bar\alpha_i y$ for some $\alpha_i$. On $y$ it gives $B_i t_j=(\alpha_i-\gamma_i)t_j-\gamma_j t_i$. Put
$$
 w=z^{-1},\qquad E=I-vv^\dagger+wvv^\dagger,\qquad
 H_i=E^\dagger(F_i-(\alpha_i-\gamma_i)I)E
$$
on the boundary. As in 41E the matrix extends analytically in $w$ to the disk. The only pole of $F_i$ comes from $t_i v^\dagger/w$ and $v^\dagger F_{i,0}=\alpha_i v^\dagger$. The vacuum equation is $v^\dagger F_{i,-1}t_j=-\gamma_i\gamma_j$. Reading the constant terms now gives
$$
 H_i(0)v=x_i:=t_i+\gamma_i v,\qquad
 H_i(0)t_j=-\gamma_j x_i,\qquad H_i(0)x_j=0 .
$$
Thus $R$ is invariant and the restriction is nilpotent. Crucially,
$$
 x_i^\dagger x_j=t_i^\dagger t_j+\bar\gamma_i\gamma_j
 =\langle b_i^\dagger b_j\rangle=\lambda_i\delta_{ij}.
$$
Use $u_i=x_i/\sqrt{\lambda_i}$ and the unit vector $e$ in $R$ orthogonal to all $u_i$, with $e^\dagger v=\beta>0$. The projection formula gives exactly the stated $\beta^2$. Positivity follows from independence of the $t_i$, since $v$ cannot lie in the span of the $x_i$. Consequently
$$
 H_i(0)e=\sigma_i u_i,\qquad \sigma_i=\sqrt{\lambda_i}/\beta .
$$

## 3. Each mode has one unit of normalization

Use normalized circle measure and write $g_{ia}=f_{ia}-\alpha_i+\gamma_i$ in the new chart. On the boundary $H_i$ is normal, with eigenvalues $g_{ia}$ and common diagonalizer $V=UE$. The characteristic polynomial identity extends inside by analyticity. In particular the $g_{ia}(0)$, counted with multiplicity, are the eigenvalues of $H_i(0)$ even if this matrix is defective.

Dirichlet normalization, Parseval, and boundary unitarity give
$$
 1\ \ge\ \int\sum_a|g_{ia}|^2-\sum_a |g_{ia}(0)|^2
 =\int\|H_i-H_i(0)\|_F^2+
   \left(\|H_i(0)\|_F^2-\sum_a|g_{ia}(0)|^2\right).
$$
Indeed the left inequality drops the weights $n\ge1$ in a Fourier sum. The clock change preserves that weighted sum. The parenthesis is at least $\sigma_i^2$. In a basis starting with $R$ the matrix is block triangular. Its restriction to $R$ has squared norm $\sigma_i^2$ and all eigenvalues zero. The remaining diagonal block has squared norm at least the squared eigenvalue sum by ordinary unitary triangularization. Dropping the off-diagonal block can only decrease the norm. Since $H_i(0)u_j=0$ we have proved
$$
 \sum_j\int\|H_i u_j\|^2\le 1-\sigma_i^2 .
$$

## 4. The shared direction cannot be spent repeatedly

Let $\xi=Ve$, $a_{kj}=(Vu_j)_k$ and $d_k=\sum_j|a_{kj}|^2$. For any real constants $h_i$, the mean value property at zero and two applications of Cauchy–Schwarz give
$$
 \begin{aligned}
 \left|\sum_i h_i\sigma_i\right|^2
 &=\left|\int\sum_k \xi_k\sum_i\bar a_{ki}h_i g_{ik}\right|^2\\
 &\le\int\sum_k d_k\sum_i h_i^2 |g_{ik}|^2\\
 &=\sum_i h_i^2\sum_j\int\|H_i u_j\|^2
 \le\sum_i h_i^2(1-\sigma_i^2).
 \end{aligned}
$$
Here $\sum_k|\xi_k|^2=1$. Testing one index first shows $\sigma_i^2\le1/2$. Set $h_i=\sigma_i/(1-\sigma_i^2)$ to obtain $\sum_i\sigma_i^2/(1-\sigma_i^2)\le1$. Convexity of $x/(1-x)$ then proves the announced bound on $p$.

The mean need not be observed to use the weaker rank ceiling. One may replace rank by the total number of accepted modes. No property of a particular drive cost, temperature perturbation, detector efficiency or sampling distribution was used to derive the ideal inequality. A mixture of different allowed drives individually obeying exact pair exclusion still obeys the common bank-size ceiling by averaging. The phase refinement above is proved for the stated pure preparation.

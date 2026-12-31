# 59W · Minimum Hilbert dimension and the simultaneous leading energy bound

[Reader](datememory.md) · [Checks](datememory-check.md) · [Literature and protocol](datememory-protocol.md)

### Count the hidden states

Use [59V](lastingdate-proof.md) with a pure launch and $p_j>0$ at each tick, $1\le j\le N$. Then the minimum total dimension is
$$
D_{\min}=N+N(N+1)/2.
$$
For a first report at $j$, the $N-j+1$ vectors $U^l w_j$, $0\le l\le N-j$, are in the same date sector. Yet for $1\le l\le N-j$,
$$
\langle w_j,U^l w_j\rangle
=\langle U x_{j-1}-x_j,U^l w_j\rangle
=\langle x_{j-1},U^{l-1}w_j\rangle=0 .
$$
Thus they are mutually orthogonal. Distinct dates are orthogonal by the readout. This is a finite-horizon version of the obstruction to entering a permanently invariant [halt sector](datememory-protocol.md).

Let $X$ have the blank columns $x_0,\ldots,x_{N-1}$ and $X'$ the columns $x_1,\ldots,x_N$. Preservation of inner products gives
$$
X^\dagger X=(X')^\dagger X'+\operatorname{diag}(p_1,\ldots,p_N).
$$
The first matrix has full rank. The $N$ blank dimensions are separate from all the recorded ones. Even a tiny positive $p_j$ counts. For missing dates this proof gives only the lower bound $\#\{j:p_j>0\}+\sum_{j:p_j>0}(N-j+1)$.

### Attainment

Put $Q_j=\sum_{i\le j}p_i$, $q=Q_N$, and prescribe the live Gram matrix on indices $0,\ldots,N$ as
$$
B(a)=\operatorname{diag}(1-Q_j-a)+a\,\mathbf1\mathbf1^\dagger .
$$
Choose the largest $a\in[1-q,1]$ with $B(a)\succeq0$. The left endpoint is feasible. The right endpoint fails by the principal pair $0,N$. At the maximum, continuity forces a zero eigenvalue. The leading $N$-block exceeds the trailing block by the positive diagonal of report probabilities. Thus the rank is exactly $N$.

Realize the live vectors in $N$ dimensions. Add orthonormal vectors $e_{j,l}$ for every blue position in the picture. Map
$$
x_{j-1}\longmapsto x_j+\sqrt{p_j}\,e_{j,0},\qquad
e_{j,l}\longmapsto e_{j,l+1}\quad(l<N-j).
$$
This preserves the source Gram matrix by construction. Extend the isometry arbitrarily to a unitary of the same dimension. Group all $e_{j,l}$ at fixed $j$ into the date-$j$ readout. This works for every vector of strictly positive first-date probabilities with total at most one. No assignment beyond the horizon is required. Subdividing a date into arm labels would impose extra constraints.

### Can minimum size still achieve the energy law?

Yes, to leading order when $Q_j=F(j/N)$ with no terminal atom. On the launch vector the constructed orbit has moments $a$ for orders 1 to $N$ since $x_0$ is orthogonal to all records. Thus its angular law matches $a\delta_0+(1-a)$ times uniform angle, meaning a mixture with weights $a,1-a$, through degree $N$.

Choose a scalar phase offset for the entire step. It changes no record probabilities. To see that a good offset exists, average over offsets $\delta+u$ using the degree-$N$ kernel and positive shift of [59V, Eq. 2](lastingdate-proof.md) with $m=N+1$. The resulting mean folded angle depends only on those moments. Uniform angle contributes $\pi$, and the zero atom costs at most $4\pi/(3Z^{1/4})$. Therefore some offset and folded positive logarithm give
$$
h\langle G\rangle\le (1-a)\pi+4\pi/(3Z^{1/4})\le q\pi+O(N^{-3/4}).
$$
Together with the 59V lower bound this proves simultaneous leading optimality. Varying the offset and folding selects a physical generator with the same grid probabilities. It need not preserve the intermediate continuous motion. No exact joint optimum at finite $N$ is claimed.

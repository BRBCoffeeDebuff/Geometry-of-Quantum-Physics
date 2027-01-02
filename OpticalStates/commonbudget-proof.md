# Uniform resource bound, extension and quantitative stability

[Reader](commonbudget.md) · [Checks](commonbudget-check.md) · [Literature and protocol](commonbudget-protocol.md)

Use the [52X model](fourpaths-proof.md) with integer $n\ge1$ replacing two in all input differences. Put $F=(S-n)/m$, $A_i=Q_i-F$ on the cyclic space. The same central twist gives an honest $U(m)$ representation with integral $A_i$, total $n$ and input weight $(n,0,\ldots,0)$. The original phases and costs still include $F$. Define
$$B=\sup_g\sum_i\langle |Q_i|\rangle_g,$$
where the expectation is on the transformed preparation. This is a uniform bound on an expected cost, not a maximum over spectral outcomes.

At identity the cost is $\mathbb E[|n+F|+(m-1)|F|]\ge n+(m-2)\mathbb E|F|$. The symmetric wave with zero offset has cost $n$ everywhere. For $m\ge3$, equality forces $F=0$. In every rotated state all orders must then be nonnegative, since their sum is $n$. By the stabilizer argument in 52X and [the boundary proof](onearm-proof.md), the cyclic wave is $\mathrm{Sym}^n$ up to multiplicities. Conversely this wave works for every number of paths, extending by an isometric inclusion of the occupied mode space. The same representation on the old modes gives the old Gram kernel and output distributions.

For $m=2$, equality requires $-n\le f\le0$ on every component by identity. Any spin higher than $n/2$ has a nonzero chance, after uniform mixing, of $|l|>n/2$. The two-path cost at each magnetic value is $2\max(|n/2+f|,|l|)$ and is at most $n$ on the ordinary spin. For higher spins the **mean** could be below $n$, so a tail alone does not exclude them for this expected budget. The shifted ordinary waves on this whole segment are sufficient to establish nonuniqueness. We make no classification of all two-path minimizers. Requiring unchanged absolute input when extending to three paths singles out zero shift, and then any higher spin would cost extra.

## If the budget is nearly minimal

For $m\ge3$ and $B\le n+\epsilon$,
$$\mathbb E|F|\le \epsilon/(m-2),\qquad
\Pr_g(\exists i:A_i<0)\le b=\frac{m-1}{m-2}\epsilon.$$
Indeed $\sum |A_i|\le\sum |Q_i|+m|F|$. Any negative integer adds at least two above $n$. The subscript denotes any **fixed** orientation, with probability from the spectral measure.

Let $\delta$ be the input weight outside the untwisted symmetric-power isotype. The following bound is uniform in the number of unobserved spins,
$$\boxed{\quad \delta\le \left(2+\frac{m+n+1}{m}\right)b.\quad}$$

1. Let $K=U(m-1)$ act on the other paths. For $h\in K$ diagonalize $h$ by $k\in K$. On the state rotated by $k^{-1}$ the other integer orders sum to zero. Unless some are negative, all are zero and the diagonal action is trivial. Hence $1-\operatorname{Re}\langle U_A(h)\rangle\le2b$ for the untwisted representation. Integrating over $K$ bounds the weight outside the $K$-fixed subspace by $2b$. In particular this bounds the entire weight in types with **no** $K$-fixed vector.
2. The remaining types have dominant weight $(n+k,0,\ldots,0,-k)$ for $k\ge0$ by [interlacing](commonbudget-protocol.md). Haar orientation on the full group makes each irreducible block maximally mixed. Haar phase lifts change none of the order probabilities. To count nonnegative weights, realize the type as the traceless part of $\mathrm{Sym}^{n+k}\otimes\overline{\mathrm{Sym}^k}$. The contraction is onto the analogous tensor with each degree reduced by one, since its adjoint is multiplication by the squared radius, which is injective. The kernel is irreducible by the [complex harmonic decomposition](commonbudget-protocol.md) with the indicated highest weight, exhibited by the first forward and last conjugate coordinate.
3. Write $D_j=\binom{m+j-1}j$ for $j\ge0$, $D_{-1}=0$. In the large tensor a nonnegative weight is a pair of compositions with the forward counts at least the reverse counts in each coordinate. Choose the reverse composition, then the residual of size $n$. Subtract the trace space to obtain nonnegative fraction
$$\frac{D_n(D_k-D_{k-1})}{D_{n+k}D_k-D_{n+k-1}D_{k-1}}
=\frac{D_n}{D_{n+k}(1+k/(m+n+k-1))}.$$
This decreases with $k$ and equals $(n+1)/(m+n+1)$ at one. Thus Haar probability of a negative order is at least $m/(m+n+1)$ in each such unwanted type. Its total weight is at most $b(m+n+1)/m$. This gives the stated result without assuming stabilizer invariance.

The untwisted order histogram differs in total variation from the multinomial by at most $\delta$ at **every** orientation. Indeed, order projections preserve irreducible blocks and the ordinary block has just one input weight line per copy. For the actual orders couple the untwisted histogram to its common shift. With probability at least $1-\delta-\epsilon/[(m-2)d]$ the ordinary component occurs and each coordinate shift is smaller than $d$. No claim of total variation control on the actual orders follows. A nonintegral determinant shift can make the supports disjoint while adding arbitrarily little cost.

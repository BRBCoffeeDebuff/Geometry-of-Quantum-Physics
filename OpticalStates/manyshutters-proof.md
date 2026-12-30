# Shared cancellation paths and a quantitative cover

[Overview](manyshutters.md) · [Known lemma and assumptions](manyshutters-protocol.md) · [Checks](manyshutters-check.md)

## A single passive device

Let $T$ consist of $n$ target groups, each contributing $(x/n,y/n)$ to two monitored outputs. Use two additional groups $A=B=(-kx/n,0)$ for fixed $2\le k\le n$. Phases are absorbed into output conventions, $x,y\ge0$. A change of the signs of the controls implies the necessary contraction condition
$$
 b^2x^2+y^2\le1,\qquad b=1+2k/n .
$$
It is sufficient. On the boundary choose target input powers $(b x^2+y^2)/n$ and control powers $bk x^2/n$ each. They sum to one. Columns of the measured rows are each group's contribution divided by the square root of that input power. The product of this matrix with its adjoint has unit eigenvector $(b x,y)$ of eigenvalue one, with other eigenvalue $(b-1)y^2/[b(bx^2+y^2)]\le1$ by determinant. Complete as in [45G](doublezero-proof.md), dropping zero columns as needed. Attenuate for interior points.

At equal output brightness the target-only transmission is bounded sharply by $2/(1+b^2)$. The constraint excludes full transmission when $x>0$ at finite $n$ with this choice of controls. It does not exclude it for a different design.

## The joint assumption

Let $C(S)$ be a nonnegative coincidence probability for shutter set $S$ in this **same** apparatus. Suppose $C$ as a function of the open bits is a multilinear polynomial of degree at most two, including a possible constant. For any subset $U\subset T$ of size $k$, the three pairs of groups among $U,A,B$ each have a zero port. With ideal darkness and no background, [45G](doublezero-proof.md) gives $C(U)=0$. Substituting a common binary shutter for all members of a group preserves degree at most two on bits.

Let $m_j$ average $C$ over subsets of size $j$ within $T$, controls blocked. Sampling a uniform subset includes any given singleton with probability $j/n$ and any pair with probability $j(j-1)/(n(n-1))$. Eliminating summed linear and quadratic terms gives the background-inclusive version of [Surya and Wallden's identity](manyshutters-protocol.md):
$$
 C(T)=F m_k - B n m_1 + H m_0,\qquad
 F=\frac{n(n-1)}{k(k-1)},\quad B=\frac{n-k}{k-1},\quad
 H=1-F+nB=\frac{(n-1)(n-k)}k .
$$
Thus $C(T)\le F m_k+H m_0$. In the ideal dark case the upper bound is zero. Equivalently an upper limit from [45G](doublezero-proof.md) can replace each $C(U)$ and then be averaged. The $F$ factor on a directly measured $m_k$ is sharp for general nonnegative degree-two tables with zero blank, as $C(S)={|S|\choose2}/{n\choose2}$ on the targets demonstrates. An independently known error in the global identity must be added if it is approximate.

If the only assumptions are the three-group tests on each small $U,A,B$, this conclusion can fail. For $k<n$ set the coincidence rate to zero except with all target shutters open and both controls closed. A small positive rate there fits the two output marginals whenever they have slack. It changes none of the small tests. This is a higher-order term. For equal targets a physical two-excitation input also need not obey the identity.

## A sampling distinction

Uniform independent random subset choices estimate $m_k$ directly even for unequal arms. This uses a fixed device with controlled settings and an unchanged source. Different shutters must not change the other contributions. Conditioning on two-path launches that happen to click would invalidate the identity. A random subset check avoids counting every pair individually. At fixed $k$ it still needs coincidence bounds on the scale $1/n^2$ for a useful fixed absolute bound on the target. Keeping $k/n$ fixed controls amplification but also leaves a fixed transmission deficit.

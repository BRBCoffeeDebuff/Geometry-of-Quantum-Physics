# 59D · Lower convex envelope and nested measurements

[Reader](shortlist.md) · [Checks](shortlist-check.md) · [Literature and protocol](shortlist-protocol.md)

### The optimization

Let $p_i=1/m$ and $X$ be the posterior after the resolved, nonnegative diagonal instrument. Require $EX=p$ and $E\sqrt{X_iX_j}=C/m$ for all $i\ne j$. The mean output matrix then has every cross term multiplied by $C$ for any fixed input phases. A classical label with the same likelihoods gives exactly the same posterior calculation. The share cost is
$$
Q=E\|X-p\|^2=E B(X)-1/m,\quad B(x)=\sum_i x_i^2.
$$
Put $A(x)=(\sum_i\sqrt{x_i})^2$, so $EA=1+(m-1)C=r$. Write $r=k+t$, $1\le k<m$, $0\le t\le1$. Then
$$
Q_{\min}=(1-t)/k+t/(k+1)-1/m .
$$
Equality requires uniform posteriors on sets of sizes $k$ and $k+1$ with total probabilities $1-t$ and $t$. The pair and mean constraints still apply to how those sets are chosen. They need not imply a unique distribution over sets.

### Two-coordinate proof

Minimize $B+a A$ on the compact simplex with $a=1/[k(k+1)]$. Fix all but two coordinates, fix their sum $b$, and vary $z=\sqrt{x_i x_j}$ from 0 to $b/2$. The variable part is
$$
-2z^2+a(2z+2U\sqrt{b+2z}),\quad U=\sum_{\ell\ne i,j}\sqrt{x_\ell}.
$$
It is strictly concave. Any unequal pair of positive entries would be interior and could be improved at one end. Thus every positive entry of a minimizer is the same. For support size $j$ the value is $1/j+aj$, minimized precisely at $k,k+1$ by taking successive differences. Averaging this pointwise supporting line proves the bound and its equality restriction. It uses only the sum of the pair coherences. As a result, even a calibration of their mean suffices for the lower bound.

### Attaining every pair constraint

For size $j$ use one diagonal mask per subset $S$ of size $j$. Its entries on $S$ equal $\binom{m-1}{j-1}^{-1/2}$, and all others vanish. Summing squared entries gives 1 in each column. A pair survives with factor $(j-1)/(m-1)$ by counting common subsets. The report has posterior uniform on $S$ for uniform input. Mix the two operators’ families using the stated probabilities and record the size. This is the [known list decomposition](shortlist-protocol.md) at each knot.

For a full decreasing schedule $C_i$ from 1, draw a common $U$ uniformly on $[0,1)$ and set $j_i=\lfloor 1+(m-1)C_i+U\rfloor$. Begin with all paths and delete uniformly until the desired size is reached at each step. Conditional on the current set and the schedule, the new posterior averages to the old one. To realize the stated deletion law on a uniform input, use the corresponding smaller masks within the surviving subspace. Equivalently draw a label uniformly at the start and exclude uniformly among paths other than that label. A null arm never returns. The prior random schedule is independent of the path and may be known to the instrument. Each list conditional on size is uniform. The **unconditional** pair factors are exactly $C_i$. A fixed conditional decay after every history is a stronger premise.

For a fixed number of paths and a Lipschitz schedule sampled in $n$ steps, the expected squared increments are the differences of successive $Q_{\min}$, hence $O_m(1/n)$ with constant depending also on the schedule. Martingale orthogonality and [59A](jumpcost-proof.md) applied to the centered coordinates give minimum leading action $H^2 Q_{\min}\log(n)/\pi$, up to a bounded offset. For any competing martingale with this schedule a uniform bound on each mean squared step follows from the pair constraints. Indeed $A(x)=1+2\sum_{i<j}\sqrt{x_ix_j}$ is strongly concave on the simplex. In the interior the negative second derivative on a tangent vector $v$ is
$$
\tfrac12\sum_{i<j}\sqrt{x_ix_j}(v_i/x_i-v_j/x_j)^2
\ge\tfrac12\sum_i v_i^2/x_i\ge\tfrac12\|v\|^2 ,
$$
using $\sqrt{x_ix_j}\ge x_ix_j$, the weighted variance identity and $\sum v_i=0$. Extend by continuity. Thus a step costs at most four times the expected drop of $A$.

### Limits and grouping

Whole-path revelation with probability $1-C$ costs $(1-1/m)(1-C)$, the straight segment between the extremes. Strict convexity of $1/j$ at the knots makes it more expensive throughout $0<C<1$ for $m>2$. At $m=2$ two pointers cost twice the single share in 59A. At $C=0$ every pair has zero positive product almost surely, forcing a single occupied path. At $C=1$ all reports leave the shares unchanged.

For $m=3$, $C=1/2$, a singleton red share is $1/2$ with probability $2/3$, otherwise zero. Its implied grouped visibility ratio $E\sqrt{X_1(1-X_1)}/\sqrt{p_1(1-p_1)}$ is $1/\sqrt2$ while the actual fine pair ratio is $1/2$. This is the contrast one would infer from treating the grouped amount as a single pure amplitude. Simply adding intensities does not produce that amplitude. The missing internal direction is precisely the issue in [34Y](../RayGeometry/jumps-proof.md).

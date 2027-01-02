# Support functions of qubit analyzers and the four-site reduction

[Reader](shadowmedian.md) · [Checks](shadowmedian-check.md) · [Literature and protocol](shadowmedian-protocol.md)

### Exact all-output criterion

Let $a_i\ge0$, $\sum a_i=1$. A quantum analyzer on one qubit has effects $a_i I+b_i\cdot\sigma$ with $\sum b_i=0$ and $\|b_i\|\le a_i$. Visibility $v$ multiplies every $b_i$ by $v$, leaving weights unchanged. For a test tuple $z=(z_i)$ define

$$
Q(a,z)=\min_{q\in\mathbb R^3}\sum_i a_i\|z_i-q\|,\qquad
C(a,z)=2E_u\min_{t\in\mathbb R}\sum_i a_i|z_i\cdot u-t|,
$$

where $u$ is uniform on the unit sphere. Then

1. The maximal quantum score $\sum_i z_i\cdot b_i$ at fixed weights equals $Q$.
2. The maximal score among analyzers with rates affine in the input and obtainable from the [57H cosine record](spherepair-proof.md) equals $C$.
3. A particular affine analyzer is obtainable exactly when $\sum_i z_i\cdot b_i\le C(a,z)$ for **every** test tuple. Different analyzers can use different stochastic readers of the same point.

For 1 subtract any common $q$ from all $z_i$ and apply the length bound. At a minimizing $q$ take $b_i=a_i(z_i-q)/\|z_i-q\|$ off the center. For sites at the center choose vectors of norm at most their weights completing the sum to zero. This is possible by the subgradient condition for the minimum of a sum of norms. The same argument on the line gives the scalar support maximum at any weighted median.

For 2 write the reader probabilities as $f_i(u)$ with sum one. Affine rates imply

$$
a_i=2E|x\cdot u|f_i(u),\qquad b_i=2E u f_i(u)
$$

for all unit inputs $x$, by comparing antipodes. The even part of $f_i$ equals $a_i$ almost everywhere. Indeed the cosine transform of the even difference from that constant vanishes, so the corresponding signed measure on projective space is zero by [Theorem 2.26](shadowmedian-protocol.md). This uses the exact full input table. A finite grid alone cannot enforce it.

Thus write $f_i=a_i+g_i$ with $g_i$ odd, $|g_i|\le a_i$ and $\sum g_i=0$. Conversely these conditions suffice. Maximize the score pointwise in $u$ over the symmetric polytope of $g$. The scalar result with inputs $z_i\cdot u$ gives the asserted median cost. A measurable odd maximizer exists by averaging the finitely many maximizing vertices at each direction. For 3 the feasible set of functions is weak-star compact in the bounded product of $L^\infty$ balls, since positivity, the sum and oddness are weak-star closed. The moments form a compact convex set in finite dimensions. Separation by linear functionals is exact.

### Why only four sites matter

The uniform visibility for every finite analyzer is the infimum of $C/Q$ over $Q>0$. One always has $C\le Q$ by projecting a common center. For a fixed tuple choose a spatial minimizer $q$ and vectors $x_i$ with $\|x_i\|\le1$, equal to the outward unit directions at noncentral sites, such that $\sum a_i x_i=0$. Zero weights can be dropped. Decompose $a$ into extreme points of the polytope of probability vectors $p$ obeying $\sum p_i x_i=0$. At most four entries of each extreme point are positive, since five columns $(1,x_i)$ are linearly dependent. At all such $p$, $q$ still minimizes, so $Q$ is linear on this polytope. The shadow cost $C$ is concave in weights as an average of minima of linear functions. A common lower bound for all sets of four or fewer sites therefore holds for arbitrary finite sets. For planar sites choose the subgradients in the plane and only three sites remain.

### Guaranteed visibility

Mixtures of binary projective tests are possible on the globe. Allocate nonnegative edge weights $w_{ij}$ with $\sum_{j\ne i}w_{ij}\le a_i$ at each site. Choose edge $ij$ with probability $2w_{ij}$ and measure along $z_i-z_j$. Use leftovers for constant answers. The best score of this form is $\max\sum w_{ij}\|z_i-z_j\|$. Its linear programming dual is $\min\sum a_i R_i$ over $R_i\ge0$ with $R_i+R_j\ge\|z_i-z_j\|$.

In dimension $D$ these pairwise intersecting balls have a common point after dilation by $1/\gamma_D$ with $\gamma_D=\sqrt{(D+1)/(2D)}$. To see this, a zero radius already gives a common point. Otherwise minimize $\max_i\|z_i-q\|/R_i$ at factor $\lambda$. The nonzero active directions contain zero in their convex hull by the subgradient condition. Choose at most $D+1$ active directions still containing zero. Some pair has dot product at most $-1/D$, since squaring a convex combination equal to zero with weights $p_i$ uses $\sum p_i^2\ge1/(D+1)$. For this pair

$$
R_i+R_j\ge \|z_i-z_j\|\ge\lambda\sqrt{R_i^2+R_j^2+2R_i R_j/D}
\ge\lambda\gamma_D(R_i+R_j).
$$

The coincident configuration is trivial. Hence $C\ge\gamma_D Q$ via the dual. This proves the lower value $\sqrt{2/3}$ in space. In a plane it gives $\sqrt3/2$, sharp at the [trine](sixtrine-proof.md). The remaining universal inequality in three dimensions is unresolved here.

### A formula for the search

For four sites with $a_i\le1/2$ and nondegenerate faces, let $\theta_{ij}$ be the angle between the projections of $z_k-z_i$ and $z_l-z_i$ perpendicular to edge $ij$, for remaining labels $k,l$. Then

$$
C=\sum_{i<j}\|z_i-z_j\|\left[(a_i+a_j-1/2)_+(1-\theta_{ij}/\pi)
+\min(a_i,a_j,1/2-a_k,1/2-a_l)\theta_{ij}/\pi\right].
$$

Here is a derivation to make the numerical reduction checkable. On cells of fixed projection order the minimized absolute cost $h(u)$ is linear in $u$, so the spherical Laplacian there is $-2h$. Integrate over cells and use the divergence theorem. Along the great circle where $i,j$ swap order, the sum of inward normal slopes is the slope jump, equal to edge length times the change in the coefficient of label $i$. With mass $A$ below the crossing pair, the magnitude of that change is

$$
2\max(0,\min(a_i,a_j,1/2-A,A+a_i+a_j-1/2)).
$$

This follows by allocating the first half of the ordered mass negative sign and the second half positive sign. When the other two lie on the same side, $A$ is zero or $a_k+a_l$. Otherwise $A$ is $a_k$ or $a_l$. The latter event occupies fraction $\theta_{ij}/\pi$ of the great circle. Since $C=2\int h\,d\Omega/(4\pi)$, the circle length $2\pi$ gives the formula. Limits apply at degeneracy by continuity of the original integral. A weight at least one half makes that site a common median in every projection, giving equality $C=Q$.

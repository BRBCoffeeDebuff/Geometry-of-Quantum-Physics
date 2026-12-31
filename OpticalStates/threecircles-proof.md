# Three-output equivalence and a finite separating score

[Reader](threecircles.md) · [Checks](threecircles-check.md) · [Literature and protocol](threecircles-protocol.md)

Let $E_i=a_i I+b_i\cdot\sigma$, $i=1,2,3$, with $\sum a_i=1$, $\sum b_i=0$, $\|b_i\|\le a_i$. For pure Bloch direction $x$, the target rate is $a_i+x\cdot b_i$. We compare a randomized reader of the [cosine record](spherepair-proof.md) with a random binary projective measurement followed by classical processing. The reader may depend arbitrarily on the whole target. No relation between responses in different contexts is imposed.

If $a_1\ge1/2$, any valid such measurement works. With probability $2a_j$ for $j=2,3$, ask a binary question with probability $(1+x\cdot b_j/a_j)/2$ of returning $j$, else return 1. Skip any zero branch and give the remaining weight to always returning 1. A binary effect is a randomized projective readout. Permute labels if needed.

### The disk rule

Now take $a_i\le1/2$. Put $r_{ij}=1/2-a_k$ for the remaining label $k$. Take the three closed balls

$$
B(0,r_{12}),\quad B(b_1,r_{13}),\quad B(-b_2,r_{23}).
$$

A projection onto the plane of the centers can only reduce each distance, so disks suffice, including in degenerate cases. The following are equivalent.

1. A common cosine record with one stochastic three-label response gives the target at every pure input.
2. The disks have a common point $h$.
3. A mixture of projective binary tests with classical processing gives the target.

For 2 to 3 set $f_{12}=h$, $f_{13}=b_1-h$, $f_{23}=b_2+h$, $f_{ji}=-f_{ij}$. Then $\sum_{j\ne i} f_{ij}=b_i$, $\|f_{ij}\|\le r_{ij}$. Select pair $ij$ with probability $2r_{ij}$, skipping zero weights. Report $i$ with probability $(1+x\cdot f_{ij}/r_{ij})/2$ and otherwise $j$. Weights sum to one, and $\sum_{j\ne i}r_{ij}=a_i$. Conversely 3 implies 1 by using the hemisphere response for each projective test.

### Necessity with at most six inputs

Use any three auxiliary vectors $z_i$. Write $\ell_{ij}=\|z_i-z_j\|$, $L=\sum_{i<j}\ell_{ij}>0$. Choose ordered pair $ij$ with probability $\ell_{ij}/(2L)$ and input $x_{ij}=(z_i-z_j)/\ell_{ij}$. Omit zero lengths. As in [57I](sixtrine-proof.md), give +1 for the remaining label $k$, −1 for $j$, zero for $i$. Each length cancels the normalization in the cosine density. Write $H\ge B\ge D$ for the sorted values $z_i\cdot u$ at the stored point $u$. The pointwise maximum is $4(B-D)/(2L)$ relative to uniform sphere probability. Reflection and the sum of three pair differences give

$$
E(B-D)=\tfrac14\sum_{i<j}E|(z_i-z_j)\cdot u|=L/8 .
$$

Thus every cosine reader has mean at most $1/4$. On the quantum table direct averaging gives

$$
S=\frac14+\frac{3}{2L}\left(\sum_i z_i\cdot b_i-\sum_{i<j}r_{ij}\ell_{ij}\right).
$$

Indeed the constant terms from the two orders give $(3a_k-1)\ell_{ij}$ before dividing by $2L$. The slope terms sum to $\sum_{i<j}(z_i-z_j)\cdot(b_i-b_j)=3\sum_i z_i\cdot b_i$.

The triples $b'_i=\sum_{j\ne i}f_{ij}$ from antisymmetric vectors $\|f_{ij}\|\le r_{ij}$ form a compact convex set. Its support in direction $(z_i)$ is exactly $\sum r_{ij}\ell_{ij}$ by independent maximization on each ball. If the target is outside it, separation gives an $S>1/4$, contradicting 1. For example take the displacement from a nearest feasible triple to the target as the separating direction. If inside, $h=f_{12}$ is a common point. This proves 1 to 2. Neither the direction space nor the physical apparatus needs to perform this optimization.

### Explicit uneven target

Take $a_1=a_2=A=1/(2+\sqrt2)$, $a_3=\sqrt2 A$ and $b_1=v A e_1,b_2=v A e_2,b_3=-b_1-b_2$ for perpendicular unit vectors. The first disk has radius $r=1/2-a_3$ and both others radius $R=1/2-A$. Reflection and convexity permit $h=(t,-t)$ with $|t|\le r/\sqrt2$. The other two constraints coincide and require $(v A-t)^2+t^2\le R^2$. The maximal $v$ is

$$
\frac{r/\sqrt2+\sqrt{R^2-r^2/2}}{A}=0.8832035059\ldots
$$

since $t+\sqrt{R^2-t^2}$ increases up to $R/\sqrt2$. At unit visibility all three pairs of disks touch externally at different points. A stochastic rule using the entire sphere cannot restore the missing common intersection.

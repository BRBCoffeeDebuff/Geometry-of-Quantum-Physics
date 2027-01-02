# Minimum dimension and a sharp near-certainty gap

[Reader](leastpairs.md) · [Checks](leastpairs-check.md) · [Literature and protocol](leastpairs-protocol.md)

## Real quadratic model

Let unit inputs fill $\mathbb R^d$. One reading consists of $m\ge2$ nonnegative powers $x^\top E_i x$ summing to one on every input, with $E_i$ symmetric. Equivalently $E_i\ge0$ and $\sum E_i=I$. Other readings can be arbitrary symmetric quadratic forms. Require for every unit $x$ a unit $y\ne\pm x$ matching **all** readings. Write $\lambda_i=\|E_i\|_{\rm op}$ for the largest possible power in port $i$.

Each $\lambda_i$ has multiplicity at least two, or its unique maximizing line would violate the partner premise. If $\lambda_i=1$, that eigenspace lies in every other kernel by positivity of all other effects. The respective unit eigenspaces for different ports are therefore orthogonal. If every $\lambda_i=1$, then $d\ge2m$. At $d=2m$ all the spaces are two-planes and fill the entire space, so $E_i$ are their projectors. [55W](onepartner-proof.md) now gives a commuting orthogonal complex structure for the **whole** measurement family, unique up to sign if connected. The minimum is achieved by ordinary complex coordinates viewed as real pairs and any family of Hermitian effects containing the coordinate readings. A common rotation supplies the partner.

This minimizes dimension over models satisfying only the named requirements. A particular collection of empirical data can require more dimensions. There is no reason to delete coordinates solely because a different apparatus works without them.

## Less than one unit of aggregate loss forces the same dimension bound

Put $S=\sum_i(1-\lambda_i)$. Then

$$
d<2m\quad\Longrightarrow\quad S\ge1,\qquad
\min_i\lambda_i\le1-\tfrac1m.
$$

Choose real isometries $V_i:\mathbb R^2\to\mathbb R^d$ into the top eigenspaces. Let $W$ concatenate the columns of $\sqrt{\lambda_i}V_i$. Since $WW^\top\le I$, the matrix $D=I-W^\top W$ is positive with diagonal blocks $(1-\lambda_i)I_2$. The block Cauchy–Schwarz inequality follows by writing $D$ as a Gram matrix. For any block vector $v$,

$$
v^\top Dv\le\left(\sum_i\sqrt{1-\lambda_i}\,\|v_i\|\right)^2
\le S\|v\|^2 .
$$

If $d<2m$, $W$ has a kernel and $D$ has an eigenvalue one. This improves the trace count by a factor of two when only one coordinate is missing.

### Attainment

Use the complex subspace of $\mathbb C^m$ on which the sum of the coordinates vanishes. On this real $2m-2$ dimensional subspace read $|z_i|^2$. Global phase supplies the partner. Each coordinate functional has squared norm $1-1/m$ by projection onto the subspace, so all limits are attained. To reach $d=2m-1$ include one real scalar $t$ and add $t^2/m$ to every reading. Any nonzero $z$ can rotate while $t$ stays fixed. For a pure scalar input the unit vector of equally spaced roots of unity divided by $\sqrt m$ has the same readings. This verifies even the exceptional input. The example needs no additional readings.

### Near projections at $d=2m$

When $S<1$, the square $W$ has singular values between $\sqrt{1-S}$ and one. Its orthogonal polar factor $O$ obeys $\|W-O\|_{\rm op}\le1-\sqrt{1-S}$. Write $O_i,W_i$ for their two-column blocks and $P_i=O_i O_i^\top$. The residual $E_i-W_iW_i^\top$ is positive and bounded by $I-WW^\top\le SI$. The difference of the two block products costs at most $2\|W-O\|_{\rm op}$, hence

$$
\max_i\|E_i-P_i\|_{\rm op}\le S+2(1-\sqrt{1-S}).
$$

Cap this at one when vacuous. This only supplies a nearby **projective power measurement**. Arbitrary further readings need not commute with a new phase convention just because those powers are close. Exact use of 55W with these replacement projections would require a partner for the enlarged list.

## Failed assumptions

With $d=2m+1$ give the first outcome a three-dimensional subspace and each other outcome a two-dimensional one. The projection powers alone always admit a partner by choosing a perpendicular vector of the same norm separately in each occupied space. No commuting quarter-turn exists on the odd-dimensional space. If we dispense with the partner requirement completely, $d=m$ suffices with powers $x_i^2$. Thus rank two arises from attainability, universal ambiguity and dimension economy together. This argument is distinct from [Goyal's assumed pairs of unobserved events](leastpairs-protocol.md).

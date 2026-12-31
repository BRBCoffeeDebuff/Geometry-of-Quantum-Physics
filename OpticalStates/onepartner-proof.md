# Pointwise ambiguity, spectral degeneracy and an orthogonal complex structure

[Reader](onepartner.md) · [Checks](onepartner-check.md) · [Literature and protocol](onepartner-protocol.md)

## Equivalence for rank-two path powers

Let $V=\bigoplus_{i=1}^m E_i$ be Euclidean with each $E_i$ a real plane, and let $\mathcal S$ be a real linear space of symmetric matrices containing all orthogonal path projectors $P_i$. For example take the span of the measured powers, including the individual path totals. Negative coefficients in postprocessing are allowed. All unit vectors are admissible. The following are equivalent.

1. For **every** unit $x$ there exists a unit $y\ne\pm x$ with $y^\top Qy=x^\top Qx$ for every $Q\in\mathcal S$.
2. No $Q\in\mathcal S$ has a simple largest eigenvalue.
3. There exists an orthogonal $J$, $J^2=-I$, commuting with every $Q\in\mathcal S$.

In fact every eigenvalue of every $Q$ then has even real multiplicity. If the graph of nonzero couplings is connected, $J$ is unique up to overall sign. The ingredients are elementary spectral theory and the [block sign criterion](invisibleturn-proof.md). The span hypothesis is essential. This is not an inference from arbitrary repeated Hermitian pencils.

A simple largest eigenvalue identifies a unit maximizer up to sign, proving 1 implies 2. If 3 holds, every $x$ lies on the indistinguishable circle $x\cos t+Jx\sin t$, so 3 implies 1. Each eigenspace is then $J$-invariant, hence even-dimensional. It remains to show 2 implies 3.

## Localizing a simple maximum

Condition 2 also holds after compression to any sum of paths. Indeed, write $P$ for the projection onto the chosen paths. If the compression of $Q$ has two largest eigenvalues $a>b$, subtract $M(I-P)$ from $Q$, an allowed linear combination. The largest eigenvalue is at least $a$. On the orthogonal complement of the compressed top vector, write a unit vector as $v+w$ with $v$ inside and $w$ outside the chosen paths. Its expectation is at most

$$
b+2\|Q\|\|w\|-(M+b-\|Q\|)\|w\|^2
\le b+\frac{\|Q\|^2}{M+b-\|Q\|}.
$$

For sufficiently large $M$ the last number is below $a$. The min-max principle gives a simple top eigenvalue on the original space, a contradiction.

## One path, two paths, then a loop

On one path the compression of every reading must be scalar. On two paths subtract the scalar diagonal blocks using the $P_i$. The remaining symmetric matrix has off-diagonal blocks $B,B^\top$ and eigenvalues the two singular values of $B$ and their negatives. Thus each nonzero $B$ must be a positive multiple of an orthogonal matrix.

For a given pair **all** its nonzero blocks must have the same determinant sign. Otherwise normalize two with opposite signs and add them. Up to orthogonal multiplication their sum is $I$ plus a reflection of a real plane, of rank one, which violates the previous step. This uses linear combinations of the readings, without requiring independent control of each block.

Label each edge with that fixed sign. Suppose there is a cycle with negative product. Choose a shortest such cycle. It has no chord since a chord splits it into two shorter cycles whose products multiply to the original sign. Choose one $Q$ nonzero on every cycle edge. This is possible because the forbidden choices form a finite union of proper linear subspaces. Compress to the cycle, writing the oriented blocks as $w_{ij}O_{ij}$ with $w_{ij}>0$, $O_{ij}$ orthogonal from $E_j$ to $E_i$. There are no other edges within this compression. Adjust the scalar diagonals with path powers to get the quadratic form

$$
-\sum_{\{i,j\}\ {\rm on\ cycle}} w_{ij}\|x_i-O_{ij}x_j\|^2 .
$$

The off-diagonal terms agree with those of the compression by symmetry. The maximum zero requires equality along every link. Transport around the cycle has determinant $-1$ on the starting plane, hence is a reflection with a one-dimensional fixed space. A starting vector in this space uniquely determines every other component. Thus the maximum is simple, contradicting the localization step.

All cycles are balanced. Propagate signs $s_i$ from a root in each component so that $s_i s_j=\det O_{ij}$. With $L$ a local quarter-turn, $J=\bigoplus_i s_i L$ commutes with all the readings. Conversely any commuting orthogonal complex structure commutes with every $P_i$ and hence has this form. Only the component reversals remain. This completes the proof.

## A trap in replacing every input by almost every input

Take $m\ge3$ paths on a cycle, measuring $\|x_i\|^2$ and $\|x_i+O_{ij}x_j\|^2/2$ with all transports the identity except a reflection $\operatorname{diag}(1,-1)$ on the closing edge. For positive local lengths the powers determine cosines of $m-1$ successive angle differences and the closing angle sum. Away from extrema, each of these $m$ angles is determined up to two distinct signs. For each choice, propagation determines the last angle from the first and the last constraint determines twice the first angle modulo $2\pi$. Exactly two lifts result and they are overall negatives. This gives $2^m$ different real lines for generic input. All edge cosines $+1$ instead leave one line. The device violates 3 despite having many partners almost everywhere.

For the **mean** link power the two coordinate sectors are ordinary and antiperiodic rings. Their eigenvalues are

$$
(1+\cos(2\pi j/m))/m,\qquad
(1+\cos((2j+1)\pi/m))/m,\quad 0\le j<m.
$$

This follows by inserting geometric sequences with multiplier whose $m$th power is $+1$ or $-1$. The gap is $(1-\cos(\pi/m))/m$. For a maximizing unit vector $v$, the drop at $y$ is at least this gap times $1-(v^\top y)^2$. Partners extremely close to $v$ are difficult to separate. Under the theorem a genuine ambiguity for every input would imply an **orthogonal** partner as well.

## What if the paths have another size?

In six real dimensions take just the two powers of a $3+3$ orthogonal split. Every vector has an orthogonal partner, rotating its two components separately in their three-dimensional spaces. No common commuting $J$ exists because it would preserve each odd-dimensional summand. A projection onto all of $\mathbb R^6$ alone is too little information to distinguish this split. The rank-two decomposition is a genuine constraint. The theorem gives a compatible representation of the measured effects, without asserting that all other real measurements or all transformations respect that representation.

# Volume and entrywise error at one cut

[Reader](localvolume.md) · [Checks](localvolume-check.md) · [Literature and protocol](localvolume-protocol.md)

For each row choose the indicated initial tick and first interior tick. For each column choose the second interior tick and final tick. All intervening ticks are zero. Use [54B's apparatus](tworeadings-proof.md) and reference. These are direct preparations and readers at the boundary between the two edited stations.

| Prefix and suffix | (0,5) | (1,11) | (1,2) |
|---|---:|---:|---:|
| (0,0) | −0.965926 | +0.965926 | −0.258819 |
| (4,0) | +0.258819 | −0.707107 | −0.707107 |
| (6,1) | +0.965926 | +0.965926 | +0.258819 |
| (9,1) | −0.258819 | −0.258819 | +0.965926 |

These are **predictions for the counterexample**. For initial tick $u$ and edit $a$, set $(x,y)=z((u+a)\delta)$ and store $x$ in $p$ if $a=0$, otherwise in $q$, with the unused coordinate zero. For the reader indexed by $(b,v)$ let $(c,s)=z(\phi-(b+v)\delta)$. The table $T$ has entries $c(p\pm q)+sy$, with minus for $b\ne0$. The ordinary wave always uses plus.

## The dimension inequalities

Let $A=[T,\mathbf1]$ and $D=|\det A|$. It is six times the volume spanned by the rows, and eight times the [probability-normalized witness](localvolume-protocol.md) in absolute value. Any affine two-coordinate state model factors $A$ through a matrix with three columns, so $D=0$. Such a factorization must describe the unconditional readings. Randomly switching both the preparations and the readers using a common outside coin can invalidate this rank bound.

Suppose instead that $T_{ij}=x_i\cdot b_j+a_j$, with both vectors of norm at most one in the same Euclidean space. This includes any full unit ball with bounded affine effects, in particular a qubit. Common randomness independent of the settings still allows this factorization by stacking copies of each vector with weights equal to square roots of the mixture probabilities. Offsets simply average.

Let $H$ have three orthonormal rows spanning the space perpendicular to $\mathbf1\in\mathbb R^4$. Rotate the four rows so the last direction is $\mathbf1/2$. Then $D=2|\det(HXB)|$ where $X$ has rows $x_i$ and $B$ columns $b_j$. Hadamard bounds this by twice the product of the three row lengths of $HX$ because the three columns of $B$ have norm at most one. For detail, project the columns onto the row span of $HX$ and take determinants in orthonormal coordinates there. Lower rank gives zero. The squared row lengths sum to at most four. Therefore

$$
D\le 2(4/3)^{3/2}=\frac{16}{3\sqrt3}.
$$

A regular tetrahedron of unit vectors and orthogonal readers attain the bound. A nonzero volume alone does not exclude a qubit.

## How much error matters?

For nonsingular $A$, the least common absolute entry error making the augmented matrix singular, keeping its last column fixed, is

$$
r=\left(\max_{s\in\{\pm1\}^4}\|(A^{-1}s)_{1:3}\|_1\right)^{-1}.
$$

Indeed a null vector $w$ after a perturbation of size $e$ would require $\|Aw\|_\infty\le e\|w_{1:3}\|_1$. Maximizing the latter norm for $\|Aw\|_\infty\le1$ reduces to cube corners by convexity. Conversely for a maximizing $s$ take $w=A^{-1}s$ and change each row's first three entries by $-rs_i\operatorname{sign}(w_{1:3})$. This gives singularity. The formula permits entries outside physical bounds, hence is conservative when used to rule out a plane.

For the round bound, compute the smallest absolute determinant in a box of independent signed-mean errors. The determinant is affine in each entry separately. Its minimum and maximum occur at corners. The continuous image of the box is an interval, hence the least magnitude is zero if the two extremes bracket zero and the smaller magnitude otherwise. The same calculation applies to a simultaneous confidence box. Here the thresholds for losing the plane and ball exclusions respectively are about 0.46294 and 0.12222. The second is a threshold of this witness, not a distance to the set of all ball models.

# From four binary readings to a complete two-mode law

[Reader](wholeframe.md) · [Checks](wholeframe-check.md) · [Screen and protocol](wholeframe-protocol.md)

## 1. Claim and scope

Let $P$ be the projection onto a two-dimensional complex space $S$ in $\mathbb C^n$, **$n\ge5$**. Every orthonormal basis is available. Readings on its rays are nonnegative and sum to two almost surely. The unit is half of a fixed total. Empty rays in $S^\perp$ give zero. The joint distribution on any list of mutually orthogonal rays must be independent of the rest of the basis. We assume neither steady full modes nor a point-particle description.

Choose four orthonormal outputs $v_i$ of weight $p_i=\|Pv_i\|^2=1/2$. The unit $a_i=\sqrt2Pv_i$ have Bloch vectors $n_i$ at the vertices of a regular tetrahedron, so $|a_i^\dagger a_j|^2=1/3$ for $i\ne j$. Complete the basis with empty modes. Assume only that each of the four readings is binary in this setting.

Then **every basis** has just two different outputs reading one and the rest zero. For $v\ne w$ in that basis,

$$
\Pr(X_v=X_w=1)=p_v p_w-|v^\dagger P w|^2.
$$

In particular all six initial pairs have probability $1/6$. No measured pair rate entered the premise. Existence follows from the usual projection determinant construction. Section 5 treats inexact scores. The theorem concerns probability laws on settings. It imposes no joint values across incompatible settings.

## 2. An extra blank tests a split

Mix $v_i$ with a spare, orthogonal empty ray $e$, using $u=(v_i+e)/\sqrt2$ and $w=(v_i-e)/\sqrt2$. Keep the other three outputs fixed. In this new basis the sum $Y=X_u+X_w$ has the old $X_i$ law by conservation and the unchanged joint law of the others. It is binary. We show that the two parts cannot both be positive.

Fix a remaining index $j$ and let $k,l$ be the others. On the orthogonal complement of $v_j,u$ define
$$
F(x)=E[X_{v_j}X_u X_x].
$$

Its frame sum is $E[X_{v_j}X_u(2-X_{v_j}-X_u)]$ by conservation and consistency. The complement has dimension at least three. By [Gleason's theorem](onecalibration-protocol.md) this is a positive Hermitian form. It annihilates the empty rays in that complement. Also $F(v_k)=F(v_l)=0$. Whenever both original binary readings $j,k$ are positive, their sum consumes everything.

Since $a_k,a_l$ span the full plane, $w$ is a linear combination of $v_k,v_l$ plus an empty vector, all in that complement. Positivity therefore implies $F(w)=0$. Sum over the three choices of $j$. We get $E[X_u X_w(2-Y)]=0$. Since $Y\le1$, the product vanishes. Thus this further division gives binary readings too.

This is the extra physical use of the blank. Merely appending a recorded zero supplies no new observable or available rotation.

## 3. Back to the full rays

Use the [57Z bilinear extension](noiseshape-proof.md) for raw products by adding the product of the means. For two distinct outputs with the same full direction $a$ the raw product expectation equals the product of their weights times a nonnegative number $K(a)$, independent of the weights and blank components. In the split above $r_i=E[X_u X_w]=K(a_i)/16$. In the original basis, $X_i=X_{v_i}$ has second moment

$$
E X_i^2=\tfrac12 E X_{a_i}^2-\tfrac14K(a_i).
$$

Indeed the two parts of a balanced division of $a_i$ have equal second moments by 57Z and their sum has its original law. Equivalently use $K(a)=E X_a^2-c(n)$ from that note. Hence

$$
E X_{a_i}^2=2E X_i^2+8r_i .
$$

At exact calibration $r_i=0$ and $E X_i^2=E X_i=M_i/2$, where $M_i=E X_{a_i}$. Thus $E X_{a_i}^2=M_i$ and $M_i^2\le M_i$. Each $M_i\le1$, and $\sum_i M_i=4$. Consequently each is one with zero variance.

The aligned mean and variance have forms $1+s\cdot n$ and $n^TQn$ with $Q\ge0$ by 57Z. The four directions span three-space, so $s=0$ and $Q=0$. Every full reading is now exactly one. [57U §3](onecalibration-proof.md) gives the conclusion from any of the mixed binary rays. Directly, $c(n)$ is affine and equal to one at all four vertices, so $K(a)=0$ for all $a$. Every split of a full mode then divides one into nonnegative parts with zero product. The binary pair formula follows from 57Z with $Q=0$, $c=1$.

This proof of exact certification also works for a distorted tetrahedron with weights one half, any two projected rays independent and Bloch vectors spanning three-space. Regularity enters the constants below. For five nonempty outputs, the poles-and-trine construction of 57Z instead needs the specified pair moments for moment reconstruction. Matching the ideal first and second moments there forces the same full law because full variance is zero and mixed means equal their second moments with an upper bound one.

## 4. The dimension issue

The calibration itself needs only four lit outputs. The proof needs a fifth accessible mode. In dimension four there is no unused orthogonal blank for this split, and the complement of two fixed rays has dimension two. Neither step has been justified there. The fractional histogram example from 57Z fails the new binary premise. It is no counterexample to the dimension-four statement. A four-mode model assumed to extend consistently to a fifth empty mode falls under the theorem, but such an extension is additional input.

The ordinary two-qubit calculation is shorter. For tetrahedral qubit projectors $A_i$, [Hou et al., Eq. 1](wholeframe-protocol.md) give $\sum_i A_i^{\otimes2}=(4/3)P_{\rm sym}$. Applying the effects $A_i/2$ to each member, the total probability of two arrivals in the same output is $\operatorname{tr}(\rho P_{\rm sym})/3$. If zero, positivity confines the state to the one-dimensional antisymmetric space. This uses two quantum systems and their probability rule. The operational proof trades those inputs for exact conservation, darkness, all settings and joint consistency.

## 5. A bound without rounding

For arbitrary nonnegative readings of total two in the regular setting let

$$
\eta=E\sum_i X_i(X_i-1)^2,\qquad
R=E\sum_{i<j<k}X_i X_j X_k,\qquad
H=E\sum_i X_i^2(X_i-1)_+,\qquad
D=2\eta+18R+2H.
$$

Here $D$ is a new calibration score, distinct from the split covariance score of 57Y. We prove

$$
\sum_i E(X_{a_i}-1)^2\le D,\qquad
\sup_{a\in S}E(X_a-1)^2\le 3D/4,\qquad
E\,\operatorname{dist}(X_v,\{0,1\})^2\le 8D/3
$$

for all full unit $a$ and any output $v$ in any basis.

In §2 write $Pw=\alpha Pv_k+\beta Pv_l$. Cramer's rule gives $|\alpha|=|\beta|=1/\sqrt2$ because determinants of each pair of full unit vectors have equal absolute value. The seminorm triangle inequality for $F$ gives $F(w)\le F(v_k)+F(v_l)$. Sum over $j$, repeat with $u,w$ interchanged and average. Each unordered pair among the remaining three indices occurs twice before averaging. The sum $Y$ has the same joint law with those indices as the original $X_i$, so

$$
E[X_u X_w(2-Y)]\le R_i,\qquad
R_i=E\sum_{j<k,\ j,k\ne i} X_i X_j X_k.
$$

Since $X_u X_w\le Y^2/4$, we have $r_i\le R_i+E[X_i^2(X_i-1)_+]/4$. Thus $\sum_i r_i\le3R+H/4$. Expanding the cube of the fixed total gives $\sum_i E X_i^2-2=\eta-3R$. The identity of §3 now yields

$$
\sum_i E(X_{a_i}-1)^2=2(\eta-3R)+8\sum_i r_i\le D .
$$

Put $U=Q+ss^T\ge0$. The aligned squared error is $n^T U n$. As $\sum_i n_i n_i^T=4I/3$, its maximum is at most $\operatorname{tr}U\le3D/4$.

Finally $K(n)=1+2s\cdot n+n^T U n-c(n)$ is nonnegative, with $c$ affine. Its tetrahedral average is $4\sum_i r_i$. Adding the values at $n,-n$ cancels linear terms and gives

$$
K(n)\le K(n)+K(-n)\le8\sum_i r_i+\tfrac43\operatorname{tr}U\le8\sum_i r_i+D .
$$

For any mixed output $v$ pair it with its complementary split output $v'$ so their sum $Y$ has the corresponding full law. The smaller of $X_v,X_{v'}$ has square at most their product. Consequently the squared distance to zero or one is at most $2 X_v X_{v'}+2(Y-1)^2$. Its expectation is bounded by $K(n)/2+3D/2\le4\sum_i r_i+2D\le8D/3$. Full and empty outputs satisfy the bound directly.

These statements control squared errors. Infinitesimal changes can eliminate exact atoms. No bound on total variation distance to a discrete distribution follows.

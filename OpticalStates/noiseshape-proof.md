# From orthogonal pairs to a bilinear covariance

[Reader](noiseshape.md) · [Checks](noiseshape-check.md) · [Literature and protocol](noiseshape-protocol.md)

## 1. The restricted-domain step

Adopt [57Y](unsteady-proof.md) with two full and at least two empty modes. Use all complex orthonormal bases, nonnegative readings with total $L$, exact darkness in $S^\perp$ and consistency of joint laws on common lists. No uniform small-noise assumption is needed. For output $v$ put $p_v=\|Pv\|^2$ and, when positive, $a_v=Pv/\sqrt{p_v}$ in the full plane $S$. For a full unit $a$ let $A=aa^\dagger$.

**Claim.** There is a symmetric real bilinear form $\mathcal B$ on Hermitian two-by-two matrices such that for any distinct outputs in a basis

$$
\operatorname{Cov}(X_v,X_w)=p_vp_w\mathcal B(A_v,A_w).
$$

A zero weight makes the right side zero. The arguments $A_v,A_w$ need not be orthogonal. This freedom is the part that requires proof.

For a mixed $v$, the Hermitian covariance form $H_v$ on $v^\perp$ from [57Y §2](unsteady-proof.md) annihilates $S^\perp\cap v^\perp$. The map $P:v^\perp\to S$ is onto, since the nonzero empty component of $v$ lets us correct the inner product with $v$ while keeping any full component. Its kernel is exactly the annihilated space. Therefore there is a Hermitian form $K_v$ on $S$ with

$$
w^\dagger H_v w=p_v(Pw)^\dagger K_v(Pw).
$$

Take two mixed $v_1,v_2$ with the same normalized full ray $a$ and independent empty components. For any $b$ not orthogonal to $a$, find an empty $f$ making $b+f$ perpendicular to both. The two linear constraints on $f$ are independent and require $f\ne0$. Normalize to a mixed ray $w$. Evaluating the covariance from $w$ instead gives

$$
b^\dagger K_{v_1} b=a^\dagger K_w a=b^\dagger K_{v_2} b
$$

for unit $b$. Continuity of these fixed quadratic forms covers the excluded $b$. For parallel empty components insert an intermediate ray with the same full direction and an independent blank. Hence $K_v$ depends only on $A_v$, even across different mixing ratios and phases. No continuity of the measured laws is assumed.

Every pair of full directions is realizable as the two normalized projections of orthogonal mixed rays. Use both weights $1/2$ and two unit empty components with inner product the negative of the inner product of the full components. This gives symmetry. For aligned $a\perp b$ the mixed-pair formula reduces to their actual aligned covariance by applying the identity $\operatorname{Cov}(X_v,X_b)=p_v\operatorname{Cov}(X_a,X_b)$ from 57Y and evaluating the same pair via $K_v$. Symmetry also covers one aligned and one mixed ray. The function is linear in the second projector and, by symmetry, in the first. Since rank-one projectors span Hermitian matrices, their linear relations are respected in each argument. This proves a unique bilinear extension.

This uses [Gleason's theorem](noiseshape-protocol.md) on the complementary space of a detector. The unrestricted product domain found in some earlier arguments only becomes available after the blank-mode construction.

## 2. How the globe enters

Write $A=(I+n\cdot\boldsymbol{\sigma})/2$, using the three Pauli matrices as real coordinates and a real unit vector $n$. The orthogonal full ray has coordinate $-n$. Write

$$
B(n,m)=\mathcal B(A_n,A_m)=b+h\cdot(n+m)+n^T A m,\qquad A=A^T
$$

with $A$ now a real three-by-three matrix. These ten coefficients have squared reading units. Define $Q=A-bI$, $c(n)=-2(b+h\cdot n)=c_0+g\cdot n$. For any basis, write $p_i,n_i$ for its projected weights and directions. They obey $\sum_i p_i=2$ and $\sum_i p_i n_i=0$. Conversely such a weighted list gives a physical basis when the mode space has the listed size. Take rows $\sqrt{p_i}a_i^\dagger$ and complete their two orthonormal columns to a unitary.

The mean from Gleason and the full covariance from zero row sums become

$$
m_i=p_i(\mu+s\cdot n_i),\quad \mu=L/2,\qquad
C_{ij}=p_i p_j B(n_i,n_j)+\delta_{ij}p_i c(n_i).
$$

In an aligned pair, conservation gives
$$
V(n)=-B(n,-n)=n^T Q n,\qquad Q\ge0.
$$
In a split pair along $n$, the [57Y score](unsteady-proof.md) is $D(n)=-B(n,n)=c(n)-V(n)$. Thus the extra fluctuation after subtracting $p^2 V(n)$ from the output variance is exactly $p(1-p)c(n)$. Its directional coefficient is affine on the globe and nonnegative by 57Y. These formulas are necessary conditions. Arbitrary numerical coefficients need not define valid joint laws.

Three aligned means at Cartesian axes give $s$ and hence all full means including $\mu\pm\|s\|$. The three variances give $\operatorname{tr}Q$, an upper bound on the worst variance by positivity. It is sharp for a rank-one $Q$, realized by a wave choosing two opposite globe directions. Another three along $(e_i+e_j)/\sqrt2$ give each off-diagonal entry by subtracting half the corresponding diagonal sum. The exact worst variance is $\lambda_{\max}(Q)$. This is the familiar [six-axis Stokes recipe](noiseshape-protocol.md). Here $Q$ has no prescribed trace. As a result 57Y's uniform ceiling can be supplied by finitely many population moments. Even perfect knowledge of $Q$ leaves $c$ unknown.

## 3. Two four-port settings

For four signs triples $s_i$ with product $\epsilon=\pm1$, use $p_i=1/2$ and $n_{ik}=s_{ik}u_k$ for positive $u_k$ with $\sum_k u_k^2=1$. Here $s_i$ labels sign triples independently of the mean vector $s$. From the same trial form $Z_k=\sum_i s_{ik}X_i/(2u_k)$. The sign sums give $E Z=s$. Inserting the preceding covariance, for distinct $j,k,l$,

$$
\operatorname{Var}Z_j=Q_{jj}+\frac{c_0}{2}(u_j^{-2}-1),\qquad
\operatorname{Cov}(Z_j,Z_k)=Q_{jk}+\epsilon\frac{u_l}{2u_j u_k}g_l .
$$

Indeed the bilinear contribution is $A$, and the diagonal correction uses the average of $s_{ij}s_{ik}c(n_i)$. Choose first positive parity with all squared lengths $1/3$, then negative parity with squared lengths $(1/6,1/3,1/2)$. Differences of the first-axis variances give $c_0$ because the coefficients differ. Off-diagonal differences determine each $g_l$ because the signs reverse. Either experiment then gives $Q$. A reflected regular tetrahedron alone as the second setting would miss $c_0$.

## 4. One five-port setting

Use the two poles and three equally spaced points on the equator, all $p_i=2/5$. Every four rows $F_i=p_i(1,n_i)$ are independent. Three equatorial points span the equatorial affine plane, and a plane through both poles can meet the equator only along a diameter, containing at most one trine vertex.

Let $H$ denote the symmetric four-by-four matrix of $B$. The ten distinct-pair covariances are $F_i H F_j^T$ for $i<j$. If all vanish, express $F_5$ in the basis of the other four. Every coefficient is nonzero by independence. Pairing this expansion with each of the first four forces the four remaining diagonal pairings to vanish too. Thus $H=0$ in the kernel, proving unique recovery. Means follow by the same row rank. The analogous five-port count is [already known for two-photon correlation tomography](noiseshape-protocol.md). The continuous-record premise and recovered object differ here.

## 5. Why one four-port setting cannot suffice, even with a complete histogram

Normalize to $L=2$. A classical wave coherency matrix $I+y\cdot\boldsymbol{\sigma}$ with $\|y\|\le1$ gives the vector $p_i(1+n_i\cdot y)$ in each basis. If the rows $p_i n_i$ fail to span three dimensions, a sufficiently small random $y$ taking opposite values in the null direction agrees in that setting with $y=0$ but has nonzero variance along the hidden direction.

Otherwise $y\mapsto(p_i n_i\cdot y)_i$ maps onto the three-dimensional zero-sum space. Take rank-two determinant occupations $B_i$ for $S$ and dilute them to $X_i=p_i+f(B_i-p_i)$, $0<f<1$. In the chosen basis, solve for a wave vector $y$ for each of the finitely many patterns by inverting this map on the deviations. Take $f$ small enough to keep every norm at most one. Draw those wave vectors with the pattern probabilities before the measurement choice. This matches the entire histogram at the chosen setting. Some pattern has nonzero deviations since at least one weight is mixed. The wave ensemble then fluctuates in some aligned direction whereas the diluted filled pair never does. Both laws are consistent in all settings.

For the regular tetrahedron a pure wave uniformly on the six signed axes and a diluted pair with $f=1/\sqrt3$ give the same six patterns. Every pair has probability $1/6$ by the two-by-two projection minors. Each selected output reads $(1+1/\sqrt3)/2$ and the rest $(1-1/\sqrt3)/2$. On an aligned axis the wave reads $0,1,2$ with probabilities $1/6,2/3,1/6$. The filled pair always gives one.

Conversely, waves drawn uniformly from the signed axes or from the eight cube vertices have the same zero vector mean and covariance $I/3$. Their output means and covariances agree at **every** setting. The cube has no reading exactly one along a Cartesian axis. Complete moment recovery does not generally fix an outcome law. Neither simulation nor tomography proves the all-bases consistency assumption.

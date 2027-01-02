# An exact distance after allowing all passive rotations

[Reader](pairturn.md) · [Checks](pairturn-check.md) · [Literature and protocol](pairturn-protocol.md)

Use the [protocol](pairturn-protocol.md). On the two-photon sector of any finite number of modes write the generator in angular units as a passive one-particle lift plus an arbitrary Hermitian interaction $H(t)$. Charge
$$
\ell=\int (\lambda_{\max}(H(t))-\lambda_{\min}(H(t)))\,dt/2.
$$
This dimensionless measure is unchanged by scalar additions and passive conjugation. Optimizing over free controls also permits moving any one-body terms to the free part. Passing to the interaction picture leaves the spectrum of $H$ unchanged. For any ray, its angle from the passive-only endpoint is at most $\ell$. Indeed the transverse velocity is the standard deviation of $H$, bounded by half its spectral width after subtraction of the spectral midpoint. Integrate the speed and use the shortest ray distance $\arccos|\langle a,b\rangle|$ for unit vectors.

Let $A$ be the passive endpoint subspace. It is the symmetric square of a two-dimensional one-particle plane. Let $B$ be the three specified bunched patterns, or the three complementary split patterns. Each set spans a three-dimensional subspace. Exact delivery into that set on the six phase inputs requires mapping the whole input subspace there because the phase columns span it. This is also necessary to attain the unrestricted correct-pattern optimum. Any leftover probability could be assigned a uniform report, improving success by half the leftover, contrary to [51Z](sixclock-proof.md). Thus $\ell$ must exceed or equal the largest principal angle between $A$ and $B$. For orthonormal column matrices for the planes, its cosine is the least singular value of $B^\dagger A$ by minimization over input superpositions.

### Passive reach in three designated modes

Additional empty modes do not improve the lower bound. Compress the one-particle plane projection to the three designated modes. It becomes a positive contraction of rank at most two, dominated by some plane projection $P$ in those modes. Its tensor square is dominated by $P\otimes P$ (expand the difference as a sum of positive tensor products). Restrict to the symmetric subspace and then to the target. The minimum eigenvalue of the compressed projection can only increase under this replacement. Its square root is the cosine in question.

Write $P=I-n n^\dagger$ with $|n_i|^2=t_i$, $\sum_i t_i=1$. On bunched patterns the compression of the symmetric-square projection has, up to diagonal phases, matrix
$$
G=\mathrm{diag}(1-2t_i)+t t^T .
$$
Its entries are the squares of the entries of $P$ after removing phases. Its largest eigenvalue is at least $2/3$ by testing the normalized all-ones vector. Its least eigenvalue is at most $1/3$. To verify this, order $t_1\ge t_2\ge t_3$. For $t_3<1/9$ the first diagonal is at most $(5/9)^2$. Otherwise the normalized difference of the first two basis vectors has quotient
$$
t_3+(t_1-t_2)^2/2\le t_3+(1-3t_3)^2/2\le1/3,
$$
using convexity on $[1/9,1/3]$. For the split patterns the three eigenvalues are those of $I-G$ as a multiset. Indeed on $A$ the two compressed complementary projections sum to identity and the two square overlap matrices have the same singular values as their adjoints. Thus either target has squared minimum overlap at most $1/3$. At $t_i=1/3$ the bunched spectrum is $(1/3,1/3,2/3)$ and the split spectrum is complementary.

### Aligning the actual labels

Let $\omega_j=\exp(-2\pi\mathrm{i}j/3)$ for $j=0,1,2$. Choose passive columns $x_j=1/\sqrt3$, $y_j=\omega_j/\sqrt3$ for bunching, or $y_j=-\omega_j/\sqrt3$ for splitting. Let $A$ now denote the lifted column isometry, $B$ the desired output isometry with rows $(1,\omega_j,\omega_j^2)/\sqrt3$ on the corresponding patterns, zero elsewhere. The split pattern labeled $j$ omits mode $j$. Directly from the [two-photon amplitudes](pairmixer-proof.md),
$$
A^\dagger B=\begin{cases}
\mathrm{diag}(1,\sqrt2,1)/\sqrt3 &\text{whole},\\
\mathrm{diag}(\sqrt2,1,\sqrt2)/\sqrt3 &\text{split}.
\end{cases}
$$
The reversed setting uses a free phase on the second input. If the diagonal entries are $\cos\alpha_j$, set $n'_j=(B_j-A_j\cos\alpha_j)/\sin\alpha_j$ for columns $j$. These are orthonormal and orthogonal to all columns of $A$. For unit duration take
$$
H=\mathrm{i}\sum_j\alpha_j\bigl(|n'_j\rangle\langle A_j|-|A_j\rangle\langle n'_j|\bigr).
$$
This rotates the three planes simultaneously from $A$ to $B$, with eigenvalues $\pm\alpha_j$. Its cost is $\alpha_*=\arccos(1/\sqrt3)$ in either case. This proves optimality for the actual phase readout.

### Earlier stops

For cost $0\le\ell\le\alpha_*$ even without a label requirement, the largest possible **minimum** target probability over all normalized inputs in the three-dimensional subspace is $\cos^2(\alpha_*-\ell)$. Choose a worst passive input and use the triangle inequality for distance to the target. The proportional rotations above attain the bound. This is a worst-input statement, distinct from the mean over six phases. A third outcome with an arbitrary internal mode space would enlarge the target. For instance with both original modes in one receiving group it costs zero to guarantee a whole payment to that group while retaining only chance performance. The three-pattern proof makes no grouped-mode claim.

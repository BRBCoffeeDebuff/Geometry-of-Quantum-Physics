# A dimension-independent obstruction for passive pair detection

[Reader](pairmixer.md) · [Checks](pairmixer-check.md) · [Literature and protocol](pairmixer-protocol.md)

Follow the [protocol](pairmixer-protocol.md) with signal phase on the second mode. In the normalized basis $|20\rangle,|11\rangle,|02\rangle$ the amplitudes at zero phase are $(3,\sqrt6 e^{i\alpha},1)/4$. A passive sorter with vacuum ancillas has orthonormal columns $x,y$. Count the output pair as ordered by labeling the two arrival positions at random. The induced amplitude rows on the three basis states are
$$
(x_i x_j,\ (x_i y_j+y_i x_j)/\sqrt2,\ y_i y_j).
$$
This is the symmetric tensor square. Unordered coincidences have twice the ordered probability for distinct exits. Write $A,B,C$ for the three probability laws from the respective columns. By the [six-sign average](sixclock-proof.md) and triangle inequality on the two neighboring products, any processing satisfies
$$
g_s\le \frac{\sqrt6}{6}\frac{3 H(A,B)+H(C,B)}4,\qquad H(A,B)=\sum_{ij}\sqrt{A_{ij}B_{ij}}.
$$
This holds for each switch, allowing different sorters. Empty rows can be omitted. We show each affinity stays below one, uniformly in port count and $\alpha$.

### Three input patterns cannot have the same image

Set $q_i=(|x_i|^2+|y_i|^2)/2$, $z_i=(|x_i|^2-|y_i|^2)/(2q_i)$ and let $v_i$ be the real and imaginary parts of $x_i^* y_i/q_i$. The vector $u_i=(v_i,z_i)$ has unit length and mean zero under $q$ by column orthogonality. Use independent $i,j$ with these auxiliary weights. Relative to $q_i q_j$ the densities are
$$
a=(1+z_i)(1+z_j),\qquad b=1-z_i z_j+v_i\cdot v_j,\qquad c=(1-z_i)(1-z_j).
$$
Here $a,c\le4$ and $b\le2$. Write $t=\mathbb E z^2$, $M=\mathbb E uu^T$, $D=\operatorname{diag}(1,1,-2)$. The linear terms are orthogonal in mean square to the bilinear term because the draws are independent and centered. Hence
$$
\mathbb E(a-b)^2=\mathbb E(c-b)^2=2t+\mathrm{tr}[(M^{1/2}D M^{1/2})^2].
$$
The matrix inside the square has trace $1-3t$ and at most two positive eigenvalues, since its quadratic form is obtained by pulling back that of $D$. The sum of squared eigenvalues is at least $(1-3t)_+^2/2$. The minimum of $2t+(1-3t)_+^2/2$ on $[0,1]$ is $4/9$ at $t=1/9$. Thus
$$
1-H(A,B)=\tfrac12\mathbb E(\sqrt a-\sqrt b)^2\ge \frac{2}{9(2+\sqrt2)^2}
$$
by bounding the squared sum of roots from above. The same holds for $C,B$. The resulting error floor is 0.0995344. It also holds with shared randomness or classical count grouping by averaging or data processing. No optimality is claimed for the constant.

### Actual splitting

For $\alpha=0$ the state is the symmetric square of $(\sqrt3/2,e^{i\theta}/2)$. For each switch the exits are two independent draws conditionally on $\theta$. Write their single-draw probabilities as $p_i=a_i(1+r_i\cdot n_\theta)$ with $n_\theta=(\cos\theta,\sin\theta)$, $|r_i|\le1$, $\sum a_i=1$, $\sum a_i r_i=0$. This form also allows grouping exits **before** scoring. Put $c_0=\sum a_i^2$. The sign average kills the constant and quadratic terms, so
$$
g_s\le \tfrac13\mathbb E|r_i+r_j|\le\tfrac23\mathbb E|r_i|
\le\tfrac23\mathbb E|r_i-r_j|\le\tfrac43(1-c_0)
$$
for independent draws with weights $a_i$. The third inequality uses centering and convexity. The split probability is
$$
S=1-c_0-\tfrac12\sum_i a_i^2|r_i|^2\ge (1-c_0)/2
$$
because the diagonal sum is the negative of the off-diagonal sum of weighted dot products. Therefore $S\ge3g_s/8$ even with classical processing of the two counts. Averaging covers switching. A perfect whole-pair transfer to one physical exit on every run forces zero gain in this model.

### Explicit exceptions and implementations

Choose three equal rows $(1,e^{-i\phi_j-i\pi/6})/\sqrt3$, with the other switch rotating the phase by $\pi$. Then $a_i=1/3$, $|r_i|=\sqrt3/2$. The best triangle projection of $r_i+r_j$ has magnitude $3/2$ for matching indices and $3/4$ for different ones. Thus $g_s=1/3$ and $S=13/24$. For nonzero middle phase the independent-draw reduction need not hold.

With unrestricted number conservation take the three Fourier rows of 51Z as an isometry into the three occupation patterns $(200),(020),(002)$ or instead $(011),(101),(110)$ in corresponding order. Both extend to unitaries in the two-photon sector with a vacuum third input. They may act as identity on other sectors. The resulting label POVMs coincide on the entire input space with a blank third port. Every outcome of one is bunched and every outcome of the other is split. This establishes a logical separation without assuming that arbitrary joint control is simple to build.

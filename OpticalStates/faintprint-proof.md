# The receiver optimization is a mean of surface states

[Reader](faintprint.md) · [Checks](faintprint-check.md) · [Literature and protocol](faintprint-protocol.md)

In [54R](numberprint-proof.md) replace the orthogonal record by the map $|n\rangle\mapsto|n\rangle|e_n\rangle$ on the two energy sectors. It acts identically on the other indices within each sector. Let $n=0,1$ label vacuum and one photon, $c=|\langle e_0|e_1\rangle|$ and $h=\sqrt{1-c^2}$. The optimal probability of distinguishing the pure marks in an **equal-prior calibration** is $(1+h)/2$ by diagonalizing the difference of the projectors. A known phase is undone. Only the travelling field and the original receiver share may be decoded.

Let $C_0,C_1$ be the subnormalized states on the reference and final source $X$ from the two sectors and $C=C_0+C_1$. Assume $C$ is scalar within each spent-energy block, as in 54O–54Q. Then the $C_n$ commute because they are block diagonal with sum $C$. Choose a common eigenbasis and denote the eigenvalues of $C$ by $p_j>0$ and those of $C_0$ by $p_j x_j$ on its support. Thus $v=\sum p_j x_j$ is the vacuum probability. Put

$$
\tau_j=x_j|e_0\rangle\langle e_0|+(1-x_j)|e_1\rangle\langle e_1|.
$$

The optimum joint success probability after an arbitrary deterministic correction is

$$
F_*=\left[\max_\sigma \sum_j p_j\, f(\tau_j,\sigma)\right]^2
=\left[1-\tfrac12 \min_\sigma\sum_j p_j\,d_B(\tau_j,\sigma)^2\right]^2 ,
$$

where $f(\tau,\sigma)=\|\sqrt\tau\sqrt\sigma\|_1$ is root fidelity and $d_B^2=2-2f$ is squared Bures distance.

### Why it works

Trace out the whole incoming receiver system. The inaccessible joint state on the reference, spent source and screen is $\sum_j p_j |j\rangle\langle j|\otimes\tau_j$. The desired pure target on the message pair and reserve, with the intended receipt, must factor from any remaining systems. A purification of any density matrix $\sigma$ on the screen is allowed in these remaining systems when computing overlap. It is a trial state in the maximization. The receiver does not act on the screen.

The [purification overlap theorem](faintprint-protocol.md) equates the best amplitude with root fidelity against $C\otimes\sigma$. Taking the trace norm block by block gives the sum above. A state outside the two-dimensional mark span cannot improve it, since projection and renormalization cannot lower the score. Align the two purifications in each receiver energy block by a polar isometry with an initially blank auxiliary register of zero energy. The same trial purification is used in every block. This reaches the optimum without mixing energies or needing the mark itself. The reduction is for the specified Bell test and complete returned resource. For noncommuting $C_0,C_1$ the joint purification method still applies, but the weighted list of qubit states need not exist.

### Three coordinates

Choose real screen amplitudes $(\sqrt{(1+c)/2},\ \pm\sqrt{(1-c)/2})$. In a Bloch-vector convention listing $z$ before $x$, append the nonnegative square root of one minus squared length. This gives the unit vectors

$$
u_j=(c,\ h(2x_j-1),\ 2h\sqrt{x_j(1-x_j)}).
$$

For a trial qubit the imaginary off-diagonal coordinate can be zeroed while increasing the last component, without decreasing any dot product. The identity $f^2=\operatorname{tr}(\tau\sigma)+2\sqrt{\det\tau\det\sigma}$ now gives

$$
F_*=\left[\max_{\|n\|\le1}\sum_j p_j\sqrt{(1+n\cdot u_j)/2}\right]^2 .
$$

The objective is concave in the ball. One may take the last component nonnegative and extend it to the sphere. Each summand on the sphere is the cosine of half the angle to the trial point. The [embedding and root-fidelity mean](faintprint-protocol.md) are prior. The specific points follow from the carrier and its reserve. For the two-mode example the pairs $(x_j,p_j)$ after grouping are $(0,11/18),(1/2,2/18),(1,5/18)$. Direct fixed-energy coding gives a single point. At $c=0$ this reduces to the two sums of square roots in 54R. At $c=1$ every mark is identical.

### Tests of simpler guesses

Define $g(n)=\sum p_j\sqrt{(1+n\cdot u_j)/2}$. Maximizing the mean of **squared** fidelities instead gives $(1+\|\sum p_j u_j\|)/2$, an upper bound by Jensen. A second upper bound is $c+(1-c)F_*(0)$ since the reduced channel is a mixture of identity and complete number dephasing, and telling the reader which occurred only helps. The fixed inverse gives $1-2v(1-v)(1-c)$ after phase correction. All three generally differ from the optimum. For $c<1$ exact recovery requires all $\tau_j$ identical. This forces a perfect count to be correctable as well, excluded by [54R](numberprint-proof.md) for a fluctuating carrier and a fixed receipt.

For weak marking put $y_j=(2x_j-1,2\sqrt{x_j(1-x_j)})$. As $h\to0$, each spherical point approaches the first axis. The optimum is within $O(h)$ of that axis because a trial point there loses only $O(h^2)$ and $1-\sqrt{(1+n\cdot u)/2}\ge\|n-u\|^2/8$ for unit vectors. Write the last two coordinates of the optimum as $hz$ with bounded $z$. Uniform expansion gives $g=1-h^2\sum p_j\|z-y_j\|^2/8+O(h^4)$. Minimize by $z=\sum p_j y_j$, yielding

$$
1-F_* = h^2\left[v(1-v)-\left(\sum_j p_j\sqrt{x_j(1-x_j)}\right)^2\right]+O(h^4).
$$

For 54Q the coefficient is $71/324$. A controlled rotation by $\phi=\Omega t$ with initial mark $|0\rangle$ and generator $\Omega\sigma_y/2$ gives overlap $\cos(\phi/2)$. This is an imposed clock interaction. Its frequency and duration are independently specified.

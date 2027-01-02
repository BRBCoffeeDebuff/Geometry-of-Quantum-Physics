# Averaging two paths, a uniform error bound and a harmonic minimum

[Reader](orbitreturn.md) · [Checks](orbitreturn-check.md) · [Literature and protocol](orbitreturn-protocol.md)

Keep the [52J assumptions](onearm-proof.md) except that signed orders are unrestricted. The pure state $v$ has input orders $(n,0,\ldots)$, and the empty-arm group fixes it. On the occupied arm and one blank the two-mode scalar rotation has order $n$. For $SU(2)$ the magnetic weight is $m_0=n/2$. Use the standard decomposition of a continuous unitary representation of a compact group into irreducibles. The only spins containing this weight are $j=m_0+k$, $k=0,1,\ldots$. Within each such spin the weight space in an irreducible copy is one-dimensional. Combine equivalent copies into a multiplicity vector of squared norm $p_k$, with $\sum p_k=1$.

### Return probability

The matrix coefficient is $\sum_k p_k D^{m_0+k}_{m_0 m_0}(g)$ in the usual magnetic basis. In the two-mode plane the ordinary overlap $z=g_{11}$ covers the complex unit disk. The lowest spin gives $z^n$ by the symmetric tensor representation. The same $f(z)$ describes **all** unit columns in the original $m$ paths by covariance and the stabilizer. Schur orthogonality of the coefficients for normalized Haar measure gives the measured full-ray return
$$
R=\int|\langle v,U(g)v\rangle|^2\,dg=\sum_{k\ge0}\frac{p_k^2}{n+2k+1}.
$$
The sums converge uniformly at the amplitude level by the summable weights. Diagonal rotations contribute only phases. Thus the squared modulus can be averaged by drawing $t=|g_{11}|^2$ uniformly on $[0,1]$, as follows also from the uniform complex unit sphere in dimension two. Only one real mixer angle needs to vary.

Write $\delta=1-p_0$. For $\delta\ge d$, convexity gives
$$
R\le\max\left\{\frac{(1-d)^2}{n+1}+\frac{d^2}{n+3},\frac1{n+3}\right\}.
$$
Concentrating higher weight in the next spin maximizes its contribution, and the convex quadratic takes its maximum at an endpoint of $[d,1]$. The envelope is sharp for two modes by direct sums. In particular $R=1/(n+1)$ forces the ordinary kernel. A conservative inversion valid everywhere is
$$
\delta\le\frac{1/(n+1)-R}{1/(n+1)-1/(n+3)}
$$
by bounding each $p_k^2$ by $p_k$. At $n=2,d=0.1$ use the sharper envelope, giving 0.272.

### What the return controls

For every $z$ in the disk, $|f(z)-z^n|\le2\delta$ since each matrix coefficient has modulus at most one. All two-group order distributions have total variation distance at most $\delta$ from their binomial laws. Indeed their characteristic function samples $f(1-p+p e^{\mathrm{i}t})$ with $p$ the group's intensity, implemented inside the two-mode plane, so this is a mixture containing at least $1-\delta$ ordinary weight. For an arbitrary full $m$-port histogram, Fourier inversion bounds each atom's error by $2\delta$. Summing deficits on the ordinary support gives the looser total variation bound $\min(1,2\binom{n+m-1}{n}\delta)$. The conclusion concerns this prepared orbit and phase-order measurements. It says nothing about all operations outside the orbit.

### A second characterization using the time boundary

After a Haar orientation the turned-arm order in sector $k$ is uniform on $-k,-k+1,\ldots,n+k$ by the irreducible average. Therefore the probabilities of minus one and of **any** negative order are respectively
$$
\sum_{k>0}p_k/(n+2k+1),\qquad
\sum_{k>0}kp_k/(n+2k+1)\ \ge\ \delta/(n+3).
$$
Consider the vector history $e^{\mathrm{i}\theta Q_2}U(g)v$ on a unit circle. Normalize the Dirichlet energy of its harmonic extension by $1/(2\pi)$ multiplying the integral of the squared gradient. Each mode of order $r$ extends as $\rho^{|r|}e^{\mathrm{i}r\theta}$ times its boundary coefficient. Orthogonality gives energy equal to the expectation of $|Q_2|$. This requires the **vector** phase history, including its phase convention. Averaging yields
$$
\bar E=\frac n2+\sum_k p_k\frac{k(k+1)}{n+2k+1}
\ \ge\ \frac n2+\frac{2\delta}{n+3}.
$$
The equalities follow by summing the negative tail and using mean $n/2$, without interchanging conditionally convergent sums. Infinite energy is allowed. Thus minimum surface energy, maximal mean full-ray return and a pure lowest-spin orbit are equivalent in this model. The surface is an auxiliary extension of the time cycle. The short conventional argument is the uniform distribution of magnetic weights.

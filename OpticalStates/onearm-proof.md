# From one missing order to the entire passive orbit

[Reader](onearm.md) · [Checks](onearm-check.md) · [Literature and protocol](onearm-protocol.md)

Assume an honest continuous unitary representation $U$ of $U(m)$ on the cyclic space, $m\ge2$. [52I](emptyarm-proof.md) explains one route to descent from the cover if a blank path is available. For the present statement we allow **signed** integer generator spectra. Coordinate shifts have convention $U(R_j(t))=e^{\mathrm{i}tQ_j}$. Let $v$ be a unit vector fixed by the full group on the last $m-1$ arms, with $Q_1 v=n v$, $n\ge0$ an integer. The stabilizer assumption is stronger than merely finding zero occupation in those arms in one basis if negative spectra are allowed.

Define $v_x=U(g)v$ for each unit column $x=g e_1$. This is well-defined by the stabilizer. We require that the spectral projection of **one** turning arm, say $P=\mathbf1_{\{-1\}}(Q_2)$, has zero probability on every $v_x$. It suffices that these probabilities vanish almost everywhere for full-support sampling, by continuity. Nonnegative generators imply this condition but are not required.

### A boundary problem

The Gram kernel is a continuous function $f(\langle x,y\rangle)$ of one complex number since the two-column Gram matrix determines a pair up to a common unitary. Continuity follows by descent from compact unit spheres. Use the inner product linear in its second slot. At the boundary $f(e^{\mathrm{i}t})=e^{\mathrm{i}nt}$ by the phase of the input. Every preparation obeys $Pv_x=0$, hence
$$
0=\langle v_x,Pv_y\rangle
=\frac1{2\pi}\int_0^{2\pi} f(\langle x,R_2(t)y\rangle)e^{\mathrm{i}t}\,dt .
$$
The cross term follows from positivity of a spectral projection. No extra measurement postulate for arbitrary complex cross terms is needed.

Every circle $a+b e^{\mathrm{i}t}$ with $|a|+b\le1$ and $b>0$ occurs in this way. For real $a\ge0$ choose two unit vectors with first two entries $(\cos\alpha,\sin\alpha)$ and $(\cos\beta,\sin\beta)$ such that $\alpha-\beta=\arccos(a+b)$ and $\alpha+\beta=\arccos(a-b)$. For complex $a$ rotate just the first entry of the second vector. The displayed integral multiplied by $2\pi\mathrm{i}b$ is the contour integral of $f(z)\,dz$ around that circle. Vanishing on all interior circles implies holomorphicity. For completeness, mollify on any smaller open disk. The mollified function retains vanishing integrals on circles sufficiently inside. By Green's theorem its $\bar\partial$ derivative has zero integral over every sufficiently small disk and so vanishes pointwise. Passing to locally uniform limits proves the assertion for $f$. Continuity up to the boundary and the maximum principle applied to $f(z)-z^n$ now force
$$
\langle v_x,v_y\rangle=\langle x,y\rangle^n .
$$

### What this reconstructs

The map $v_x\mapsto x^{\otimes n}$ preserves all Gram matrices and extends linearly to a unitary from the cyclic span onto the symmetric power. Pure powers span by polynomial polarization, and the map intertwines every passive control. This is the familiar highest-weight representation obtained here from a boundary and one forbidden order. Other cyclic sectors have not been classified.

Turning all output phases independently on $v_x$ gives the characteristic function
$$
\Big(\sum_j |x_j|^2 e^{\mathrm{i}t_j}\Big)^n .
$$
Fourier inversion yields probability $n!\prod_j (|x_j|^{2a_j}/a_j!)$, for $a_j\ge0$ summing to $n$. It gives the same probabilities as $n$ independent draws, without a claim that labeled particles traveled independently. In a normalized occupation basis a possible amplitude convention for two orders is $(x_1^2,\sqrt2 x_1 x_2,x_2^2)$. A calibrated measurement of these phase generators is still needed to identify energy records.

### Two pitfalls

The positive kernel $z^{n+k}\bar z^k$ comes from $n+k$ ordinary factors and $k$ conjugate factors. Its phase on the edge and initial orders equal those of $z^n$, and it passes the unmixed input test. Its other rotations can show negative orders. For $n=2,k=1$ the first negative coefficient on a circle with real center $a$ and radius $b$ is $a^3 b$. Restricting to circles centered at zero misses it. Separately, a vector of zero magnetic weight in the spin-one representation of rotations on two supposedly empty arms can have zero in those two diagonal generators after choosing total zero while failing invariance under mixing them. That is why the full stabilizer was stated.

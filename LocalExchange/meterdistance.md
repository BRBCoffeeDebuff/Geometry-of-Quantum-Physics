# 71G · How far apart the meters need to be

[Index](README.md) · [Prior work and test design](meterdistance-protocol.md) · [Program](meterdistance.py) · [Data](meterdistance-data.csv) · [Trials](meterdistance-trials.csv) · [Replay](README.md#replay)

**Separation can be budgeted.** Give each meter a spacetime region large enough to include the whole operation that couples to the field. With the two centers six radii apart, residual field correlations change any singular value of the joint table by at most .00618 under the assumptions below. This leaves room inside the .01 error allowance of [71F](threebins.md).

The key is the geometry of two growing regions. Enlarge each until they nearly touch. A field fluctuation confined to a small region has a limited overlap with one outside the large region. For the free electromagnetic comparison field, the penalty for each enlargement is at least two powers of the radius ratio. There are two enlargements. A hidden common gain can survive at arbitrarily large distances and is deliberately left in the limiting table.

![Distance bound compared with two magnetic probes and a failure with common electronics](meterdistance.png)

## Statement

Keep the Maxwell pair matrix and the polynomial theory of [70W](onecenter.md), including the absence of a zero atom for a single field acting on the vacuum. Assume the bounded apparatus effects commute in forms with **all** polynomial products supported spacelike to their region, on the common polynomial domain. For the two-meter probabilities keep the translated product rule of 71F. Take equal-time-centered double cones
$$
 O_r(a)=\{(t,x): c|t|+|x-a|<r\}
$$
at center distance $d>2r$. Let P project onto spatially invariant vectors. For local self-adjoint bounded A,B in the two cones,
$$
 |\langle A\Omega,(1-P)B\Omega\rangle|
 \le (2r/d)^4\|(1-P)A\Omega\|\|(1-P)B\Omega\|.
$$
For finite outcome partitions their joint table therefore satisfies
$$
 \boxed{\|J(d)-J_\infty\|_{\rm op}\le \tfrac12(2r/d)^4.}
$$
If one side has no one-particle component for any label, the exponent improves to eight. The uniform estimate need not be optimal.

### 1. Locate the vectors without assuming a conformal apparatus

Use the scale completions $H_k$ of [71B](onebit.md). In sector k choose a real orthonormal basis obtained from real polynomials in $H_k$, stopping if necessary. For a real field packet f supported in the spacelike complement of A, form the Wick power of that field with all contractions multiplied by V as in 70Z. Multiply it by any real polynomial in V. These are symmetric on the domain. V can be represented by a compact bracket in the same complement. Acting on the vacuum gives a k-particle tensor power of the ordinary Maxwell packet, times the selected polynomial coefficient, up to a real normalization. Weak locality and self-adjointness of A imply that the inner product of this vector with $A\Omega$ is real.

Thus for each scale basis coefficient, the k-particle vector of $A\Omega$ pairs really with all these remote tensor powers. In the ordinary free Maxwell Fock space the closed real subspace for a region is the closure of self-adjoint local operators applied to the vacuum. Its symplectic complement consists of vectors pairing really with it. The real tests above suffice on sector k. Indeed the remote Weyl operators span the remote algebra weakly, and the self-adjoint cosine and sine parts on the vacuum have sector projections equal to real multiples of those powers. Real sums of remote smears are allowed. Bounded strong approximation by self-adjoint elements of the Weyl span gives the same real pairing for the whole remote algebra. By **double-cone duality for the free comparison field**, the sector vector belongs to the real subspace of the original cone. Number projections preserve it by second quantization of the Tomita operator.

This step does not require that the apparatus operations themselves be polynomials, that the original fields have local sharp extensions, or that the apparatus transform under conformal maps. It does require the *full* free Maxwell W and the stated form locality. The exact [free-field and modular results](meterdistance-protocol.md) are external input.

### 2. The cost of enlarging a cone

Work within one free k-particle sector with $k\ge1$. Write $K_R$ for the real closed subspace of a cone of radius R and $\Delta_R$ for its modular operator. A standard real subspace K has densely defined antilinear map $S_K(x+iy)=x-iy$ for $x,y\in K$, with $\Delta_K=S_K^\ast S_K$. Two useful inequalities are
$$
 \|\Delta_K^{1/4}\xi\|\le\|\xi\|\quad(\xi\in K),\qquad
 \|\Delta_L^{1/4}u\|\le\|\Delta_K^{1/4}u\|\quad(K\subset L).
$$
The first follows from $\|\Delta_K^{1/2}\xi\|=\|\xi\|$ and Cauchy–Schwarz. For the second, $S_L$ extends $S_K$, giving the corresponding form inequality for $\Delta_L,\Delta_K$, then use operator monotonicity of the square root. For the symplectic complement $K'$ the modular operator is $\Delta_K^{-1}$.

For concentric cones $r<R$ the free modular groups are the Möbius interval groups on the time axis. The product $\Delta_R^{1/4}\Delta_r^{-1/4}$ has a bounded closure unitarily equivalent up to unitary factors to $\exp[-\log(R/r)L_0]$ by Buchholz, D'Antoni and Longo, Proposition 3.1. $L_0$ generates conformal circle rotations. The free helicity-one lowest weight is two by Longo et al., (4.8), hence on k particles $L_0\ge2k$. It follows that
$$
 \|\Delta_R^{1/4}\xi\|\le(r/R)^{2k}\|\xi\|,\qquad \xi\in K_r .
$$

Enlarge both cones to $R<d/2$. Their enlarged real spaces $K_A,K_B$ satisfy $K_B\subset K_A'$. For the original sector vectors $\xi,\eta$,
$$
 |\langle\xi,\eta\rangle|
 \le\|\Delta_A^{1/4}\xi\|\|\Delta_A^{-1/4}\eta\|
 \le\|\Delta_A^{1/4}\xi\|\|\Delta_B^{1/4}\eta\|
 \le (r/R)^{4k}\|\xi\|\|\eta\|.
$$
Take R up to $d/2$. Sum over scale basis and particle number by Cauchy–Schwarz. The k=0 sector is precisely P. No mass gap or time-of-flight law was inserted.

### 3. Convert to a joint-table error

For real unit vectors u,w of label coefficients use $A=\sum u_i E_i$, $B=\sum w_j F_j$. The spectrum of A lies between the smallest and largest coefficients. The width is at most $\sqrt2$, so $\|(1-P)A\Omega\|^2\le\operatorname{Var}A\le1/2$, and likewise for B. The bilinear estimate gives the claimed real matrix operator norm. At $d=6r$ the bound is $1/162$. With .003 separately certified instrument bias the [71F risks](threebins-trials.csv) remain valid. At $d=4r$ the generic bound is .03125, too large for that certificate. A failure of the bound to certify a proposed setup is not a prediction of a large error.

## Independent magnetic example

Set $a=c=r=1$ where a here denotes the strength in 70U. At equal time smear the magnetic component parallel to the separation with normalized profile $f(x)\propto(1-|x|^2)_+^3$. These finite-variance smears can be obtained by smooth approximations with arbitrarily small support enlargement. The radial Fourier transform is $F(k)=\Gamma(11/2)(2/k)^{9/2}J_{9/2}(k)$. The tensor projector gives normalized correlation
$$
 \rho(d)=\frac{\int_0^\infty k^3 F(k)^2\,3j_1(kd)/(kd)\,dk}{\int_0^\infty k^3 F(k)^2\,dk}.
$$
The denominator is $189/4$ by the Bessel square integral, also checked by direct integration. Independently, the spatial covariance is $(-\nabla^2+\partial_z^2)|x|^{-2}/(4\pi^2)$ away from contact. For displacements of length h between two independent draws from f, average $|x|^{-2}$ over their relative orientation to get $\operatorname{atanh}(h/d)/(hd)$. Apply $-2\partial_d/d$ and divide by the variance $189/(24\pi^2)$ after including the kernel prefactor. This uses separate position and wave-number integrations.

[Refined results](meterdistance-data.csv) agree to $1.6\times10^{-14}$ absolute across the five distances. The actual normalized example at six radii is .000099. [Gaussian simulations](meterdistance-trials.csv) check sign and centered-square correlations to five standard errors, seed 71007. Sampling errors exceed the smallest effects. They cannot confirm the decay exponent. Common additive electronic noise of equal variance leaves a sign correlation tending to 1/3, outside the local field assumptions. Conventional vacuum electromagnetism gives the same two-probe calculation.

**Assessment.** This provides a finite separation budget in the ideal local model. The first inequality concerns geometry in the field Hilbert space with ordinary light-cone localization. It gives neither a shortcut through spacetime nor a source of individual detector records.

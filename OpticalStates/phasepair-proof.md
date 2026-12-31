# 43O · Even the complete induced metric and Berry field can miss a signed response

[Guide](phasepair.md) · [Screen](phasepair-protocol.md) · [Independent checks](phasepair-check.md)

## 1. Finite-dimensional example

Keep the centered exponential and sign conventions of [43N](signedcurve-proof.md). For now use unscaled controls. In a two-state sector take $P=\sigma_x/2$, $Q=-\sigma_y/2$, blank $|0\rangle$ the upper component. The radial pulse at angle $t$ produces
$$
 h(r,t)=\cos(r/2)|0\rangle+i\sin(r/2)e^{-it}|1\rangle .
$$
Use the sum of these generators on two identical copies in their symmetric space (spin one). In a separate orthogonal sector take one copy with the opposite sign of $Q$. Use one pure blank with sector amplitudes $\sqrt{1/3}$ and $\sqrt{2/3}$. Thus
$$
 \psi(r,t)=3^{-1/2}h(r,t)^{\otimes2}\oplus\sqrt{2/3}\,h(r,-t).
$$
The mirror reverses $Q$ throughout. Both are ordinary simultaneous linear controls with zero expectation. For $z=\cos(r/2)\cos(s/2)+e^{i(t-u)}\sin(r/2)\sin(s/2)$ the overlap of $(r,t)$ with $(s,u)$ is
$$
 M=(z^2+2\bar z)/3.
$$
The mirror gives $\bar M$. All pairwise fidelities therefore coincide. The radial connection vanishes and the angular coefficient of $i\langle\psi,d\psi\rangle$ is $(2/3-2/3)\sin^2(r/2)=0$. The global lift is smooth, including at the origin. The pullback Berry curvature and all its derivatives vanish everywhere. Every closed path in the parameter plane has trivial geometric holonomy. These statements survive at points where the induced metric degenerates.

Only the first sector allows two positive steps. With $C=P+iQ$ the vector $C^2\Omega$ has norm $2/\sqrt3$ and $(C^\dagger)^2\Omega=0$. The response pair is $(1/6,0)$ or its reverse. The real covariance is $I/3$, radial fourth moment $5/24$. Normalizing the controls by $\sqrt3$ gives $(3/2,0)$ and Gaussian curvature $-3/8$ at the blank by [43N Eq. (1)](signedcurve-proof.md). Third moments vanish by excitation parity. **The finite model fails Gaussianity and positive curvature.**

For the ordered triangle from the blank to $(r,0)$ to $(r,\pi/4)$ and back, the imaginary part is
$$
 M(0,r)^2\,\frac23\,\Im z\,(\Re z-1),\qquad
 z=\cos^2(r/2)+e^{-i\pi/4}\sin^2(r/2),
$$
where the blank overlap $M(0,r)$ is real. This is positive at $r=1$ and reverses with the mirror. These overlaps probe motion outside the tangent plane. The corresponding geodesic triangle in projective space need not lie in the accessible surface. This explains why the result does not contradict Stokes' theorem.

## 2. An exact Gaussian example with positive curvature

Use direct sums or direct integrals with a single normalized vector whose squared sector amplitudes give the stated weights. This is a construction of Hilbert-space examples. No superselection or stochastic preparation assumption is needed.

* Give weight $\lambda=1/4$ to §1. Within this sector multiply both controls by a common real Gaussian $k$ of variance $b=1/2$ and add commuting scalar shifts $x,y$ to $P,Q$, independently centered Gaussian of variance $a=1/2$ each. Here Gaussian parameters are multiplication operators in the direct integral. Reflection only changes the spin sign. Integration of the scalar phase gives a real overlap factor. The connection shift has mean zero. The scaled spin connection vanishes pointwise.
* Give weight $1/2$ to the ladder of [43N §2](signedcurve-proof.md) with weights $(0,1/2,1/2,0)$. Its overlap is real by pairing signs, its marginal is standard normal and both repeats vanish.
* For the remaining weight use commuting multiplication by two real coordinates. Write $g_v$ for the centered isotropic probability density on the plane with variance $v$ per coordinate. Use the following **unnormalized** measure of mass $1/4$,
$$
 \tfrac12 g_1-\lambda D,\qquad
 D=\tfrac16 g_a+\tfrac16 g_{a+b}+\tfrac23 g_{a+b/4}.
$$
It is positive since $g_v/g_1\le 1/v$ for $0<v\le1$ and $\lambda(1/(6a)+1/(6(a+b))+2/(3(a+b/4)))<1/2$.

In any unit direction the unscaled spin-one observable on its blank has probabilities $1/4,1/2,1/4$ at $-1,0,1$ and the half-spin has equal weights at $\pm1/2$. Thus after scaling and shifting, the §1 sector has **exactly the one-dimensional projections** of $D$. Adding all sectors gives standard Gaussian marginals. The covariance is the identity. Word derivatives on the blank exist by Gaussian integrability, the finite spin matrices and the ladder bounds in 43N. The scalar factors and the ladder preserve complex conjugacy of the complete overlap kernels and zero Berry connection. All third moments vanish by centering, symmetry and parity.

For completeness, the shifted spin sector has average repeat
$$
 a^2+\frac{2ab}{3}+\frac{b^2}{4},\qquad
 r_+-r_-=\frac{b^2}{2}.
$$
Expand $(x+iy+kC)^2$. The three terms are orthogonal in the Gaussian average by circular symmetry. Use $\|C\Omega\|^2=\|C^\dagger\Omega\|^2=2/3$ and $\mathbb E k^4=3b^2$. The commuting $D$ would have average repeat $a^2+2ab/3+5b^2/24$ by averaging $v^2$. Thus for the whole surface
$$
 (r_++r_-)/2=1/2+1/384,\quad r_+-r_-=\pm1/32,\quad K=3/2-1/128 .
$$
This keeps curvature in the range of [43J](pulsecurve.md). The examples do not impose local current commutators, a unique translation vacuum or bounds on mean wave energy. The extra sectors are used to disprove sufficiency, with no claim that nature builds this apparatus.

## 3. Recovery by oriented triples

In any smooth simultaneous centered family use $L\ge5$ angles $t_j=2\pi j/L$ and vectors $\psi_j=\psi(r,t_j)$. For sufficiently small $r$ their blank overlaps $b_j=\langle\Omega,\psi_j\rangle$ are nonzero. Measure the oriented triples and ordinary blank probabilities. Form
$$
 B_{jk}=\frac{\mathrm{tr}(\Pi_0\Pi_j\Pi_k)}{|b_j||b_k|}
       =\frac{b_j\langle\psi_j,\psi_k\rangle\bar b_k}{|b_j||b_k|},
$$
where $\Pi_0$ here denotes the **blank** projector and the other two denote the indicated pulses, including the angle zero when used. This is the Gram matrix of $\phi_j=\psi_j\bar b_j/|b_j|$. A rephasing at any point cancels. Centering gives $b_j=1-r^2\langle H_j^2\rangle/2+O(r^3)$, so the change of lift starts at cubic order. Here $H_j=P\cos t_j+Q\sin t_j$.

Let $v_{\pm,j}=e^{\pm2it_j}/L$. In $H_j=(e^{-it_j}C+e^{it_j}C^\dagger)/2$ the Fourier coefficients at frequency magnitudes zero and one in the exponential cannot contribute to the filtered vector through second order. The opposite second harmonics are distinct on this grid. Therefore
$$
 \sum_j v_{\pm,j}\phi_j=-\frac{r^2}{8}(P\pm iQ)^2\Omega+O(r^3),
 \qquad
 \boxed{r_\pm=\lim_{r\to0}\frac8{r^4}v_\pm^\dagger Bv_\pm.}
$$
For four equal angles the two vectors $v_\pm$ are identical. This is a sufficiency assertion for a simple uniform harmonic filter, with no minimality claim over all measurement designs. With eight angles odd orders cancel by opposite pairing. With enough smoothness the inferred result then has even errors starting at $O(r^2)$. Small radii amplify any absolute Gram errors as $r^{-4}$.

An unknown nonlinear control term at order two, an uncalibrated sense of phase, or failure to prepare the blank consistently can invalidate the identification with generator products. The reconstruction measures symmetric derivatives and does not identify a free ordering of two distinct operations. The power to compare triples and the unitary state law are conventional physical inputs.

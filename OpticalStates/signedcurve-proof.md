# 43N · Curvature averages two signed responses

[Guide](signedcurve.md) · [Protocol](signedcurve-protocol.md) · [Test](signedcurve-check.md)

## 1. An identity for simultaneous linear controls

Use the projective angle and surface $\psi(u,v)=\exp(i(uP+vQ))\Omega$ from [43J](pulsecurve-proof.md). Retain centering and the real covariance identity, obtainable by calibration from any nonsingular real covariance. The subtraction of constants leaves rays fixed but **fixes the convention** for the following response. Assume common word domains on the blank through fourth order and a smooth pulse vector with its usual derivatives there, automatic for matrices. Take the complex inner product linear in its second slot and use parentheses for its real part.

Put $H_1=P,H_2=Q$, $w=\Im\langle P\Omega,Q\Omega\rangle$, $F_{ij}=\{H_i,H_j\}\Omega/2$, $T^k_{ij}=-(iH_k\Omega,F_{ij})$. Define
$$
 r_\pm=\|(P\pm iQ)^2\Omega\|^2/8,\quad
 m=\int_0^{2\pi}\|(P\cos t+Q\sin t)^2\Omega\|^2\,\frac{dt}{2\pi}.
$$
With the stated units the intrinsic Gaussian curvature of the pulse surface at the blank is
$$
 \boxed{K=m-3(r_++r_-)/2+3w^2-\sum_{k=1}^2\det T^k.} \tag{1}
$$
All terms are dimensionless. The $r$'s are response strengths and can exceed one.

Indeed first use the real unit sphere of vectors. Subtract the radial and tangential components from $-F_{ij}$. The tangents are real orthonormal, the radial coefficients are $-\delta_{ij}$ and the tangential coefficients are $T^k_{ij}$. The Gauss equation gives
$$
 K_{\rm sphere\ surface}=(F_{11},F_{22})-\|F_{12}\|^2-\sum_k\det T^k .
$$
The ambient one cancels the radial determinant. The projective metric subtracts $a\otimes a$ for $a=\Im\langle\psi,d\psi\rangle$. At the origin $a=0$ and to first order $a=w(-v\,du+u\,dv)$. The change in $\partial_{12}g_{12}-(\partial_{11}g_{22}+\partial_{22}g_{11})/2$ is $3w^2$. The connection products and determinant at the origin are unchanged. This proves the projective correction even with nonzero first metric derivatives.

Write $A=\|F_{11}\|^2+\|F_{22}\|^2$, $B=(F_{11},F_{22})$, $D=\|F_{12}\|^2$. Circular averaging gives $m=3A/8+B/4+D/2$. Expanding the two squared lengths gives $(r_++r_-)/2=(A-2B+4D)/8$. Subtraction proves (1). The missing signed term is
$$
 r_+-r_-=-\Im\langle F_{11}-F_{22},F_{12}\rangle. \tag{2}
$$
For [43J](pulsecurve-proof.md) $m=3$, $T^k=0$, $w=0$ and the mixed fourth moments force (2) to vanish. A zero metric determinant precludes this surface calibration. The qubit pair $\sigma_x,\sigma_y$ on spin up has both repeats zero and $m=w=1$, giving $K=4$.

## 2. Four arms and a common blank

Use an orthonormal basis $\Omega,|n,j\rangle$, $n\ge1$, $1\le j\le4$. The free excitation number is $n$, with a unique zero state. The signed label $G$ is diagonal, zero at the blank, and has values
$$
 k_{nj}=(n,\ n\bmod 2,\ -(n\bmod 2),\ -n)_j .
$$
These are two separate observables. Choose nonnegative weights $a_j$ summing to one. The real symmetric $P$ has only nearest-neighbor entries, from zero to $1,j$ of strength $\sqrt{a_j}$, then from $n-1,j$ to $n,j$ of strength $\sqrt n$. Define $Q=-i[G,P]$ on finite vectors. Every edge changes $G$ by one in magnitude. Therefore
$$
 P\cos t+Q\sin t=e^{-itG}Pe^{itG}.
$$
Every finite vector is analytic for these tridiagonal operators. For support through level $L$, the norm after $s$ applications is bounded by the initial norm times $2^s\sqrt{(L+s)!/L!}$ by the two weighted shifts. This ensures essential self-adjointness and convergent exponential series. The same estimate controls derivatives on bounded parameter sets.

The vectors $|n\rangle=\sum_j\sqrt{a_j}|n,j\rangle$ and $\Omega$ form the usual oscillator chain for $P$. Exponentiating its raising plus lowering operator, or differentiating the convergent series, gives
$$
 \psi(r\cos t,r\sin t)=e^{-r^2/2}\left[\Omega+
 \sum_{n\ge1}\frac{(ir)^n}{\sqrt{n!}}\sum_j\sqrt{a_j} e^{-it k_{nj}}|n,j\rangle\right]. \tag{3}
$$
The blank amplitude proves the standard normal law in every unit direction. If $a_1+a_2=a_3+a_4=1/2$ the two first-step signs balance, so $w=0$. Parity gives $T^k=0$. Since $P+iQ$ doubles the entries that increase $G$ and kills the others, $r_+=4a_1$ and $r_-=4a_4$. No two-step path of the same sign can return to the blank. Consequently
$$
 K=3-6(a_1+a_4).
$$

## 3. Matching the whole metric experiment

Take A with weights $(1/4,1/4,1/2,0)$ and B with reversed weights. Formula (3) gives the overlap between $(r,t)$ and $(s,u)$ as
$$
 e^{-(r^2+s^2)/2}\left[1+\sum_{n\ge1}\frac{(rs)^n}{n!}
                \sum_j a_j e^{i(t-u)k_{nj}}\right].
$$
Reversing weights conjugates every overlap. Hence **all** labeled transition probabilities and intrinsic distances agree. This is the standard antiunitary ambiguity made explicit on a restricted family. The curvatures are both $3/2$, yet $(r_+,r_-)$ equals $(1,0)$ or $(0,1)$. All-positive weights $(.2,.3,.4,.1)$ and their reverse give the same obstruction without a disconnected arm. The energy law $n\sim{\rm Poisson}(r^2)$ also agrees.

The probability for the shared projector onto $|2,1\rangle$ is $a_1 e^{-r^2}r^4/2$. The detector pins an external sign. Conjugating the entire apparatus including that sign would remove the comparison. These models have no asserted local current extension or energy inequality for arbitrary time profiles. They refute the inference from **distance and Gaussian marginal information**. They do not contradict the current theorem or derive the action spacing of a detector.

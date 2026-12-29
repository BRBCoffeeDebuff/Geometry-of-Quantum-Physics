# 34A · Energy equality and a distance bound force coherent geometry

[Reader explanation](clock.md) · [Prior work and protocol](clock-protocol.md) · [Checks](clock-checks.md)

## 1. Precise statement

Let $K$ be a complex Hilbert space of labels, with inner product linear in the second variable. It can be the positive-frequency representation of [a real time signal](../ActionScale/pulse-proof.md#1-construction-on-the-time-axis). Let $A\ge0$ be self-adjoint on $K$ with $\ker A=0$. Write $R_t=e^{-itA}$ and $S_u=e^{-uA}$ for advance and smoothing. For pulses, $A$ is multiplication by the positive frequency. There need be no lower frequency gap.

On an open ball centered at zero, assign a pure ray $P_x$ in some complex Hilbert space. $P_0$ is the ray of a unit vector $\Omega$. Assume

1. **Bound on every change of input.** For all labels in the ball,
   $d(P_x,P_y)=\sqrt{1-\operatorname{Tr}(P_xP_y)}\le\|x-y\|$.
   The same local inequality along all short segments suffices by the triangle inequality. This bound concerns much more than changes of time or smoothing depth.
2. **One clock.** $H\ge0$ is self-adjoint, $H\Omega=0$ and $P_{R_t x}=e^{-itH}P_x e^{itH}$.
3. **Mean energy calibration.** For every $x\in\operatorname{Dom} A$ in the ball, the mean of $H$ in the ray is $\langle x,Ax\rangle$. This is equality to the [33U energy ceiling](../ActionScale/height-proof.md), in fixed action and time units. No equality of variances is assumed.

Then in the gauge $\langle\Omega,\psi_x\rangle>0$ the only possible kernel is
$$
\boxed{\ \langle\psi_x,\psi_y\rangle
=\exp[-(\|x\|^2+\|y\|^2)/2+\langle x,y\rangle]\ }.
\tag{1}
$$
It determines all transition probabilities and cyclic phases of this family. There is no assumption of pairwise common offsets, separate clocks for components, a product law for splitting, input differentiability, or prior holomorphicity. Conversely ordinary coherent vectors with the sum of $A$ over particles meet the premises. Restricting to the prepared span avoids any claim about extraneous states.

This is a conditional characterization within ray quantum mechanics. It does not prove the ray framework, the action calibration or a physical mechanism ensuring saturation. The final uniqueness step is [classical holomorphic rigidity](clock-protocol.md).

## 2. Fix the gauge through smoothing

Take $x\in\operatorname{Dom} A$. Since $S_u x\to0$ in norm and the distance bound in assumption 1 bounds both local speeds by $\|AS_u x\|$, [33U §§1–3](../ActionScale/height-proof.md#3-proof-including-regularity) applies along this orbit. Its proof uses only the spectral identities for $A$, which also hold here. In particular
$$
|\langle\Omega,\psi_x\rangle|^2=e^{-\|x\|^2},\qquad
\|(H-\langle x,Ax\rangle)\psi_x\|=\|Ax\|.
\tag{2}
$$
For the second statement, the speed argument there gives equality almost everywhere in depth. At the boundary one can use the [33V spectral identity](../ActionScale/spectrum-proof.md#2-derivation) with measure $m_x(d\lambda)=\langle x,E_A(d\lambda)x\rangle$ in place of a spectral density. Its second moment is $\|Ax\|^2$, finite on $\operatorname{Dom} A$. The energy law has this variance. This avoids any claim that equality almost everywhere alone implies equality at a chosen point.

The first equality extends by continuity to the ball. Define there
$$
\Phi(x)=\frac{P_x\Omega}{\langle\Omega,P_x\Omega\rangle},
\qquad \psi_x=\Phi(x)/\|\Phi(x)\|.
$$
These are locally Lipschitz maps. Indeed $\|P_x-P_y\|_{\rm HS}=\sqrt2\,d(P_x,P_y)$ and the denominator has a positive local lower bound. We have $\langle\Omega,\Phi(x)\rangle=1$ and $\|\Phi(x)\|^2=e^{\|x\|^2}$. The normalized descent of 33U gives the ray of $e^{-uH}\Phi(x)$ at $S_u x$. That representative already has vacuum coefficient one. Consequently
$$
\Phi(S_u x)=e^{-uH}\Phi(x),\qquad
\Phi(R_t x)=e^{-itH}\Phi(x).
\tag{3}
$$
The first identity extends by density and contraction to every label. It is crucial that smoothing and shifting have **one common implementation** across the inputs.

## 3. Recover phase changes between nearby shapes

Work on any finite-dimensional complex subspace $V\subset\operatorname{Dom} A$. At almost every point of the slice, $\Phi|_V$ has a real derivative by the Hilbert-valued Rademacher theorem. One may work in the separable closed span of that slice. Fix such a point $x$ and $h\in V$. At depth $u$ set
$$
y=S_u x,\quad k=S_u h,\quad b=\Phi(y),\quad
d=e^{-uH}D\Phi_x h,\quad \psi=b/\|b\|.
$$
Here $d$ is the derivative along $y+\tau k$ by (3). The subspace need not be invariant under $A$. Define the orthogonal component $B=(I-P_y)d/\|b\|$ and the centered energy vector $L=(H-E_y)\psi$, $E_y=\langle y,Ay\rangle$.

Consider the input $R_{\alpha\tau}(y+\tau k)$ at small real $\tau$. Its velocity is $k-\alpha iAy$. The state has horizontal velocity $B-\alpha iL$, by (3). The product derivative is valid by strong continuity on $d$ and the domain property of $b$. Ray chord speed equals the norm of horizontal velocity. By the assumed inequality,
$$
\|B-\alpha iL\|^2\le\|k-\alpha iAy\|^2
\qquad(\alpha\in\mathbb R).
$$
The quadratic coefficients agree by (2). For both signs of arbitrarily large $\alpha$, the linear coefficients must agree as well. With our sign convention,
$$
\operatorname{Im}\langle L,B\rangle=\operatorname{Im}\langle Ay,k\rangle .
\tag{4}
$$
This is the use of the transverse bound. Measuring just the two speeds in 33U on every separate orbit would miss it.

Put $\alpha_u=\operatorname{Im}\langle b,d\rangle/\|b\|^2$. For $u>0$ both vectors are differentiable in depth with derivatives $-Hb,-Hd$ by the bounded spectral multiplier $\lambda e^{-u\lambda}$. The quotient rule and (4) give
$$
\alpha_u'=-2\operatorname{Im}\langle L,B\rangle
=-2\operatorname{Im}\langle Ay,k\rangle
=\frac d{du}\operatorname{Im}\langle y,k\rangle.
$$
Both quantities vanish at infinite depth. For $\alpha_u$, $\langle\Omega,d\rangle=0$ by the fixed vacuum coefficient, $\|d\|\le\|D\Phi_x h\|$ and $b\to\Omega$. For the second quantity use $\ker A=0$. Continuity at zero now gives
$$
\operatorname{Im}\langle\psi_x,D\psi_x h\rangle
=\operatorname{Im}\langle x,h\rangle .
\tag{5}
$$
The right side is the phase connection of the ordinary coherent family. No independent phase datum was supplied.

## 4. From the connection to the complex derivative

On the slice let $B_h=(I-P_x)D\psi_x h$. We know $\|B_h\|\le\|h\|$. Differentiate (5) in two constant real directions $h,k$ and antisymmetrize, in distributions on the slice. This gives
$$
2\operatorname{Im}\langle B_h,B_k\rangle
=2\operatorname{Im}\langle h,k\rangle \quad\text{almost everywhere}.
\tag{6}
$$
For clarity, first smooth the locally Lipschitz unit vector by convolution on an interior chart. The exterior derivative of $\operatorname{Im}\langle\psi,d\psi\rangle$ for the smooth approximation is the antisymmetric product of the first derivatives, since mixed second derivatives cancel. On compact subsets the vectors converge uniformly and the derivatives in $L^2$, so their products converge in $L^1$. In the limit the vertical components along $\psi$ have a real mutual product and do not affect the imaginary part. A finite real basis suffices for simultaneous almost everywhere identities.

Take $k=ih$. Equation (6) says $\operatorname{Im}\langle B_h,B_{ih}\rangle=\|h\|^2$. Both norms are at most $\|h\|$, so equality in Cauchy–Schwarz gives $B_{ih}=iB_h$. Since $D\Phi_x h/\|\Phi(x)\|$ has this same horizontal part and vertical coefficient
$$
\langle\psi_x,D\Phi_x h/\|\Phi(x)\|\rangle
=\operatorname{Re}\langle x,h\rangle+i\operatorname{Im}\langle x,h\rangle,
$$
the entire derivative satisfies $D\Phi_x(ih)=iD\Phi_x h$. Here the real part came from differentiating the norm and the imaginary part from (5). The weak Cauchy–Riemann equations imply holomorphicity. For example mollify inside the slice again. The smooth approximations satisfy those equations and converge uniformly on compact subsets. Applying scalar functionals or using the vector Cauchy formula gives the assertion for the vector lift.

## 5. Rigidity and extension

The two functions $\langle\Phi(x),\Phi(y)\rangle$ and $\exp\langle x,y\rangle$ on the product of the slice balls are antiholomorphic in $x$ and holomorphic in $y$, with identical diagonal values $e^{\|x\|^2}$. Their convergent series near zero agree coefficient by coefficient since the monomials $\bar x^p x^q$ are independent at each homogeneous degree. Continue on the connected product. Rescaling back to unit vectors proves (1) for any pair in the slice. Every two domain vectors lie in such a finite-dimensional complex slice. Norm density and continuity finish the proof, including spectra accumulating at zero.

An equivalent conclusion on the prepared span is obtained by the isometry of Gram kernels with normalized exponential vectors. On that span time acts by the ordinary sector sum of $A$. The user of this conclusion need not identify any one-particle vector with the output of a procedure that can actually be built. [33X](../ActionScale/silence.md) explains the difference.

The zero-mode exclusion cannot simply be dropped. With $A=0$ even the constant vacuum map fulfills all three assumptions, yet violates (1) at distinct labels. A direct sum of a moving sector with an ignored stationary coordinate gives the same failure with a nontrivial clock. The orientation is tied to which side of the spectrum advances forward. An exactly calibrated energy equality on a few preparations is insufficient to invoke a statement about the whole ball.

# 42O · Gaussian necessity with finite variance

[Guide](raretails.md) · [Earlier result](bulknoise-proof.md) · [Prior work](raretails-protocol.md) · [Checks](raretails-check.md)

## Theorem

Retain exactly the characteristic functional in [42N §1](bulknoise-proof.md#1-the-local-rule), **dropping the fourth-moment hypothesis**. Thus $T_h=y\nabla H$ for the harmonic extension of $h$, $d\mu=dx\,dy/y^2$, and the centered homogeneous isotropic noise has Gaussian coefficient $c$ and jump measure $\nu$, with
$$
 c+\tfrac12\int|\xi|^2\,\nu(d\xi)=1.
$$
Positivity under derivative reflection already on centered bounded cosines of individual positive-time readings holds if and only if $\nu=0$. Sufficiency follows from [42M](reflection-proof.md). For necessity no moment beyond the second is used. We do not infer positivity of any fractional power of an expectation.

## 1. An exact identity for two probes

Let $\chi_h=\mathbb E\cos Y(h)>0$. This is the exponential of the real characteristic exponent. Use $F_h=\cos Y(h)/\chi_h-1$. For $p=T_h,q=T_g$, write $X=\xi\cdot p$, $Z=\xi\cdot q$ inside the jump integrals. Define
$$
 E=\iint (1-\cos X)(1-\cos Z)\,d\nu\,d\mu,\qquad
 O=-c\int p\cdot q\,d\mu-\iint\sin X\sin Z\,d\nu\,d\mu .
$$
Taking the exponents for the sum and difference gives exactly
$$
 \mathbb E F_h F_g=e^E\cosh O-1\ge E\ge0 . \tag{1}
$$
The sign of $O$ is immaterial. Since $1-\cos x\le |x|$ and $|\sin x|\le |x|$, both $E$ and $|O|$ are bounded by a fixed constant times
$$
 R(h,g)=\int |T_h|\,|T_g|\,d\mu .
$$
This integral is bounded by $\sqrt{A(h)A(g)}$. In particular for bounded costs the expression in (1) is at most $C R(h,g)$. These bounds justify subtraction of the exponents even at infinite jump intensity.

Map to the coordinates of [42N §2](bulknoise-proof.md#2-the-reflected-squares) with positive-time tests inside $(-1,1)$. Reflection sends a real even profile $h(t)$ to $-h(1/t)$ and the minus sign drops out of cosines. Denote the reflected expectation by $M(h,g)$. It is symmetric since the noise law is invariant under the reflection. Positivity would require
$$
 M(h,g)^2\le M(h,h)M(g,g). \tag{2}
$$

## 2. A test with two cancellations

Put $w(z)=z-\sqrt{z^2-1}$ with the root asymptotic to $z$ in the upper half-plane. For $n=1,3$ put
$$
 H_n(z)=\operatorname{Im}\left[2\left(\frac{w^{n+2}}{n+2}-\frac{w^n}{n}\right)\right],
 \quad h_n=H_n|_{\mathbb R}.
$$
The analytic derivative inside the imaginary part is $4w^{n+1}$ since $z=(w+w^{-1})/2$. Hence $H_n$ is the bounded harmonic filling of
$$
 h_1(t)=\tfrac83(1-t^2)_+^{3/2},\qquad h_3(t)=h_1(t)(12t^2-2)/5 .
$$
The integral and first moment of $h_3$ vanish. Indeed the second moment of $h_1$ divided by its integral is $1/6$ and it is even. The profiles have finite energy. Smooth approximations in that norm suffice since cosines are Lipschitz and the variance equals the energy. Use the unnormalized-height dilations $h_{n,a}(t)=h_n(t/a)$ with $a<1$. Their costs and one-test laws are independent of $a$ by dilation invariance.

For $z=r e^{i\theta}$,
$$
 |T_{h_{n,a}}(z)|\le C_n\sin\theta\, f_n(r/a),\qquad f_n(s)=\min(s,s^{-n}).
$$
Indeed $|w|\le1$ and $|w(z)|\le C/|z|$ outside the unit disk. The hyperbolic gradient norm is preserved under the map $z\mapsto-1/z$. Thus reflection changes the radial argument to $1/(ar)$. These estimates include the two boundary corners.

For the narrow test $h=h_{3,a}$, using $d\mu=dr\,d\theta/(r\sin^2\theta)$ gives
$$
 R(h,h^{\rm ref})\le C\int_0^\infty f_3(r/a) f_3(1/(ar))\,\frac{dr}{r}
 \le C' a^6(1+|\log a|).
$$
On $a<r<1/a$ the product equals $a^6$. Each exterior tail gives $a^6/4$. Equation (1) bounds $M(h,h)$ by the same order.

## 3. A jump near the narrow test

Fix $g=h_{1,b}$ with $b=e^{-1/2}$. Consider $z=a\zeta$ for $\zeta$ in a small closed disk strictly inside the upper half-plane near $i$. The area measure is unchanged. On this disk $p=T_h(a\zeta)=T_{h_3}(\zeta)$ is continuous and nonzero. For the reflected wide probe, $q=T_{g^{\rm ref}}(a\zeta)$, the vector $q/a$ has a continuous nonzero limit $q_0(\zeta)$. In fact its extension is up to sign $H_1(-1/(bz))$. The analytic derivative is $4w(-1/(bz))^2/(b z^2)\to b$ as $z\to0$ since $w(s)\sim1/(2s)$. Multiplying by $y=a\operatorname{Im}\zeta$ gives the assertion.

If $\nu\ne0$, take a bounded annulus at positive radial distance from zero with strictly positive finite $\nu$ mass. Restrict the nonnegative integral $E$ of (1) to this annulus and disk. After division by $a^2$ it converges there to the integral of
$$
 (1-\cos(\xi\cdot p))\,(\xi\cdot q_0)^2/2 .
$$
Convergence follows by bounded domination. This integral is strictly positive. For any fixed nonzero radius and point of the disk the excluded directions where either factor vanishes have zero angular measure. Isotropy gives uniform angle even when the distribution of radii has atoms. Thus for sufficiently small $a$, $M(h,g)\ge c_* a^2$ with $c_*>0$.

But $M(g,g)$ is fixed and finite. The left side of (2) is bounded below by $c_*^2 a^4$ and the right side above by $C a^6(1+|\log a|)$. This is impossible as $a\downarrow0$. The same contradiction holds for smooth approximations at a fixed sufficiently small positive width. No derivative of a fourth-order characteristic function was taken.

## Scope

The diagonal estimate uses the fast decay of the zero-area probe. It gives no such contradiction for the positive probe by itself. The off-diagonal lower bound uses a positive part of the jump measure without discarding possible cancellations in a signed quantity. This is why heavy tails, very small jumps and independent Gaussian noise do not invalidate it. The result does not assume a specified density of jumps per patch beyond the homogeneous Lévy law. It also supplies no common resolution threshold across that class. Neither an interacting field with dependent patches nor general holographic dualities have been classified.

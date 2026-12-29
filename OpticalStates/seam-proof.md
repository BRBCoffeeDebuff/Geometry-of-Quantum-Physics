# 37S · A positive reflected kernel and the wrong optical distance

[Reader version](seam.md) · [Screen](seam-protocol.md) · [Checks](seam-check.md)

## 1. Three pairings

Use the [33G convention](../ActionScale/boundary-proof.md) on the line. The measured real field $v=f'$ is power-normalized. The primitive $f$ has units of square root of action. The finite cost and its polarization are

$$
\mathcal A(f)=\min_{F(t,0)=f(t)}\int_{y>0}|\nabla F|^2\,dt\,dy=B(f,f),\qquad
B(f,g)=\int_{\mathbb R}|\omega|\overline{\hat f(\omega)}\hat g(\omega)\frac{d\omega}{2\pi}.
$$

Here $\hat f(\omega)=\int f(t)e^{-i\omega t}dt$. Assume real smooth compact primitives, with the two positive-time data $f,g$ supported strictly in $(0,\infty)$, extended by zero. Compact piecewise linear examples follow by convergence in $H^1$. Fix the additive constant by zero outside the pulse. The measured fields have zero integral. The coordinate $y$ has time units and is auxiliary. Reflect about the cut by $(\theta g)(t)=g(-t)$. For $a>0$ in action units distinguish

$$
P(f,g)=e^{-\mathcal A(f-g)/a},\qquad
K_\pm(f,g)=e^{-\mathcal A(f\ \pm\ \theta g)/a}.
$$

$P$ is the ordinary comparison of two whole wave labels. It is already a positive Gram kernel by expansion of $\exp(2B(f,g)/a)$ in nonnegative tensor powers, followed by a positive factor on each label. Its operational interpretation requires the [36H calibration](clock-proof.md). A reflected comparison between labels in the positive half is a new test of positivity. Ordinary Gram positivity alone does not imply it.

**Conventions matter.** $P(f,\theta g)=K_-(f,g)$, whereas the weight of literally joining the two boundary halves with the same primitive sign is $K_+(f,g)=P(f,-\theta g)$. Reflecting the measured field with the same sign gives the **negative** reflected primitive since $(\theta g)'=-\theta(g')$. A statement about time reversal must specify the field and ports. No microscopic time-reversal law is assumed.

## 2. A local cut and its determinant

On a reflection-symmetric finite graph use the quadratic edge energy with positive conductances. Fix the outer data including the point at the cut. Split bonds along the cut equally between halves. First eliminate all interior variables on each side with the seam values $u$ held fixed. For identical halves the minimized half-cost has the form

$$
D_f(u)=d(f)-2\ell(f)^\top u+u^\top M u ,
$$

where $M>0$ after fixing any constant freedom, and $\ell$ is linear in $f$. This follows by completing the square on the internal block of the positive Dirichlet matrix. Direct elimination of the common $u$ now gives

$$
D_\pm=d(f)+d(g)-\tfrac12(\ell(f)\pm\ell(g))^\top M^{-1}(\ell(f)\pm\ell(g)).
$$

For a seam of dimension $m$, integration over the same variable gives

$$
\int e^{-[D_f(u)+D_{\pm g}(u)]/a}\,du
=\frac{(\pi a)^{m/2}}{\sqrt{\det(2M)}}\,e^{-D_\pm/a}.
$$

This constant is independent of the prescribed data. Integrating the interior vertices also contributes their ordinary Gaussian determinants. For the plus sign, functions $e^{-D_f(u)/a}$ on a common seam have exactly this ordinary real inner product. For the minus sign one of them is evaluated at $-u$. That operation need not preserve positivity of the pairing. Changing the graph or its geometry can change all the determinants. The argument for cancellation in normalized comparisons uses fixed geometry. No flat integration measure over infinitely many field values is assumed.

**Single-mode check.** Over a strip of auxiliary depth $L$, take one real Fourier amplitude of wave number $k>0$, orthonormal in the boundary coordinate, with end values $x,y$. Solving $u''=k^2u$ and using $[uu']_0^L$ gives

$$
D_L(x,y)=k[(x^2+y^2)\coth kL-2xy\,\mathrm{csch}\,kL].
$$

Joining lengths $L,R$ and minimizing the intermediate value gives $D_{L+R}$. Integrating adds the factor $\sqrt{\pi a/[k(\coth kL+\coth kR)]}$. The normalizing factor $\sqrt{k/(\pi a\sinh kL)}$ on each strip makes the integral composition exact. The $k=0$ cost is $(x-y)^2/L$, with normalization $1/\sqrt{\pi a L}$. A free common constant on the infinite sheet has zero cost and would give infinite volume in that direction. Pin it or take a quotient. The finite strip calculation is composition along depth. It does not identify depth with physical evolution of the signal.

## 3. Continuum cross term

The separated supports eliminate all contact terms. Insert $e^{-\epsilon|\omega|}$ in $B$. Its derivative kernel is

$$
\frac1\pi\int_0^\infty k e^{-\epsilon k}\cos(kr)\,dk
=\frac{\epsilon^2-r^2}{\pi(\epsilon^2+r^2)^2}.
$$

For $r=x+y$ with both coordinates positive and bounded away from zero, dominated convergence gives

$$
-B(f,\theta g)=C(f,g)
=\frac1\pi\int_0^\infty\!\int_0^\infty\frac{f(x)g(y)}{(x+y)^2}\,dx\,dy
=\frac1\pi\int_0^\infty k\,(\mathcal L f)(k)(\mathcal Lg)(k)\,dk. \tag{1}
$$

Here $\mathcal L f(k)=\int_0^\infty e^{-kx}f(x)dx$. The last equality is the established Laplace identity of [Neeb and Ólafsson, Eq. 22](https://arxiv.org/pdf/1206.2039#page=20). In particular $C$ is positive definite even on signed inputs, by injectivity of the Laplace transform. Its value on two different functions can have either sign.

Consequently $K_+$ is positive semidefinite by the same exponential-series argument as for $P$, now using $C$. A single nonzero $f$ and $0$ disprove this for $K_-$ since the corresponding determinant is

$$
e^{-2\mathcal A(f)/a}\left(e^{-2C(f,f)/a}-1\right)<0.
$$

This is the failure of the ordinary even reflection of the **difference kernel** on primitives. The odd reflection works. No contradiction with reflection positivity of a free scalar covariance is involved. Its covariance and our boundary cost are different operators.

## 4. What normalization does

After dividing by the square root of the product of the two diagonal entries,

$$
\widetilde K_+(f,g)=e^{-C(f-g,f-g)/a},\qquad
\widetilde K_-(f,g)=e^{+C(f-g,f-g)/a}.
$$

Cauchy–Schwarz for $B$ gives $C(f,f)\le\mathcal A(f)$, strictly for nonzero separated supports since equality would require a linear dependence between the primitive and its reflection. Moving the same pulse to the right by $h$ multiplies its Laplace transform by $e^{-kh}$, so $C$ for that pulse tends to zero. The original action is translation invariant. **No single rescaling of $a$ can identify the normalized joined kernel with the optical comparison on all translates.** Treating the first as an amplitude and squaring it merely rescales the exponent. In the decoupled control with zero seam coupling $C=0$ both normalized kernels are identically one.

For a different construction take a finite, constant-free boundary space with $\mathcal A(x)=x^\top H x$, $H>0$. Normalize $\psi_f(x)\propto\exp[-2\mathcal A(x-f)/a]$ in $L^2(dx)$. The sum of the two costs equals $2\mathcal A(x-(f+g)/2)+\mathcal A(f-g)/2$. Thus $\langle\psi_f,\psi_g\rangle=P(f,g)$. This construction uses displaced profiles along the entire boundary with a chosen coefficient. It does not sew disjoint time intervals or explain why a detector should report the inner product as a probability.

## 5. Periodic check and restrictions

For period $T$ remove the constant and use the [36H convention](clock-proof.md) with physical frequencies $2\pi n/T$. If both supports lie inside $(0,T/2)$, away from both endpoints, the reflected cross kernel for $C$ is

$$
\sum_{m\in\mathbb Z}\frac1{\pi(x+y+mT)^2}
=\frac{\pi}{T^2}\csc^2\frac{\pi(x+y)}T .
$$

This follows by periodizing the regulated derivative kernel or by the sine product. Terms $m\ge0$ have the positive Laplace form. Terms $m\le-1$ have that form in $T/2-x,T/2-y$ with nonnegative shifts. The sign proof extends to the circle. A finite Fourier cutoff generally loses this structure since its truncated modes are not localized on either side. A finite **local** graph with the specified symmetric cut retains its positive sewing argument.

Thus a real positive space is available for one joining prescription. The reflected space measures correlations through a cut. Neither its construction nor the free numerical constant $a$ fixes a complex transition phase, an action quantum, or the extra [common geometry of flagged pulses](orthogonal.md).

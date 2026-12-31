# 40A · Why the formal filter fails and what smoothing costs

[Reader](budgetline.md) · [Main theorem](budgetline-proof.md) · [Checks](budgetline-check.md)

## Physical frequency is different from stretched frequency

Write $D(k)=\sqrt{72}H_k P(2\pi k)$ for the balanced transform in the proof and $g(s)$ for its inverse under $\int e^{iks}g(s)\,ds$. The constant makes $A=\int W|D|^2$. The dimensionless combined frequency of [39Z](retune-proof.md) is
$$
\mathcal E=\frac{4\pi}{A}\int_{\mathbb R}(1+\cosh s)|g'(s)|^2 ds
=\frac1A\left[2\int|kD(k)|^2\,dk+
\sum_{\pm}\int|(k\pm i/2)D(k\pm i/2)|^2\,dk\right].
$$
The first equality uses the derivative of physical time in the logarithmic coordinate. The second is Parseval with exponential weights. Dividing by the pulse duration restores angular frequency. Multiplying by $\hbar$ gives an energy measure for the field modes. It is no assertion of energy conservation by the instrument.

$H_k$ is analytic for $|\operatorname{Im} k|<2$ by its beta integral. For $0<a<1$ the filter $f_a(2\pi k-L)$ has an analytic branch in $|\operatorname{Im}k|<1/(2a)$ real on the real line. The reflected factor has the same strip. On every narrower closed strip the transforms decay exponentially times a polynomial. Moving the inverse transform contours past $\pm i/2$ therefore proves the identity and finite cost. The two real weights vanish at the gate edges and belong to $H^1_0$ after extending by zero. Compact smooth approximations converge in the derivative norm. This is access to the interval algebra, with no access to a drive outside the interval.

At $a=1$ the formal extremizer has simple poles at $k=L/(2\pi)\pm i/2$ for $L>0$. The reflected term has a different real part and cannot cancel them. Neither $H_k$ nor $k$ vanishes there. A contour displacement beyond a pole gives a nonzero derivative tail of magnitude proportional to $e^{-|s|/2}$ plus a strictly faster remainder. The weighted integral diverges. This explains the blank cost cells for the **frequency** column at $a=1$. The formula for the transition probability remains valid as a limit in the one-particle norm.

## Leading frequency price

Put $C_a$ as in the [main proof](budgetline-proof.md) and
$$
D_a=\int_{\mathbb R} e^{-y}|f_a(y+i\pi)|^2\,dy .
$$
For fixed $0<a<1$ the same change of variable $y=2\pi k-L$ as in the proof gives
$$
\mathcal E\sim \frac{L}{2\pi}\left(2+2D_a/C_a\right).
$$
Here are details. On $k>0$ the leading squared transform $|H_{k+i/2}|^2$ has the same high-frequency equivalent as $|H_k|^2$. The extra power of frequency in the energy integrals gives $L/(2\pi)$ compared to $A$. The shifted filter satisfies $|f_a(y+i\pi)|\le\cos(a\pi/2)^{-1/a} f_a(y)$, by bounding the modulus of $1+u e^{ia\pi}$ below by $(1+u)\cos(a\pi/2)$. This supplies the same polynomial times decaying majorant used for $A_0$. The negative half contributes only $O_a(e^{-2L})$ for the main unreflected transform by $f_a(y)\le e^y$. Its reflected copy has the same full squared frequency norm and is multiplied by $z=o(1)$, so its relative contribution vanishes by Cauchy–Schwarz.

For $a=1/2$, $C_a=1/3$, $D_a=1$, giving $\mathcal E\sim4\ell/\pi$ with $\ell=\log(1/d)$. For small fixed $a$,
$$
1\le D_a/C_a\le\cos(a\pi/2)^{-2/a}\to1 .
$$
Every such fixed $a$ reaches the leading success law. Taking $a$ small after the large-$\ell$ limit gives leading cost arbitrarily close to $2\ell/\pi$. Alternatively use a diagonal sequence of success and cost tolerances tending to zero. The finite comparison shows why taking $a$ small prematurely can hurt.

For the single balanced mode and one-to-zero operation this leading infimum is sharp. Its blank rate $\rho(1-\rho)\le d$ forces either $\rho\le d(1+O(d))$ or $1-\rho\le d(1+O(d))$. The latter has joint success at most $(1-\rho)^3=O(d^3)$ and cannot reach the leading law. In the former, [39Z §2](retune-proof.md#2-why-a-fixed-bank-cannot-evade-every-floor) gives $\mathcal E\ge\bar\omega\ge2\log(1/\rho)/\pi$ in unit-duration coordinates. This lower bound concerns this measurement class. The joint probability upper bound in 40A allows the full interval algebra. A general cost of arbitrary operations is unresolved.

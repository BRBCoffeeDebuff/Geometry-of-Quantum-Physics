# Classification for one continuous scalar message and several late settings

[Reader](lateefficiency.md) · [Checks](lateefficiency-check.md) · [Literature and protocol](lateefficiency-protocol.md)

## Common preparation

Use [56S](writtenpower-proof.md) with arbitrarily many orthogonal input shapes. In addition to the harmonic signal, the source displaces one fixed, unit-normalized independent Gaussian coordinate by $t(u)$ at action $u\ge0$ in calibrated units. This depends only on $u$, is continuous, vanishes at zero and is chosen before the setting. The total cost ratio for $u>0$ is $1+t(u)^2/(4u)$. At efficiency $\eta$ the goal is the off probability $c e^{-\eta u}$ with fixed $0<c<1$. The detector may be an arbitrary randomized function of the entire surface chosen separately at each setting. Require the same law in every input direction.

At fixed $u$ average over $J$ signed orthogonal input axes. The edge law differs from its blank law in total variation by at most $\sqrt{(\cosh(4u)-1)/J}/2$. Since the hidden scalar is the same for every direction, sending $J$ to infinity gives **exactly**

$$
 Q_\eta(t(u))=c e^{-\eta u},\qquad
 Q_\eta(z)=\int_{\mathbb R} w_\eta(x)e^{-(x-z)^2/2}\frac{dx}{\sqrt{2\pi}},
 \quad 0\le w_\eta\le1 .
$$

Here $w_\eta$ is obtained by averaging everything except that scalar under blank. Conversely such a reader may ignore all other information. This reduction does not hold for an arbitrary finite list of modes.

## Two rates with irrational ratio

Assume two efficiencies $\eta_1,\eta_2>0$ have irrational ratio. The $Q$ functions are entire by dominated convergence, are positive on the real axis and satisfy $|Q(x+iy)|\le e^{y^2/2}$. The common preparation is injective since the desired curve is strictly decreasing. Its real range contains an interval. On that interval
$\log(Q_1/c)/\eta_1=\log(Q_2/c)/\eta_2$.
Differentiating in the scalar argument and continuing gives equality of the scaled logarithmic derivatives as meromorphic functions. At a zero the residue would be a positive integer divided by the corresponding efficiency. The two residues cannot match, so both functions are zero-free.

For completeness let $L=\log Q$ be an entire logarithm real on the real line. On the circle of radius $R$ the real part is bounded above by $R^2/2$ and has mean $\log c$. Its absolute integral average is at most $R^2-\log c$. The positive Fourier coefficients of its real part are half the corresponding Taylor coefficients of $L$ times $R^n$. Letting $R$ grow forces every coefficient of degree above two to vanish. This is a simple case of [known entire-function rigidity](lateefficiency-protocol.md).

Hence $u=\alpha t^2+\beta t$ along the curve. Boundedness on **both** real rays rules out a negative quadratic or a nonconstant linear exponent for $u$. Thus $\alpha>0$. Reverse the coordinate sign if necessary so $t\ge0$, which also requires $\beta\ge0$. The only branch continuous from zero is

$$
 t(u)=\frac{2u}{\beta+\sqrt{\beta^2+4\alpha u}}\quad(u>0).
$$

For any additional setting the identity theorem gives $Q_\eta(z)=c\exp[-\eta(\alpha z^2+\beta z)]$ everywhere. This derivation needs no derivative of the encoder.

## Exact positivity condition

Set $r=1-2\eta\alpha$ and $b=\beta/(2\alpha)$. For $r>0$ Gaussian deconvolution gives

$$
 w_\eta(x)=\frac{c}{\sqrt r}\,
       \exp\left(\eta\alpha b^2-\frac{\eta\alpha}{r}(x+b)^2\right).
$$

This is unique by the likelihood transform as in [56R](extralight-proof.md). If $r\le0$ the probability density proportional to $w_\eta(x)e^{-x^2/2}$ would have variance $r$ by its moment generating function, impossible for a bounded weight of positive mean. Therefore feasibility for all $0\le\eta\le E$ is equivalent to

$$
 1-2E\alpha>0,\qquad
 \frac{c}{\sqrt{1-2E\alpha}}\exp(E\beta^2/(4\alpha))\le1.
$$

The largest efficiency is the most restrictive. The inverse response at zero efficiency is constant. The worst cost ratio over all positive powers is $1+1/(4\alpha)$, reached in the high-power limit. The largest possible $\alpha=(1-c^2)/(2E)$ requires $\beta=0$. Thus the optimal worst ratio is $1+E/[2(1-c^2)]$. It is 21.1005 at $c=0.99,E=0.8$. This is specific to one fixed hidden coordinate, a continuum of powers and unrestricted input directions. The maximizing source shift is proportional to the norm of the wave and is not differentiable as a function of the wave at zero. Taking $\beta>0$ makes it smooth there but raises the worst cost. At $c=1$ no finite displacement suffices and at $c=0$ a trivial reader works.

## A finite commensurate menu escapes

For settings $\eta=j E/n$, $j=1,\ldots,n$, put $b_n=\Phi^{-1}(c^{1/n})$ and

$$
 t_n(u)=\sqrt n\left[b_n-\Phi^{-1}\left((c e^{-Eu})^{1/n}\right)\right].
$$

Given $X\sim N(t_n(u),1)$ add an independent standard Gaussian vector $Y$ of dimension $n$. Then $Z_i=X/\sqrt n+Y_i-\bar Y$ are independent normals of mean $t_n(u)/\sqrt n$ and variance one by calculating their covariance. Set the off probability to $c^{1-j/n}$ if the first $j$ coordinates are all at most $b_n$ and zero otherwise. Its expectation is the target. As $u\to\infty$ the cost ratio tends to $1+E/2$ by the Gaussian tail, incompatible with the full-interval condition. This is an existence example, with no optimality claim for the menu. A stochastic mixture of these settings will generally differ from a single physical attenuation at the mean efficiency.

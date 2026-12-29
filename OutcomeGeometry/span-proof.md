# 35C · An error of cubic order and two explicit positive spectra

[Reader version](span.md) · [Prior work, subtractions and protocol](span-protocol.md)

## A local bound from the missing tails

Let $\mu_i$ be finite positive action measures on $(0,\infty)$ of common mass $A$ with finite first moments $E_i$ (energy divided by the chosen action unit). Define

$$
 C_i(t)+iS_i(t)=\int_0^\infty e^{i\omega t}d\mu_i(\omega),\qquad
 D_i^2(t)=2(A-C_i(t)).
$$

Time orientation is chosen so the sine is positive in this transform. In the calibrated coherent model the translated overlap is $\exp(C_i-A+iS_i)$. The argument $S_i$ here is unwrapped. Assume $C_1=C_2$ on $[-T,T]$. Set $F=C_1-C_2$, $Q=S_1-S_2$, $q=|t|/T<1$. Then

$$
 Q(t)=-\frac{2t}{\pi}\int_T^\infty\frac{F(u)}{u^2-t^2}\,du .
$$

Indeed in the upper half plane use the damped transform of the finite signed difference with factor $e^{-\epsilon\omega}$. Its imaginary part at height $\epsilon$ is the conjugate Poisson integral of $F$ with kernel $(t-u)/[\pi((t-u)^2+\epsilon^2)]$. Pair the terms at opposite $u$ before integration. The paired kernel is integrable at infinity. This identity follows by applying the kernel to a single cosine by contour integration, then integrating the measure by absolute convergence of the paired kernel for fixed positive height. At $|t|<T$ the gap removes the pole. Let the height decrease to zero by dominated convergence. No density or global square-integrability of $F$ is required.

Differentiate at zero. The first moments give $Q'(0)=E_1-E_2$. Subtraction, as in the standard dispersion relation, yields

$$
 Q(t)-t(E_1-E_2)=-\frac{2t^3}{\pi}\int_T^\infty\frac{F(u)}{u^2(u^2-t^2)}\,du .
$$

Using $|F|\le2A$ and integrating the kernel gives

$$
 |Q(t)-t(E_1-E_2)|\le\frac{4A}{\pi}(\operatorname{atanh} q-q).
$$

At equal energy the leading bound is $4Aq^3/(3\pi)$. The plus-rate difference is at most $e^{C_1(t)-A}|Q(t)|/2$ since sine is 1-Lipschitz. Near the boundary the displayed bound diverges. The trivial cap $|Q|\le2A$ always applies. Matching only action permits linear error. On the whole real axis the [uniqueness argument](delays-proof.md) still holds.

## A pair that attains the cubic order

Set $A=T=1$, frequency in inverse window lengths. Let

$$
 g(\omega)=\frac{1}{Z}\left(\frac{\sin(\omega/6)}{\omega/6}\right)^6,\quad Z=33\pi/20,\qquad \omega>0.
$$

Its cosine transform $B(u)$ is nonnegative, supported on $[-1,1]$, and $B(0)=1$. To check the constant, the even power before normalization is the characteristic function of the sum of six independent uniforms on $[-1/6,1/6]$. The density of the sum is $3M_6(3u+3)$ for the sixfold convolution $M_6$ of the unit interval indicator. The value $M_6(3)=11/20$ follows from the alternating binomial formula for the density. Fourier inversion gives $Z=3\pi M_6(3)$ and $B(u)=M_6(3u+3)/M_6(3)$. The value at either endpoint is zero.

Write

$$
 J_a(t)=\int_{-1}^1\frac{B(v)}{(a+v)^2-t^2}\,dv,\qquad
 b=\frac{J_2(0)}{J_3(0)}\simeq2.306409838324 .
$$

Take the two action densities, plus sign first,

$$
 g(\omega)\left(1\pm\frac{\cos(2\omega)-b\cos(3\omega)}{1+b}\right).
$$

Both are nonnegative and decay at least as fast as a constant times $\omega^{-6}$ at infinity. Their cosine transforms are $B$ plus or minus

$$
 \frac{B(t-2)+B(t+2)-b B(t-3)-b B(t+3)}{2(1+b)}.
$$

This change vanishes on the **closed** interval $[-1,1]$. Thus the actions agree, as do the second moments by differentiating twice. The first-moment equality follows from the choice of $b$ and the slope formula. The spectra define physical positive-frequency wave labels in the assumed signal space by taking square roots of the densities. For real fields use conjugate negative-frequency components in the ordinary real representation, without counting the action twice.

Inside the window $Q(t)=-2t[J_2(t)-bJ_3(t)]/[\pi(1+b)]$. The coefficient of $t^3$ is strictly negative. In fact for $0<t<1$, the ratio $J_a(t)/J_a(0)$ is the average of $1/[1-t^2/(a+v)^2]$ against the density proportional to $B(v)/(a+v)^2$. Changing $a$ from 3 to 2 both increases the integrand and tilts the density toward smaller $v$, where that integrand is larger. The tilt factor $[(3+v)/(2+v)]^2$ is decreasing. The covariance of decreasing functions is nonnegative by averaging their paired differences on two independent samples. The same strict comparison applies to the coefficient $(a+v)^{-2}$ of $t^2$ in the integrand. Hence the cubic order is necessary. No optimality is claimed for the constant in the upper bound.

## What finite spectra change

Compact spectral support makes each cosine transform entire. Equality on an interval forces equality everywhere by the identity theorem. But truncating the spectra at $L$ changes any transform by at most $2\cdot6^6/(5ZL^5)$ and each first moment by at most $2\cdot6^6/(4ZL^4)$. These estimates follow by integrating the density envelope. They show why exact and approximate agreement differ. If exact action and energy are needed after truncation, replace each missing tail by a single line with the removed mass and its mean frequency. Each repaired spectrum has bounded support and its transform changes by at most twice the tail mass. There is no common fixed band as $L$ increases.

## Checks

[Code](span.py) · [Predictions](span-data.csv) · [Spectra](span-spectrum.csv) · [Plot samples](span-curve.csv) · [Plot code](span_plot.py) · [Convergence](span-grid.csv) · [Controls](span-controls.csv) · [Short delays](span-bounds.csv)

One route evaluates the spline and its principal-value integral by subtracting the value at the pole and integrating the constant term exactly. The other integrates the positive spectra directly with composite Gauss–Legendre quadrature. At cutoff 1,536 and order 16 the maximum discrepancy of real or imaginary parts over the chosen settings is below $10^{-12}$. The energy tail bound is $8.1\times10^{-10}$ per wave, larger than the numerical difference between them. These are deterministic checks. The integral proof gives the equalities. The coefficient is defined by integrals, not by a rounded decimal.

The unbalanced control $b=0$ preserves the same distance window but gives an energy difference near .10076 and a much larger 1.918 point plus contrast. It fails the equal-energy condition. Shifting $b$ by .01 also fails it. At the frozen matched setting the two phases at .85 are .24876649 and .25304667. With independent bounded scores the two-sided tail of the mean difference is at most $2e^{-nu^2}$ for $n$ launches per wave. The [design](span-test.csv) uses $u=|\Delta|/2-.0001$ for the preselected contrast. A small observed difference can refute the specified setup only after including calibration uncertainty and the finite-band correction.

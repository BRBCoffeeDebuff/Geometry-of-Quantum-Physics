# 38E · Energy of one template bounds the loss of its quarter turn

[Reader](budget.md) · [Overlap and precedents](budget-protocol.md) · [Independent tests](budget-check.md)

## 1. Result

Let $I=(0,L)$ with center $m=L/2$. Take a unit real $L^2$ function $u$ supported in its closure. Use the unitary Fourier transform with negative exponent and full-line quarter turn $J$ with multiplier $-i\,\mathrm{sgn}\,\omega$. Define
$$
\mathcal E(u)=\int_{\mathbb R}|\omega||\widehat u(\omega)|^2d\omega,\qquad B=L\mathcal E(u),\qquad r_*=\|1_I Ju\| .
$$
This is the physical angular frequency moment of a unit input **label**. Its signed mean field has Fourier amplitude $\sqrt\hbar(i\omega)^{1/2}\widehat u(\omega)$, so its energy is $\hbar\mathcal E(u)$. A time rescaling preserves $B$. For finite $B$ and any unit real $v$ supported in the same interval,
$$
r=|(Ju,v)|\le r_*,\qquad
\boxed{\frac{4}{\pi} r_*\operatorname{atanh}r_*+
   \frac4L\mathcal E((t-m)u)\le B .} \tag{1}
$$
For the two orthonormal shapes of [38D](filters-proof.md) and fixed exponential sensitivity $0<\lambda\le1$, let $d$ be the probability of reporting nonblank on vacuum. If $L\mathcal E(u)\le B_0$, solve $y\tanh y=\pi B_0/4$ with $y\ge0$. Then
$$
d\ge\frac{\lambda}{2}(1-r)\ge \frac{\lambda}{1+e^{2y}} . \tag{2}
$$
We do not need to bound the energy of $v$. For a measured centered energy one may replace $B_0$ in the equation for $y$ by an upper bound on $B-4\mathcal E((t-m)u)/L$. Neither finite inequality claims an optimal constant at every budget.

At large budget the **rate** is sharp. Let $d_*(B_0)$ be the infimum over eligible pairs and effects of 38D with the first template's budget at most $B_0$. The same result holds if both are independently limited by $B_0$. At fixed sensitivity,
$$
\lim_{B_0\to\infty}\frac{-\log d_*(B_0)}{B_0}=\frac{\pi}{2} . \tag{3}
$$

## 2. The identity behind the bound

Take $u$ smooth with compact support inside the interval. Define $x=\log(t/(L-t))$, $a=dt/dx=t(L-t)/L$, and $U(x)=\sqrt{a}\,u(t(x))$. The map is unitary. Let $D=-i\partial_t$ and $S=\mathrm{sgn}(D)=iJ$. By the [interval identity](filters-proof.md), $1_I S1_I$ becomes the multiplier $\tanh(\pi\xi)$ in $x$. The first-order expression
$$
A=-i(a\partial_t+a'/2)=(L/4)D-(t-m)D(t-m)/L
$$
becomes $-i\partial_x$. Notice the factor one half. It is required by the square-root change of measure. Since $Au$ is supported inside, evaluation of $\langle Su,Au\rangle$ in the two coordinates yields
$$
\boxed{\int \xi\tanh(\pi\xi)|\widehat U(\xi)|^2d\xi=
\frac L4\mathcal E(u)-\frac1L\mathcal E((t-m)u).} \tag{4}
$$
Indeed, $\langle Su,Du\rangle=\mathcal E(u)$. In the centered term use the transform of $t-m$ as $i\partial_\omega-m$. Differentiating the sign produces a delta at zero multiplied by $\omega$, hence zero. Equivalently integrate by parts separately on each frequency half-line, with zero boundary term there. What remains is exactly the second positive energy. This is a Fourier proof of the [conformal energy subtraction](budget-protocol.md) in the present coordinates.

For any zero-extended $u$ of finite energy the identity extends by density. Compress the support slightly about the center, then mollify inside. Dilations near one and mollification converge in the full-line $H^{1/2}$ norm. Multiplication by $t-m$ with a smooth cutoff covering the interval is bounded in that norm. Applying (4) to differences makes the transformed sequence Cauchy in the nonnegative weighted norm on the left as well as ordinary $L^2$. Thus (4) passes to the limit without separate endpoint conditions.

Now $r_*^2=\int\tanh^2(\pi\xi)|\widehat U|^2d\xi$. For $0\le z<1$ the function
$$
f(z)=\sqrt z\,\operatorname{atanh}\sqrt z=\sum_{j=0}^\infty z^{j+1}/(2j+1)
$$
is increasing and convex. With the probability density $|\widehat U|^2$, Jensen gives $\pi$ times the left side of (4) at least $f(r_*^2)$. This proves (1). Projection and [38D, Eq. 1](filters-proof.md) give (2). Since $y\sim\pi B_0/4$ at large budget, (2) gives the upper limit in (3). The argument requires no fermion dynamics or measurements of a modular Hamiltonian.

## 3. Matching construction with two smooth templates

Set $L=1$ by dilation. Let $G_\sigma(x)=(\sigma\sqrt\pi)^{-1/2}e^{-x^2/(2\sigma^2)}$. Use the normalized real cosine and sine parts of $G_\sigma e^{ikx}$ as $U,V$. They are orthogonal by parity and their pre-normalization squared norms are $(1\pm e^{-k^2\sigma^2})/2$. Pull them back by dividing by $\sqrt a$. Both physical templates are smooth and flat at the endpoints for each finite $k,\sigma>0$.

Write $p_k(\xi)=(\sigma/\sqrt\pi)e^{-\sigma^2(\xi-k)^2}$. The interval multiplier and parity give
$$
r=\frac{\int\tanh(\pi\xi)p_k(\xi)\,d\xi}{\sqrt{1-e^{-2k^2\sigma^2}}}\quad(k>0).
$$
The numerator is positive. The denominator is at most one, hence
$$
1-r\le\int(1-\tanh(\pi\xi))p_k(\xi)\,d\xi
\le 2\exp[-2\pi k+\pi^2/\sigma^2]. \tag{5}
$$
For $\sigma=k^{-1/4}$ the correction in the exponent is $o(k)$.

To control the **physical** cost of both templates it suffices to use $\mathcal E(u)\le\|u'\|_2$ by Cauchy–Schwarz and normalization. Put $h=1/a=2+2\cosh x$. Then
$$
\|u'\|_2=\|hU'+\tfrac12 h' U\|_{L^2(dx)} .
$$
The term from differentiating the carrier has norm $(4+o(1))k$. In detail, the normalized opposite trigonometric function has norm ratio tending to one, and $\|(h-4)G_\sigma\|_2=O(\sigma^2)$. Also $\|h G'_\sigma\|_2=O(1/\sigma)$ and $\|h'G_\sigma\|_2=O(\sigma)$, by scaling $x=\sigma z$ under the Gaussian. The same estimates apply to $V$. Thus both budgets are at most $(4+o(1))k$. For any fixed $0<\epsilon<1$ take $k=(1-\epsilon)B_0/4$. At sufficiently large budget these templates qualify. The attaining effect of 38D and (5) give the lower limit in (3) on sending $\epsilon$ to zero. No physical implementation of the exact effect with finite switching work is implied.

A fixed-width family has a larger energy cost. For fixed $\sigma$, the leading mean frequency divided by $k$ tends to $\int hG_\sigma^2 dx=2+2e^{\sigma^2/4}$, by the ordinary-profile Fourier expression in the [checks](budget-check.md). This exceeds four. Narrowing toward the middle matters for the sharp rate.

## 4. How this differs from the earlier gate

[26G](../Fields/quiet-proof.md) starts with a current smear $f$ supported in the interval. Its two norms weight Fourier power by $|\omega|$ on opposite frequency halves and the excitation frequency has numerator weighted by $\omega^2$ on one half. Here the normalized shape is an $L^2$ label, and its budget uses one power of $|\omega|$ over both halves. A half derivative changes these weights but generally destroys compact support. Moreover 26G constrains the thermal population ratio of the normalized oscillator. In the current notation that ratio is $(1-r)/(1+r)$, whereas the optimized unit-sensitivity **binary** response is $(1-r)/2$. Their leading logarithms agree. Substituting one calibration for the other at finite cost is unjustified.

If duration is unrestricted, dilation reduces the frequency of any given trial pair without changing the overlap. Without the energy constraint the rapid-oscillation sequence defeats a duration-only floor. Without the binary law an effect can always remain blank. Even under that law an unrestricted companion $Ju$ can capture the full turn. Thus (2) tests a particular causal response model and its calibrations. The underlying sharp-rate inequality is already a result about ordinary real waves.

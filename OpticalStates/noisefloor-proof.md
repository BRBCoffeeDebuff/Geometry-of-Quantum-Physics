# 42S · A necessary noise floor and a separate obstruction at short times

[Explanation](noisefloor.md) · [Closest results](noisefloor-protocol.md) · [Numerical checks](noisefloor-check.md)

## 1. Assumptions and the easy direction

Use the [42R conventions](pairweyl-proof.md). For every real smooth compact test $h$, propose
$$
 \Phi(h)=\exp[-A(e^{iah}-1)/(2a^2)-s A(h)/2],
 \qquad W(h)W(g)=e^{-i\kappa\sigma(h,g)}W(h+g),
 \qquad \sigma(h,g)=\int h g'.
$$
Here $a>0$, $\kappa>0$, $s\ge0$ and
$$
 A(h)=\int_{\mathbb R}|\omega||\widehat h(\omega)|^2\,\frac{d\omega}{2\pi}
 =\frac1\pi\int_{u<v}\frac{|h(u)-h(v)|^2}{(v-u)^2}\,du\,dv .
$$
The frequency transform uses $e^{-i\omega t}$. Use dimensionless readings and a fixed time unit. The variance $(1+s)A$ requires $1+s\ge\kappa$ by the uncertainty relation applied to a unit mode and its Hilbert transform (or approximants by compact tests).

At $s\ge\kappa$, multiply the vacuum characteristic function by the ordinary classical characteristic of the pairs and the remaining Gaussian. This gives a state by the positive matrix product rule on every finite list of Weyl labels. Equivalently average phase translations of the vacuum by random real linear functionals, allowing distributions. This gives exactly the threshold **within this displacement class**. Every such mixture obeys $|\Phi(h)|\le e^{-\kappa A(h)/2}$. For $s<\kappa$ this fails for a growing flat region of height $2\pi/a$ with a bounded cost of the phase, as shown below. Displacements need not be unitarily implementable in vacuum Fock space. At $a=0$ the limiting law is purely Gaussian with criterion $1+s\ge\kappa$. The tests below depend on $1/a$.

## 2. A shift test for arbitrary states

Assume any state with the proposed characteristic. It is regular on each line by continuity, also on the dense family of Weyl translates in its cyclic representation. Write $W(tg)=e^{itG}$ and $\Omega$ for the cyclic state vector. The classical law determines this marginal spectral measure. For fixed bounded Lipschitz compact tests, the pair contribution to $\log M_g(\lambda)=\log\langle e^{\lambda G}\rangle$ is
$$
 \frac1{\pi a^2}\int_{u<v}
 \frac{\cosh(\lambda a(g(u)-g(v)))-1}{(v-u)^2}\,du\,dv .
$$
This follows by truncating the Poisson intensity and passing to the limit. The integrand is bounded by a constant times the integrable squared increment kernel, also for twice the tilt, giving uniform integrability. Add $s\lambda^2 A(g)/2$. Piecewise smooth tests throughout can be reached by smoothing at fixed scale before passing to any large-scale limit. Uniform Lipschitz and support bounds at that scale give convergence of all the integrals.

By the Weyl relations $G W(h)=W(h)(G+2\kappa\sigma(h,g))$. Apply Cauchy–Schwarz to $e^{\lambda G/2}\Omega$ and $W(h)e^{-\lambda G/2}\Omega$. The shift and the finite moments justify the exponential cancellation on these vectors. Choosing the sign and using evenness gives
$$
 \kappa|\lambda\sigma(h,g)|\le -\log|\Phi(h)|+\log M_g(\lambda).
 \tag{1}
$$
The real exponential is a mathematical test of a fully specified law. Measuring a rare-event moment without a tail bound would be unsafe.

## 3. Evaluate the rates exactly

For $L>0$ write $\ell=\log|t|$ and choose
$$
 g(t)=\min(L,\max(0,L-\ell)),\quad
 h(t)=\frac{x}{a}\mathbf1_{t>0}\max(0,\min(1,\ell+1,L+1-\ell)).
$$
Take the continuous extensions at zero. Then $\sigma=-(x/a)L$. Use $x>0$, $0<y=\pi a\lambda<\pi$, $z=y/\pi$. Multiply (1) by $\pi a^2/L$.

In log radii separated by $u>0$, the pair measure without its constant has kernels
$$
 k_-(u)=\frac{e^{-u}}{(1-e^{-u})^2},\qquad
 k_+(u)=\frac{e^{-u}}{(1+e^{-u})^2}
$$
on equal and opposite rays, respectively, by direct substitution. There are two equal-ray choices and two possible radial orders on opposite rays. The opposite-ray term for $h$ integrates over the log radius of its positive argument with weight $2\int_0^\infty k_+=1$. The plateau gives the length $L$, with bounded end corrections. On one ray the set of nonzero increments at lag $u$ has length at most $2(1+u)$ and the phase difference is bounded by $x\min(1,u)$. Integration against $k_-$ costs $O(1)$. Thus
$$
 \lim_{L\to\infty}-(\pi a^2/L)\log\Phi(h)=1-\cos x+s x^2/2.
$$
At $x=2\pi$ this also proves the displacement obstruction in §1.

For $g$ both rays contribute identically. Its nonnegative drop $d$ at lag $u$ is at most $u$ and $\int d\,d\ell=uL$ by averaging the length of overlap with $[0,L]$. For $F(d)=\cosh(zd)-1+s(zd)^2/2$, convexity gives $F(d)\le d F(u)/u$. Hence $\int F(d)\,d\ell/L\le F(u)$, with equality in the limit by the interior ramp. The majorant times either kernel is integrable for $z<1$. Therefore
$$
 \lim_{L\to\infty}\frac{\pi a^2}L\log M_g(\lambda)
 =2\int_0^\infty (k_-+k_+)F(u)\,du
 =y\tan(y/2)+s y^2/2 .
$$
Indeed $2(k_-+k_+)=4\sum_{m\ge1,\ m\ {\rm odd}}m e^{-mu}$. Integrating the hyperbolic term gives $4\sum_{m\ {\rm odd}} z^2/(m^2-z^2)=\pi z\tan(\pi z/2)$ by logarithmic differentiation of the cosine product. Its quadratic term gives the Gaussian coefficient.

The left side of (1) scales to $\kappa xy$. Hence
$$
 \boxed{\displaystyle s\ \ge\
 \sup_{x>0,\ 0<y<\pi}
 \frac{2[\kappa xy-1+\cos x-y\tan(y/2)]}{x^2+y^2}.}
$$
For every positive $\kappa$ this is positive by $x=2\pi$ and small $y$. It is bounded above by $\kappa$ by $2xy\le x^2+y^2$. At $\kappa=1$, $(2\pi,2)$ gives .43476997 and $(5.695,1.98)$ gives .44513929. These evaluations suffice, independent of global optimization. Direct Taylor bounds through degree 24 on $\cos(2\pi-5.695)$ and on sine and cosine at .99 with $3.14159265358979<\pi<3.14159265358980$ suffice for the lower figure .445139. Any strict violation occurs already at finite $L$.

**Loss check.** For nominal vacuum attenuation $0<\eta\le1$ the hypothesized output is $\chi_a(\sqrt\eta h)e^{-(1-\eta)\kappa A(h)/2}$. Rescale the labels by $1/\sqrt\eta$ to test at $\kappa/\eta$ with $s=(1-\eta)\kappa/\eta$. At $\kappa=1$ the last rounded point excludes every $\eta>(1-2xy/(x^2+y^2))/(1-.4451392949905)\simeq .68421$ (use the exact bound above at the boundary). Smaller positive transmissions are undecided by this point. At zero transmission only vacuum remains. A physical attenuation channel always maps valid input states to valid output states. This comparison concerns an attempted prescription for an invalid input.

## 4. Local normality excludes every exact law with fixed positive jump size

In the vacuum representation the one-particle test vector for $h_r(t)=h(t/r)$ is proportional to $r\widehat h(-r\omega)$ on the positive half-line of measure $\omega\,d\omega/\pi$. It has constant norm and tends weakly to zero as $r\downarrow0$, since the norm on every bounded frequency range tends to zero. The coherent vector matrix elements of $W(h_r)$ therefore tend to those of $e^{-\kappa A(h)/2} I$. This follows by normal ordering, with each linear pairing against a fixed vector tending to zero. Density and the unit operator bound give weak operator convergence.

The tests all lie in a fixed bounded interval for small $r$. A normal functional there has the same limit by ultraweak convergence on bounded sets. But $\Phi(h_r)=\Phi(h)$ identically. Equality to vacuum for every $h$ is impossible. Even if the variances match, the fourth cumulant of the pairs is strictly positive for nonconstant $h$ by the cosine expansion. This proves failure of local normality independently of algebraic positivity and without assuming a finite total energy. It specializes a [known scaling principle](noisefloor-protocol.md).

## 5. A bound for measurements of finite energy pulses

Take $\kappa=1$ and the reference free Hamiltonian $H=\hbar\,d\Gamma(\omega)$ above vacuum. Let $f$ be the normalized mode of $h_r$. Weighted Cauchy–Schwarz on the annihilated variable in each particle sector, summed and extended by mixing, gives
$$
 \langle N_f\rangle \le \langle H\rangle\|\omega^{-1/2}f\|^2/\hbar
 =\frac{r\langle H\rangle}{\hbar}\frac{\int h^2}{A(h)} .
$$
The equality uses Parseval and real $h$. The probability outside that mode's vacuum is at most its mean number. Trace distance from vacuum is at most the square root of this probability by purification. Thus any score in $[-1,1]$ on the mode differs from vacuum in mean by at most $2\sqrt{\langle N_f\rangle}$. The product $r\langle H\rangle/\hbar$ is dimensionless. Ancillas and occupation of unmeasured modes cannot improve the bound. It applies to a finite total energy pulse, leaving a separate question about energy **per unit time**.

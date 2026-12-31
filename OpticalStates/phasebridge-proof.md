# One midpoint, a phase law and the exceptional cyclic processes

[Reader](phasebridge.md) · [Checks](phasebridge-check.md) · [Literature and protocol](phasebridge-protocol.md)

## The strip comparison

Take nonzero frequency $k$ and orthonormal real sine and cosine on a period. A section is $x\in\mathbb R^2$, in units $\sqrt{\text{action}\times\text{time}}$ in [33G's normalization](../ActionScale/boundary-proof.md). The cost across depth is $\int(|x'|^2+k^2|x|^2)\,dy$. At distances $s,t>0$ from the two ends $x,z$, its minimizer is

$$
 m_{s,t}(x,z)=A x+B z,\qquad
 (A,B)=\frac{(\sinh kt,\sinh ks)}{\sinh k(s+t)}.
$$

This solves $x''=k^2x$. A stationary Ornstein–Uhlenbeck process in each coordinate with mean factor $e^{-ks}$ and stationary variance $a/(4k)$ has this conditional mean. Multiplying its two Gaussian transition densities and completing the square gives conditional variance $a\sinh(ks)\sinh(kt)/(2k\sinh(k(s+t)))$ per component. This is the bridge of the [37S kernel](seam-proof.md) weighted by $\exp(-D/a)$. In the usual Euclidean oscillator convention with kinetic coefficient $1/2$ the exponent uses $a=2\hbar$. Neither composition nor the mean fixes $a$. A real classical Gaussian process has exactly the same auxiliary statistics.

## Circle theorem

Identify the plane with $\mathbb C$. Let $Z_y=R U_y$, $|U_y|=1$, with stationary uniform angle and $R>0$ fixed. Require a stochastically continuous homogeneous Markov semigroup invariant under rotations and complex conjugation. Rotational invariance makes each transition multiplication by a random unit complex number with law $\mu_t$ independent of current angle. The Markov property makes consecutive multipliers independent. Their Fourier coefficients are real by conjugation. Composition and continuity imply

$$
 c_j(t)=\int e^{ij\theta}\,d\mu_t(\theta)=e^{-\lambda_j t},\quad
 \lambda_j=\lambda_{-j}\ge0,\quad\lambda_0=0 .
$$

Indeed every coefficient is a square at half the time and cannot vanish by repeated halving. Assume for **one** $h>0$ that $E[U_h\mid U_0,U_{2h}]=(U_0+U_{2h})/(2\cosh kh)$. We classify the solutions without assuming a transition density.

Rotate the first endpoint to one and write $X,Y$ for the two independent steps. Multiply the conditional identity by $(XY)^{-n}$ and integrate. For every integer $n$ this gives

$$
 2\cosh(kh)c_{n-1}(h)c_n(h)=c_n(h)^2+c_{n-1}(h)^2,
 \qquad |\lambda_n-\lambda_{n-1}|=k.
$$

The sign is significant. In particular $\lambda_1=k$. This is the Fourier counterpart of the [scalar polynomial calculation](phasebridge-protocol.md). Conversely either sign gives
$c_{n-1}(s)c_n(t)=A c_n(s+t)+B c_{n-1}(s+t)$ by substituting the exponentials. Trigonometric polynomials determine finite measures on the circle, proving the conditional mean for **every** pair $s,t$.

If the slopes never turn for positive indices, $\lambda_n=k|n|$. Summing the Fourier series gives the Poisson kernel relative to uniform angle,

$$
 \frac{1-r^2}{1-2r\cos\theta+r^2},\qquad r=e^{-kt}.
$$

It is positive and mixes to uniform. This is also the law of a Cauchy displacement of scale $kt$ read modulo $2\pi$. For the position process $E[Z_s\overline{Z_0}]=R^2e^{-ks}$. Set $R^2=a/(2k)$ to match both component covariances of the Gaussian. For one component the variance is $R^2/2$, but its fourth moment is $3R^4/8$ instead of $3R^4/4$.

## What stops a downward slope?

Suppose the first turn is at $m\ge1$, so $\lambda_{m+1}-2\lambda_m+\lambda_{m-1}=-2k$. Using the cosine product formula,

$$
 \lim_{t\downarrow0}\frac1t\int (1-\cos\theta)(1+\cos m\theta)\,d\mu_t
 =k+\tfrac12(\lambda_{m-1}+\lambda_{m+1}-2\lambda_m)=0 .
$$

Since $1-\cos(2m\theta)=2(1-\cos m\theta)(1+\cos m\theta)$ and $1-\cos m\theta\le m^2(1-\cos\theta)$, this forces $\lambda_{2m}=0$. All steps now lie on the $2m$-th roots of unity. The angle modulo that subgroup never changes. Evenness and periodicity force $\lambda_n=k\,\mathrm{dist}(n,2m\mathbb Z)$. Ergodicity on the full circle excludes every such turn.

Each exceptional law exists. On $\mathbb Z/(2m)$ take the inverse discrete Fourier transform of $-\lambda$ as the first row of a circulant generator. Its sum is zero. The cyclic second difference of $\lambda$ is $2k(\delta_0-\delta_m)$. At nonzero index $j$ the corresponding off-diagonal jump rate is $2k(1-(-1)^j)/(2m(2-2\cos(\pi j/m)))\ge0$. This also covers the two-state flip at $m=1$.

Angular Brownian motion matched at order one has $\lambda_n=kn^2$ and fails already at order two. At $k=0$ the midpoint rule forces all circle modes constant in depth. The Gaussian strip then has the free Brownian bridge limit with variance $ast/[2(s+t)]$ but no normalized translation-invariant stationary distribution of the free real coordinate. A fixed radius or a fixed fluctuation scale must enter separately.

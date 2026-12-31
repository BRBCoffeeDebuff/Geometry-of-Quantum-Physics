# 40Q · A family of clocks from one boundary

[Reader](sheettime.md) · [Sources and fixed design](sheettime-protocol.md) · [Reproduction](sheettime-check.md)

## The measured variable

Use [40P's Fourier convention](pairtime-proof.md). At fixed total angular frequency $E$, let the second port's fraction be $r=a+wz$, with $0<z<1$. Take a normalized wave $G(z)=\sqrt w\,g(a+wz)$, zero outside, possibly with values in a memory space. At a given total the measured delay $u=t_y-t_x$ has scaled coordinate $k=Ewu$ with density $\|\widehat G(k)\|^2$ for the unitary Fourier transform. The shift $a$ contributes only a phase. This follows by integrating over common time. If the shape depends on total, apply the formulas at each total and average over its spectral law. No measurement of both individual frequencies and times on the same pair is needed. Scale covariance is unnecessary.

Write $H(z,y)$ for the harmonic extension into $y>0$, where $y$ now denotes smoothing depth. In Fourier variables $H$ has multiplier $e^{-y|k|}$. At each $k$, completing the square in $\int_0^\infty (\|H_y\|^2+k^2\|H\|^2)dy$ in Fourier coordinates shows that this minimizes stretch among fillings with that trace. This yields two observable identities
$$
\begin{aligned}
\int_{y>0}\|\nabla H\|^2 dz\,dy &= \mathbb E|k|,\\
\int_{\mathbb R}\|H(z,h/2)\|^2 dz &= \mathbb E e^{-h|k|} = S_h .
\end{aligned}
$$
The first identity allows infinity by frequency truncation. Also $(1-S_h)/h\uparrow\mathbb E|k|$ as $h\downarrow0$ by monotone convergence. The second holds for any normalized wave. The **entire** parallel line is required, including portions outside the projection of the spectral band. For a physical rate $\gamma$ set $h=\gamma/(Ew)$. The real clock reports $e^{-\gamma|u|}$, so the same measured delay sample can probe many depths, with correlated errors. One depth for every $E$ would instead require a total-dependent rate.

The standard calculation uses the positive Poisson kernel
$$
S_h=\iint_{[0,1]^2}\frac{h}{\pi(h^2+(z-z')^2)}
\,\operatorname{Re}\langle G(z),G(z')\rangle\,dz\,dz'.
$$
At fixed spectral density the maximum for **every** depth occurs when the vectors are nonnegative multiples of the same unit vector. This follows by pointwise Cauchy–Schwarz, with equality almost everywhere because the kernel is strictly positive. Absence of a timing penalty requires alignment even of the unobserved components. Distinct totals can have different common vectors. The calculation also applies to mixed states by purification.

## Known absolute-delay bounds

With $w=1$ and $a=0$, $\mathbb E|k|\ge 2\lambda_1$, where $\lambda_1\simeq1.157774$ is the first eigenvalue of the restricted whole-line $|D|$ on $(-1,1)$ with zero exterior data. This is the Rayleigh quotient after rescaling to unit width. The first eigenfunction gives equality. Using the square root of the Dirichlet box Laplacian instead would give $\pi$, a different operator. The triangular wave below already beats that number.

For RMS error $\sigma_r$ around any chosen fraction, at fixed total,
$$
\sigma_r E\,\mathbb E|u|\ \ge\ 2(|a'_1|/3)^{3/2}\simeq0.395801 .
$$
Here $a'_1$ is the first negative zero of the Airy derivative. Apply [the known preparation inequality](sheettime-protocol.md) with absolute first and quadratic second moments, after extension by zero. Equivalently scale the expectation of $|k|-\partial_k^2$ and use its even ground state $\mathrm{Ai}(|k|-|a'_1|)$. An uncentered delay costs at least as much as an optimally centered one. The constant is sharp as an infimum even inside the physical interval for an interior target. Approximate the full-line ground state in the form norm by smooth compactly supported fraction amplitudes, then compress them around the target. Smooth cutoff converges in the weighted quadratic term by domination and in the half-derivative term by smooth density and uniform multiplier bounds for cutoffs dilated by factors above one. The product is unchanged by compression. Equality on the finite interval is impossible, since the inverse Fourier transform of the exponentially decaying Airy state is analytic and nonzero. For a spread of totals, averaging the conditional bounds gives $\sigma_r\int E\,\mathbb E(|u|\mid E)\,d\mu(E)\ge0.39580$ by Jensen applied to the reciprocal square root of the conditional mean squared error. These are prior uncertainty inequalities expressed in the measured coordinates.

## Why the optimal gate costs an infinite mean

Return to $w=1$. For any common maximizer in 40P write $F=\bar K g$ and $g=F/(\lambda-P)$ with $\lambda>1.337$ by the [certificate](pairtime-bounds.csv). Its numerator extends to the line with Fourier multiplier bounded by one and supported on $[-B,B]$, $B=14.014$. Thus $\|F'\|_\infty^2\le B^3/(3\pi)$ by Cauchy–Schwarz and Plancherel. If the numerator vanished at both target edges, the distance to the nearer edge times this derivative bound would control its magnitude inside. Hence
$$
\|Pg\|^2\le\frac{B^3\,0.1^3}{36\pi(\lambda-1)^2}<0.216 .
$$
But $\bar K\le I$ implies $\|Pg\|^2\ge\lambda-1>0.337$. At least one edge therefore has a nonzero jump in $g$. This proof does not assume uniqueness, a sign choice or a lower bound from sampled wave values.

For the piecewise analytic wave extended by zero, let $J_j$ denote the jumps at the four possible edges $r_j$. Integration by parts gives $\widehat g(k)=\sum_j J_j e^{-ikr_j}/(ik\sqrt{2\pi})+O(|k|^{-2})$. The off-diagonal oscillatory integrals $\int_1^R e^{ikd}dk/k$ are bounded for each nonzero $d$. Therefore
$$
\int_{-R}^R |k|\,|\widehat g(k)|^2dk
=\pi^{-1}\sum_j|J_j|^2\log R+O(1).
$$
This diverges at every positive total, so the physical mean also diverges in the two bands. A finite experimental window cannot prove divergence. Smooth compactly supported profiles approximate any maximizer in norm, with scores converging by boundedness and finite means for each. There is no strict loss in the supremum from requiring a finite but unspecified mean. Conversely a bounded mean cannot approach this optimum arbitrarily closely. The common support and uniform Fourier tail bound from the mean give precompactness in $L^2$ by the translation criterion. A limit would maximize with finite mean by lower semicontinuity.

For a check let $g(r)=\sqrt3(1-|2r-1|)$ on $[0,1]$. Its transform has magnitude $\sqrt{3/(8\pi)}\,\operatorname{sinc}^2(k/4)$ with $\operatorname{sinc}x=\sin x/x$. The mean is $12\log(2)/\pi$, since two integrations by parts reduce $\int_0^\infty\sin^4 x\,dx/x^3$ to $\int_0^\infty(\cos 2x-\cos 4x)dx/x=\log 2$. The omitted mean above $R$ is at most $96/(\pi R^2)$.

## A bounded witness without a spectral shape fit

Set $a=.35$, $w=.10$ and use the full high band. Then $h\ge1/2$. Under a persistent perfect label, after tracing memory the two half-intervals have no cross terms. On either interval of length $1/2$ the positive kernel has row sum maximized at its midpoint, at most
$$
U_0=\frac2\pi\arctan\left(\frac{1}{4h}\right)\ \le\ \frac2\pi\arctan(1/2).
$$
The Schur test bounds the norm by that row sum. It applies to either half with arbitrary inner shape or mixture. Combining by their weights costs no factor two. Zeroing the late scores only reduces this upper bound. The argument requires a label surviving in degrees of freedom ignored by the timing instrument. Recombining them coherently changes the measurement.

Let the projector onto the total band and full target interval succeed with probability at least $1-\epsilon$, $\epsilon=0.0004$, and require the normalized projected state to have the label property. The gentle bound here follows directly by projecting a purification. Its overlap with the normalized projection is at least $\sqrt{1-\epsilon}$, so every $[0,1]$ effect changes in expectation by at most $\sqrt\epsilon$. This covers coherent leakage. The score is at most 0.315168 after upward rounding, before instrument bias.

For a normalized flat amplitude of width $l$ integration gives
$$
C_l(h)=\frac{2}{\pi}\left[\arctan(l/h)-\frac{h}{2l}\log(1+l^2/h^2)\right].
$$
For a flat full interval with relative scalar overlap $c$ of the two half labels including phase, the answer is $C_{1/2}+\operatorname{Re}c\,(C_1-C_{1/2})$. The full coherent case decreases in $h$ by the exponential representation. Its finite-window score is at least $C_1(\gamma/(13.986w))-e^{-10}>0.448125$. The cutoff error holds for **every** input, even with infinite mean. The test uses only these bounds. The flat-profile predictions illustrate the size of the effect.

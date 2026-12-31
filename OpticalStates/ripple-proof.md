# 42W · A sharp bound under discrete dilation and positive derivative reflection

[Plain explanation](ripple.md) · [Sources](ripple-protocol.md) · [Checks](ripple-check.md)

## 1. Domain and statement

Use the centered stationary real Gaussian field of [42V](doubler-proof.md), continuous from Schwartz tests into $L^2$, with covariance distribution $C(t-u)$, and assume invariance under $h(t)\mapsto h(t/b)$ for one $b>1$. Thus $C(bt)=b^{-2}C(t)$ in distributions. Require
$$
 -\int_{t,u>0}\overline{h(t)}C(t+u)h(u)\,dt\,du\ \ge0
 \tag{1}
$$
for all smooth compactly supported positive-time tests. The minus sign comes from reflecting a derivative. For Gaussian fields this suffices for full reflection positivity by [42M §2](reflection-proof.md). The covariance conclusions also hold if the field is non-Gaussian and (1) holds, without a converse for higher functions.

Apart from the zero field the spectral measure is absolutely continuous, $d\nu=P(\omega)d\omega/(2\pi)$. Fix a reference rate $\omega_*>0$ and put $L=\log b$. Write $P(\omega)=|\omega|R(x)$ with $x=\log(|\omega|/\omega_*)$. Let $\bar R$ be the mean of $R$ over one period in $x$. Then
$$
 \boxed{\displaystyle
 \sup_x\left|\frac{R(x)}{\bar R}-1\right|
 \ \le\ \epsilon_b=2\sum_{n\ge1}{\rm sech}\left(\frac{\pi^2 n}{L}\right) .}
 \tag{2}
$$
Equality is attained. At $b=2$, $\epsilon_2=0.00000261948111\ldots$. Thus $|V(h)-\bar R A(h)|\le\epsilon_2\bar R A(h)$ for every test. No filter assumption is needed at this step. The earlier filter argument supplies Gaussianity when it was not given.

## 2. Positive rates and the contact term

On $t>0$ the distribution $D=-C$ has a positive Hankel kernel by (1). It has the representation
$$
 D(t)=\int_{[0,\infty)} e^{-\lambda t}\,m(d\lambda).
 \tag{3}
$$
Here are details avoiding an extra distributional boundedness assumption. Smooth by $D_\delta(t)=\iint D(t+v+w)\rho_\delta(v)\rho_\delta(w)\,dv\,dw$ for a smooth nonnegative unit mass supported in $(\delta,2\delta)$. Translates of this test give a continuous positive Hankel kernel, bounded for each fixed $\delta$ by the variance of $\rho_\delta$ using stationarity and Cauchy–Schwarz. [Widder's theorem](ripple-protocol.md) represents it as a positive Laplace integral on the real axis. Boundedness as $t\to\infty$ excludes all negative rates. For every $t>0$, $D_\delta(t)$ is bounded uniformly as $\delta\downarrow0$ by its average against a smooth probability test supported in $(t/2,t)$, using monotonicity and distributional convergence. Thus the measures have uniformly bounded mass on compact sets. Take a vaguely convergent subsequence on $[0,\infty)$. At each $t>0$ the tail beyond $K$ is bounded by $e^{-Kt/2}D_\delta(t/2)$. This proves (3) pointwise for the limit and in distributions by local boundedness. Laplace uniqueness makes the representing measure unique.

Scaling gives $m(bE)=b^2m(E)$, eliminating an atom at zero. In particular the mass of $[\omega_* b^j,\omega_* b^{j+1})$ is a constant times $b^{2j}$. Define
$$
 P_m(\omega)=\int_0^\infty\frac{2}{\lambda}
             \frac{\omega^2}{\lambda^2+\omega^2}\,m(d\lambda) .
 \tag{4}
$$
The tails converge by the geometric mass estimate. The symbol is continuous away from zero, nonnegative and scales as $P_m(b\omega)=bP_m(\omega)$, hence $P_m=O(|\omega|)$. For a finite range of rates the inverse transform of each integrand is $(2/\lambda)\delta_0-e^{-\lambda|t|}$. Take the limit as a distribution using the bound by $P_m$ in frequency. Off zero it agrees with $C$ by (3) and evenness. **We have never integrated the divergent delta coefficients separately.**

Any remaining difference is an even distribution supported at zero. It must be a finite sum of derivatives of delta with even order. The only derivative with scaling degree two is the first derivative, which is odd. Thus the difference vanishes, even with just a single dilation. This excludes hidden contact corrections. Conversely every positive $m$ with the stated scaling and finite mass on a fundamental rate interval gives a valid covariance by (4), with (1) equal to the integral of squared Laplace transforms. It clusters in auxiliary time by absolute continuity and the Gaussian law.

## 3. A positive average on a log-frequency circle

Let $y=\log(\lambda/\omega_*)$, and let $M$ be the pushforward of $m(d\lambda)/\lambda^2$. This is a positive $L$-periodic measure. Equation (4) gives
$$
 R(x)=\int_{\mathbb R}{\rm sech}(x-y)M(dy),\qquad
 \bar R=\frac{\pi}{L}M([0,L)).
$$
The normalized profile is a probability mixture of translations of
$$
 K_L(x)=\frac L\pi\sum_{j\in\mathbb Z}{\rm sech}(x-jL)
 =1+2\sum_{n\ge1}{\rm sech}(\pi^2 n/L)\cos(2\pi n x/L).
$$
For the Fourier coefficient integrate the sum over one period. The transform of sech at $q$ is $\pi/{\cosh(\pi q/2)}$, obtained by $u=e^{2x}$ and the Euler beta integral. This is the [known Lorentzian Mellin calculation](ripple-protocol.md). Absolute convergence justifies the series. The triangle inequality gives (2) and a point mass in one period aligns all positive harmonics at its location. For $\bar R=1$ this example has $\lambda_j=\omega_* b^j$ and $m=\sum_j(L/\pi)\lambda_j^2\delta_{\lambda_j}$. Its Euclidean spectrum has no atoms.

Every Fourier coefficient of the smoothing kernel is nonzero. Consequently exact data identify the normalized measure on the circle by uniqueness of Fourier coefficients. Noise in harmonic $n$ is amplified by $\cosh(\pi^2 n/L)$. For a profile containing **only** $1+a\cos(2\pi x/L)$ the normalized underlying density relative to uniform must be $1+a\cosh(\pi^2/L)\cos(2\pi y/L)$. The exact condition is $|a|\le{\rm sech}(\pi^2/L)$. The 30% case of 42V fails. Even $a=2\times10^{-6}$ fails at doubling despite falling below the general bound, since it has no supporting higher harmonics.

## 4. Which geometry is recovered?

The symbol $\psi(z)=P_m(\sqrt z)$ has the complete Bernstein form $\int z/(z+u)\,\rho(du)$ where $\rho$ is the pushforward of $2m(d\lambda)/\lambda$ by $u=\lambda^2$. The required integrability $\int(1+u)^{-1}\rho(du)<\infty$ follows from the same geometric estimates. By [the generalized string extension theorem](ripple-protocol.md) it is the minimum boundary energy of a local extension, with depth $s$ and a positive, possibly singular weight $B(ds)$,
$$
 \inf_{H(\cdot,0)=h}\left[
 \int |\partial_s H|^2\,dt\,ds+
 \int\!\int |\partial_t H(t,s)|^2dt\,B(ds)\right].
$$
Use the string domain and endpoint conventions of that theorem. The usual constant density $B(ds)=\bar R^2 ds$ gives $P=\bar R|\omega|$ by elementary minimization at each frequency. Nonconstant $R$ excludes a constant density in these coordinates. The uniqueness is in the canonical string convention, not a physical reconstruction of spacetime. In particular, replacing the flat two-dimensional metric by a conformal factor alone leaves ordinary two-dimensional Dirichlet energy invariant and cannot generate these ripples.

## 5. Continuation can magnify the difference

With the interpretation in [42M §3](reflection-proof.md) the one-particle space is $L^2(m)$, damping multiplies by $e^{-t\lambda}$ and the real-time two-point function uses $e^{-it\lambda}$ integrated against $m$. The density argument for the Laplace images applies unchanged because of exponential damping and geometric mass bounds. The ordinary smooth case has $m(d\lambda)=\bar R\lambda\,d\lambda/\pi$. No photon number spectrum follows just from drawing a geometric progression of oscillator frequencies.

Real-time clustering fails at the sharp point-mass example. A frequency test isolating a single atom yields a nondecaying oscillation. Even a compact time test with nonzero value of its transform at one atom suffices by the atom argument in [42V](doubler-proof.md). Smooth narrow bumps approximating the point mass in each logarithmic period recover real-time clustering and approach the same bound uniformly, since $K_L$ is continuous on the circle. Thus clustering in real time excludes the maximizer but does not improve the supremum. Whether these reconstructed fields can equally describe **local** wave propagation or the same linear readings as their Euclidean boundary is a further physical question.

# 33G · One temporal boundary, one real phase operation and one quadratic action

[Picture](boundary.md) · [Literature](boundary-protocol.md) · [Earlier radiation integral](../Receivers/memory-sky.md)

## What is fixed

Take one real forward channel with measured amplitude $v(t)$ in units $\sqrt{\mathrm{power}}$, so energy is $\int v^2\,dt$. One realization is a right-moving vacuum plane pulse with fixed polarization, normalized per reference cross section. A lossless transmission line with voltage divided by the square root of its impedance also works. The nondispersive wave is $v(t-z/c_0)$ at distance $z$ with speed $c_0$. A change in $z$ translates the history. The physical field propagation has already been specified.

Begin with real smooth compact pulses of zero integral and write $f(t)=\int_{-\infty}^t v(s)\,ds$. Piecewise smooth continuous primitives with square-integrable derivatives and compact support follow by approximation. Transform with $\hat f(\omega)=\int f(t)e^{-i\omega t}\,dt$. Action here is the positive sum of modal energy divided by positive angular frequency, with both Fourier signs counted in the real Parseval convention. It is distinct from the signed spacetime integral of the classical electromagnetic Lagrangian. With no part at zero frequency,

$$
\mathcal A(f)=\int_{\mathbb R}\frac{|\hat v(\omega)|^2}{|\omega|}\frac{d\omega}{2\pi}
=\int_{\mathbb R}|\omega|\,|\hat f(\omega)|^2\frac{d\omega}{2\pi}.
$$

For a compact pulse with nonzero integral the first expression diverges logarithmically at zero. The positive box control in [the table](boundary-infrared.csv) gains about $\log(10)/\pi$ per added low-frequency decade. Finite energy alone is insufficient. The primitive has units $\sqrt{\mathrm{action}}$. The same formulas apply to independent channels by summing orthogonal modes only after a physical mode decomposition is supplied.

## A minimum and its conjugate

For an auxiliary coordinate $y>0$ measured in time units minimize

$$
\mathcal D(F)=\int_{\mathbb R}\int_0^\infty\bigl(|F_t|^2+|F_y|^2\bigr)\,dy\,dt,\qquad F(t,0)=f(t).
$$

Use the homogeneous finite-energy space with the boundary constant fixed by the chosen trace. Complete the square for each nonzero temporal frequency with $k=|\omega|$ and $a(y)=\widehat F(\omega,y)$,

$$
\int_0^\infty(|a'|^2+k^2|a|^2)\,dy=k|a(0)|^2+\int_0^\infty|a'+ka|^2\,dy .
$$

The endpoint at infinity vanishes since the individual mode is in $H^1$ for almost every $k>0$. Parseval, or first a dense smooth subclass and then closure, gives a unique minimizer up to the already fixed constant. It has $a(y)=e^{-ky}\hat f(\omega)$. Thus $\min\mathcal D=\mathcal A(f)$. The Poisson kernel $y/[\pi(t^2+y^2)]$ generates this harmonic extension. Both future and past enter it. It is an elliptic boundary problem, with no second physical clock. This is the [known extension formula](boundary-protocol.md).

Let $J$ have Fourier multiplier $-i\operatorname{sgn}\omega$ on the real boundary space modulo the zero mode. Reality is preserved, $J^2=-I$, and $J$ commutes with translations. It maps cosine to sine and sine to minus cosine at each positive frequency. The harmonic extension $G$ of $J f$ obeys $G_t=-F_y$ and $G_y=F_t$. Therefore

$$
\det\frac{\partial(F,G)}{\partial(t,y)}
=F_t^2+F_y^2,\qquad
\mathcal A(f)=\int_{\mathbb R} f(t)(J f)'(t)\,dt.
$$

The first equality makes the action the area of the map with multiplicity. The second follows directly from the Fourier multiplier of $\partial_t J$. Equivalently with $\sigma(f,g)=\int f g'\,dt$, $\sigma(f,Jg)$ is a positive symmetric inner product. The squared distance between two histories is $\mathcal A(f-g)$. This provides a positive geometry, conditional on the chiral boundary pairing $\sigma$ and the phase convention. It does not derive an ensemble on histories or a detector coupling. There is no single common shift of time for all frequencies.

The energy of $f_b(t)=a f(t/b)$ is $a^2 E/b$ while $\mathcal A(f_b)=a^2\mathcal A(f)$ for $b>0$. This follows by changing both sheet coordinates by the same factor. Translation leaves both functionals invariant. The height change is the classical continuous rescaling obstruction in another form.

## No disjoint-interval sum

By the [fractional Sobolev identity](boundary-protocol.md), or by integrating $|1-e^{i\omega h}|^2/h^2$ over $h$ to obtain $2\pi|\omega|$,

$$
\mathcal A(f)=\frac1{2\pi}\iint\frac{|f(t)-f(s)|^2}{(t-s)^2}\,dt\,ds .
$$

For two nonnegative primitives $f,g$ with disjoint separated supports and positive integrals, the polarized inner product is

$$
B(f,g)=\frac{\mathcal A(f+g)-\mathcal A(f-g)}4
=-\frac1\pi\iint\frac{f(t)g(s)}{(t-s)^2}\,dt\,ds<0 .
$$

Thus the complete action cannot be a sum of independent interval contributions. It cannot be the integral of any density of a finite time jet of $f$ or $v$ vanishing on vacuum, since such an integral would be additive on disjoint smooth supports. An arbitrary fixed memory horizon fails too if there is a larger silent gap and no state survives that gap. A causal instrument retaining the previous history is not ruled out.

For the example $f(t)=(1-|t-1|)_+$ and $g(t)=f(t-D)$, let $a=(1,-2,1)$ and $L(x)=x^2\log|x|$ with $L(0)=0$. The [logarithmic voltage kernel](../Receivers/memory-sky.md) follows from the inverse Fourier multiplier of $1/|\omega|$ after removing the constant using zero pulse area. Since $f''$ has weights $a_i$ at integers 0 to 2, integrate by parts in the two variables using $\partial_t\partial_s L(t-s)/2=-\log|t-s|-3/2$. This gives

$$
B(D)=\frac1{2\pi}\sum_{i,j=0}^2 a_i a_j L(D+i-j),\qquad
B(0)=\frac{4\log 2}{\pi},\qquad
\mathcal A(f\pm g)=2B(0)\pm2B(D).
$$

The expression extends to touching edges at $D=2$ by continuity. As $D\to\infty$, $B(D)\sim-1/(\pi D^2)$ since each triangle has integral one. Values at $D=3$ give $B(3)=-.0401361\ldots$. The sign difference survives translating the receiver downstream.

## Reproducible checks

The [solver](boundary.py) integrates the real logarithmic kernel against the exact piecewise-linear autocorrelation of the two voltage boxes. A separate positive-frequency calculation uses $\hat f=e^{-i\omega}(\sin(\omega/2)/(\omega/2))^2$. Beyond frequency $K$ the missing isolated action is at most $8/(\pi K^2)$ using $|\hat f|\le4/\omega^2$. For two pulses multiply by four. This cutoff bound does not cover quadrature error. At $K=2048\pi$, increasing the Gaussian quadrature order on each interval of length $\pi$ from 8 to 28 reduces a [delay-three error](boundary-check.csv) from $2.88\times10^{-6}$ to $4.61\times10^{-8}$. The first value alone exceeds the cutoff bound because of quadrature. The 28-point checks pass $10^{-6}$ including both held-out delays.

The [discrete minimum](boundary-grid.csv) uses squared nearest-neighbor differences on a rectangle with zero outer boundaries and half-weight horizontal edges along the prescribed base. A discrete sine transform diagonalizes the horizontal difference operator. For angle $\theta$ the vertical recurrence is $a_{j+1}-2a_j+a_{j-1}=4\sin^2(\theta/2)a_j$. The solution vanishes at depth $M$ and is proportional to $\sinh((M-j)\kappa)$ with $\kappa=2\operatorname{arsinh}(\sin(\theta/2))$. The base flux gives the minimized sum. Direct bond summation on a small grid agrees within $10^{-10}$. Perturbing an interior value by .2 costs exactly $4(.2)^2=.16$ since the first variation vanishes. Varying the width at fixed mesh, then refining at width 128 and depth 64, gives final relative errors below .046%. The independent [phase FFT](boundary-phase.csv) verifies the sign, $J^2$ and the boundary area for three harmonics. The quarter-period delay of the fundamental fails. Grid rows carry no statistical confidence.

## One optical decision

Normalize both components by the same amplitude so that isolated $\mathcal A/\hbar=1$. An ideal coherent field has Poisson photon number of mean $\mathcal A/\hbar$ in the full measured mode space. Under independent uniform efficiency .8 and Poisson background .005, the two means are $.005+1.6(1\pm B(3)/B(0))$. This is the conventional prediction. It assumes a phase-stable displacement, photon counting and access to the relevant spectrum. A classical spectrometer can independently check the quadratic integrals. A classical intensity-only Poisson counter with matched local power expectation would give equal means. Neither result selects an interpretation of quantum theory.

Use $n=65536$ independent trials per sign at delay 3. Let the estimate be reversed minus same-sign counts divided by $n$, including every trial. Reject equal underlying means if it exceeds .05, assuming additional bias at most .005 in each Poisson mean. The following sampling guarantee requires each actual mean to be at most two, as for the additive comparator and predicted alternative. For a centered difference of two independent count sums, the log moment generating function in either direction at $t>0$ is bounded by $4n(e^t-1-t)$ since $e^{-t}-1+t\le e^t-1-t$. For a mean deviation $m>0$ take $t=\log(1+m/4)$. With $m=.04$ or $.145529\ldots-.06$, respectively, [the calculated risks](boundary-test.csv) are at most $2.13\times10^{-6}$ and $1.44\times10^{-26}$. Seed 3307001 generates illustrative counts only. Without an independent mean cap there is no uniform precision claim for this fixed difference threshold at arbitrarily high equal intensity.

Finite spectral acceptance and a gate ending before the detector memory has decayed can dominate this comparison. Calibrate the source spectrum, sign control, flux response, losses, dark events, background fluctuations, number resolution and recovery before using the thresholds. An unverified filter changes the predicted action and may even change the contrast's sign. The operational target is an integrated mean. No local detector density or discrete action law was inferred.

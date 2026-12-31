# 27E · Equivalence and instability of mean clock data

[Physical picture](range.md) · [Precedents](range-protocol.md) · [Numerical checks](range-test.md)

## 1. The observations

A preparation is a finite ensemble of two-component envelopes $X(t)$, with mixture weights absorbed by multiplying each column by its square root. Assume unit energy and a finite second moment in time. The same matrices describe pure one-excitation amplitudes and their mixtures with an assumed flat, ideal time readout. Collect both polarizations. Write

$$
 \mu=\int t\,\operatorname{tr}(X^\dagger X)\,dt,\quad
 Y(\omega)=\frac1{\sqrt{2\pi}}\int X(t)e^{i\omega t}\,dt,\quad
 W(\omega)=Y(\omega)Y(\omega)^\dagger .
$$

The Fourier integral is understood in the square-integrable sense. The entries of $W$ are integrable. Frequency is angular detuning in inverse time, a positive physical carrier being added where stated. The means are relative to the same entrance clock. The frequency derivative of $Y$ is square integrable. Define

$$
 C_j(d)=\int\operatorname{tr}[\sigma_j X(t)X(t+d)^\dagger]\,dt
       =\int e^{i\omega d}\operatorname{tr}[\sigma_j W(\omega)]\,d\omega .
$$

The equality is Plancherel with the displayed sign convention. These functions are continuous and $C_j(-d)=\overline{C_j(d)}$. They are the three integrated polarization correlations of [27D](lag-proof.md#which-correlations-survive), now at real lags. No single realization of a path is assumed.

For a stationary lossless network $U(\omega)$ with bounded continuous derivative, the mean after the network is

$$
 \mu_U=\mu+\int\operatorname{tr}[Q_U(\omega) W(\omega)]\,d\omega,
 \qquad Q_U=-iU^\dagger U' .
$$

Indeed time multiplication becomes $-i\partial_\omega$. The product rule and unitarity give the identity. Differentiating $U^\dagger U=I$ shows $Q_U$ is Hermitian, with time units. A pure delay $U=e^{i\omega d}$ adds $d$. The sign would reverse with the opposite transform convention. The mean formula and rotated addition of delay operators are [established precedents](range-protocol.md#small-claims-and-prior-overlap).

## 2. Precisely what is visible

**Finite delay budget.** Fix $D>0$ and allow finite cascades of constant unitary polarization rotations and pure delays of one polarization by any $d\ge0$ relative to the other, with sum at most $D$. Known common delays can be removed in the comparison. Two preparations give identical means after every such device if and only if they have the same $\mu$ and the same three $C_j(d)$ for $0\le d\le D$.

For sufficiency apply the [lag update](lag-proof.md#which-correlations-survive) to continuous shifts, replacing sums over time by integrals. The only lags that enter the polarization at the next clock step are differences of previous path delays, bounded by their sum. The identity part of any lag matrix cancels from polarization. More explicitly, if the preceding network has transfer $V=\sum_r A_r e^{i\omega r}$, its delays $r$ lie between zero and the preceding budget. A subsequent delay along $n$ depends on the expectation of $V^\dagger\sigma_n V$. This matrix is traceless at every frequency and a finite sum of exponentials at lags $r-r'$. Its three Pauli coefficients therefore require only the listed correlations.

For necessity the bypass yields $\mu$. Single delays determine the integrated polarization $C(0)$. At lag $0<d<D$ use first a delay $d$ along $s n$ for $s=\pm1$, and then a delay $b$ along a perpendicular axis $m$, $0<b\le D-d$. If $M_s$ is the final mean, then

$$
 \frac{2}{b}\left[M_s-\mu-\frac d2(1+s C_n(0))\right]-1
 =\operatorname{Re}C_m(d)+s\operatorname{Im}C_{n\times m}(d).
$$

This follows by the two-projector expansion in [27D](lag-proof.md#measuring-the-list). Three cyclic choices and both signs recover the complex triple. Continuity supplies the endpoint $D$. A small $b$ amplifies errors, so this is an exact-data statement. At $D=0$ only the initial mean matters. With unbounded $D$, Fourier uniqueness gives the full traceless spectral matrix almost everywhere.

**All stationary lossless filters.** If we further allow scalar dispersive all-pass responses, equality for all the above networks and all scalar resonances below is equivalent to equality for **all** differentiable unitary filters with bounded derivative. The precise data are $\mu$ and the whole matrix $W$ almost everywhere. Sufficiency follows from the mean formula. For necessity only its trace remains. Set $\gamma>0$ and scan the center $\nu$ of

$$
 U_\nu(\omega)=\frac{\omega-\nu-i\gamma}{\omega-\nu+i\gamma}\,I,
 \qquad Q_\nu=\frac{2\gamma}{(\omega-\nu)^2+\gamma^2}\,I .
$$

This has unit modulus and a pole below the real axis. In the convolution convention the impulse response is $\delta(t)-2\gamma\,1_{t>0}e^{-(\gamma+i\nu)t}$ times $I$, so this test is causal. The kernel in the means has Fourier transform $2\pi e^{-\gamma|d|}$ with the unnormalized transform, obtained by integrating the two simple poles or transforming the exponential back. It is never zero. Equality of means at every center forces the trace difference to vanish by Fourier uniqueness. Such resonances have memory and do not count as finite delay plates. For a pure two-component amplitude, $W$ has rank at most one, so its trace already equals the Euclidean norm of its three spectral Stokes components. The extra scalar tests matter for general mixtures.

**Limitation.** The data are equivalence classes for a specified statistic. Even all stationary means omit spectral phase beyond its contribution to $\mu$. For example take one fixed polarization and a real even Gaussian spectrum. Multiplying by $e^{i\alpha\omega^2}$ leaves $W$ unchanged and adds zero mean because the derivative is odd. The temporal second moment increases by $4\alpha^2\int\omega^2\|Y\|^2d\omega$ by differentiating the spectrum. The histograms therefore differ.

## 3. Exact scans, finitely many readings and frequency positivity

If spectra have a common finite lower edge, translate that edge to zero. The transform of each difference of spectral Stokes densities extends continuously to the boundary of the upper half-plane and holomorphically inside, by dominated convergence and exponential damping. A zero boundary interval permits Schwarz reflection and then identity on the whole connected domain. Fourier uniqueness gives equality of the densities. Thus for this support condition **any** nonzero continuous interval of lag data suffices for exact uniqueness. This is the familiar [one-sided spectrum argument](range-protocol.md#small-claims-and-prior-overlap). It supplies no accuracy guarantee.

On the unrestricted two-sided detuning line this implication can fail. Use two smooth compactly time-supported, orthogonally polarized packets whose supports are separated by a gap greater than $D$. A sign reversal on just the second packet leaves $\mu$ and every lag up to $D$ unchanged. A delay aligning the identical shapes followed by a diagonal delay distinguishes them perfectly. Strictly time-supported signals of this form cannot simultaneously have a lower spectral edge.

Even on a fixed positive frequency band, finitely many scalar mean settings cannot determine all the listed means on arbitrary mixtures. For $k$ queries take $k+1$ disjoint smooth real spectral shapes of unit norm supported strictly within the band. Mix them with equal weights. On shape $j$ use polarization state $(I+a_j\sigma_z)/2$. Each initial temporal intensity is even, hence has zero mean. Its frequency spectrum is fixed except for polarization. All $k$ queries give affine functions of the $a_j$. Around the unpolarized mixture there is a nonzero null direction within the positive states. The differing Stokes spectra are detected by some guide at any positive allowed budget by the preceding uniqueness argument. Freezing the branch of a deterministic adaptive experiment at $a=0$ gives the same obstruction. The result does not forbid inference using a finite-dimensional prior.

## 4. A bound uniform over arbitrarily many sections

Take units of the RMS width of a Gaussian intensity. With orthogonal input polarizations $H,V$ define the normalized amplitudes
$A(t)=g(t)H,\ B(t)=g(t-L)V$,
where $g=(2\pi)^{-1/4}e^{-t^2/4}$. Compare $(A+B)/\sqrt2$ to $(A-B)/\sqrt2$. Both start with mean $L/2$. For any allowed pure-delay guide with total delay at most $D\le L$,

$$
 |\mu_+-\mu_-|\le \int_0^D \exp[-(L-r)^2/8]\,dr .
$$

**Proof.** After a prefix with total relative delay $r$ let $a,b$ be the two propagated single packets. They remain orthogonal in the full time and polarization inner product. The next section of delay $d$ along a rank-one polarization projector $P$ adds $2d\,\operatorname{Re}\langle a,Pb\rangle$ to the mean difference. This equals $d\,\operatorname{Re}\langle a,(2P-I)b\rangle$. The reflection has norm one, acts at each time and commutes with scalar time weights. Thus for every $\lambda\ge0$ the absolute addition is at most

$$
 d\|e^{\lambda t}a\|_2\|e^{-\lambda t}b\|_2
 \le d\exp(\lambda r-\lambda L+2\lambda^2).
$$

Constant rotations preserve both weighted norms. Delaying one orthogonal polarization by $s$ increases the positive-weight norm by at most $e^{\lambda s}$ and cannot increase the negative-weight norm. The initial norms are $e^{\lambda^2}$ and $e^{-\lambda L+\lambda^2}$ by a Gaussian integral. Set $\lambda=(L-r)/4$. Summing the resulting bounds is a left endpoint sum for an increasing integrand, at most the displayed integral. No factor depends on the number of paths or plates. We have not proved optimality.

For an actual two-step test, delay $H$ by $m$ then the diagonal sum by $b$. The contrast is $b\exp[-(L-m)^2/8]$ by overlap. At $m=L$ it is exactly $b$ for any identical normalized pulse shapes. At $D=4,L=12$ the uniform upper limit is 0.000158772, whereas $m=12,b=1$ gives one.

## 5. Positive optical frequencies and instability

For an explicit positive-frequency control multiply the Gaussian spectrum $(2/\pi)^{1/4}e^{-\omega^2}$ by a smooth taper equal to one up to $|\omega|=4$ and zero past 5, and normalize. Use a carrier above 5 in inverse-width angular units and compensate its known phases in the delays. The squared spectral mass beyond 4 is $q=\operatorname{erfc}(4\sqrt2)$. Since the taper lies between zero and one, the overlap with the normalized tapered packet is at least $\sqrt{1-q}$ by comparing its first and second powers. This also holds for either sign preparation by orthogonality of the two polarizations.

Each delay contributes its size times an orthogonal projection conjugated by the preceding unitary. Hence the full operator of **added** time lies between zero and $DI$. A normalized pair differing by pure-state trace distance at most $\sqrt q$ has added means differing by at most $D\sqrt q$. This follows also by diagonalizing the difference of their two rank-one projectors, with nonzero eigenvalues $\pm\sqrt{1-|\text{overlap}|^2}$. The input sign contrast remains zero for both versions. The tapered result therefore costs at most $2D\sqrt q$ extra. The final bound is below 0.000160. No exact photon localization or negative-frequency carrier is required.

For a stronger instability statement, fix **one** smooth band-limited envelope of finite temporal second moment, on a positive optical band. Let $L$ grow at fixed $D$. At any prefix of length $r\le D$, the part of the early packet after $(L+r)/2$ has norm no larger than its initial tail after $(L-r)/2$. A shift of size $s$ can move the boundary by at most $s$ and rotations preserve the integrated norm at each time. Similarly the part of the late packet before that cut has norm bounded by the initial unshifted envelope's tail before $-(L-r)/2$. Split the reflection inner product at the cut and use Cauchy–Schwarz on each half. The total contrast is at most $D$ times the sum of the two initial tail norms beyond $\pm(L-D)/2$, which tends to zero. The aligning guide still gives contrast one. Thus arbitrarily small uniform errors in all short-guide means can hide an order-one change in a longer test. This statement permits increasing input separation and comparison length. It gives no impossibility for a fixed finite pulse family with known separation bounds.

The tests distinguish information in a wave from the time assigned to a single event. None infers a spatial shortcut or selects a hidden path.

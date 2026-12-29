# 39W · A two-component counterexample and a strictly local obstruction

[Reader](twoaxis.md) · [Prior results](twoaxis-protocol.md) · [Finite-coupling calculation](twoaxis-check.md)

## 1. Which quarter turn fits?

Use the free chiral line, time in pulse durations, action in $\hbar$ and energy in $\hbar/\tau$. Take the [39U](recognize-proof.md) real profile $f(t)=\sqrt{210}\,t(1-t)(2t-1)$ on $I=(0,1)$, zero elsewhere. Use $D_\pm$ of multiplier $(\pm i\omega)^{1/2}$, $J$ of multiplier $-i\,\mathrm{sgn}\,\omega$ acting as multiplication by $i$ in the one-particle space. The inner product is linear in its second argument. Put
$$
A=\|D_+^{-1}f\|^2=35/(48\pi),\quad V=\|D_-f\|^2=35/(2\pi),
\quad v=D_+^{-1}f/\sqrt A,\quad u=D_-f/\sqrt V.
$$
The incoming photon is in $v$. Set $e=-i v$, $h=-i u$, $r=\langle e,h\rangle=1/\sqrt{AV}$, $c=\sqrt{1-r^2}$ and $h=r e+c s$ with $s$ orthogonal to $e$. Rephasing leaves the photon ray unchanged. Use real probe weights
$$
g_1(t)=-\int_0^t f(w)\,dw/\sqrt A,\qquad g_2(t)=f(t)/\sqrt V .
$$
Both belong to $H^1_0(I)$ because the integral of $f$ vanishes. The ratio of the multipliers $D_-\partial_t^{-1}$ and $D_+^{-1}$ is $|\omega|/(i\omega)$, so $D_-g_1=e$ and $D_-g_2=i h$. Thus the [38K](meter-proof.md) observables are
$$
X_e=a_e+a_e^\dagger,\quad Y_h=i(a_h^\dagger-a_h),\quad
[X_e,Y_h]=2irI_{\rm op}.
$$
Independently $\int g_1g_2'=1/\sqrt{AV}$ by parts. The ratio of this symplectic area to the product of the vacuum standard deviations is $r\simeq0.8795$. Both variances are one. The harmonic extension of each real weight gives these norms via its Dirichlet energy, as in [38I](windows-proof.md). No physical extra coordinate is required.

For the whole-mode control take $h=e$. The exact second weight would be $Jg_1$. A compact nonzero real weight and its Hilbert transform cannot both be compact. Otherwise their combination with relative phase $i$ is compact and has a Fourier transform vanishing on a half line. That entire transform must vanish everywhere. This control changes the accessible algebra.

## 2. What the two probes do

Let $p,q$ be dimensionless momenta in a pure Gaussian product $\psi$, independent standard normals in its probability density. The conjugate positions have variance $1/4$. With coupling $k$, conserved momenta and suspended pointer dynamics, use the simultaneous unitary
$$
U=\exp[-ik(pX_e+qY_h)]=D(d),\qquad d=k(qh-ipe),
$$
fiberwise, with $D(d)=\exp(a^\dagger(d)-a(d))$. A product of two ordered interactions requires its compensating joint pointer phase. The cross response of [38K](meter-proof.md) is included. Project the probes onto $(p-i\epsilon q)\psi/\sqrt2$, $\epsilon=\pm1$. These states are normalized and orthogonal. A coherent first-excitation measurement is an extra physical resource. The yes operator on the field is
$$
K_\epsilon=\mathbb E_{p,q}[(p+i\epsilon q)D(d)/\sqrt2].
$$
To first order this is $-ik(X_e+i\epsilon Y_h)/\sqrt2+O(k^3)$ on finite-particle vectors, by Gaussian moments and Taylor expansion with finite third absolute moments of the generator on those vectors. On the photon the expression multiplying $-ik/\sqrt2$ is
$$
(1+\epsilon r)\Omega+\sqrt2(1-\epsilon r)|2_e\rangle
-\epsilon c |1_e1_s\rangle .
$$
The [finite calculation](twoaxis-check.md) proves that at $k=1/5$, $\epsilon=+1$, the conditional mean total number is below 0.105 at strictly positive probability. Thus [39V](remains-proof.md) really needs its restriction on the coupling.

**Commuting control.** Keep $X_e$ and replace $Y_h$ by any one linear quadrature commuting with $X_e$. Its label has real overlap with $e$. Subtract that multiple of $e$ to leave an orthogonal spectator. At fixed $x=X_e$ the whole operation on spectator vacuum and probes is a vector multiplier $g(x)$, with the incoming photon supplying $x$. The integration by parts in [39V §2](remains-proof.md#2-an-independent-count-in-the-incident-mode) with overlap one gives conditional mean $1+\int x^2\|g'\|^2d\gamma/p_{\rm yes}$ in $e$. The same calculation holds for the Gaussian probes after any bounded pointer projection. Commutation with this particular incident quadrature matters.

**Whole-mode control.** At $r=1$, $d_e=k(q-ip)$. In polar coordinates $p+iq=i d_e/k$, so the weight has angular order $+1$. The displacement matrix element from level $n$ to $m$ has angular order $m-n$. Only $m=n-1$ survives for plus and $m=n+1$ for minus. The relevant radial factors from the vacuum and one photon follow from $D(d)|1_e\rangle=(a_e^\dagger-\bar d_e)|d\rangle$. Integrating against the exponential law of $|d_e|^2$ of mean $2k^2$ gives
$$
p_+=2k^2/(1+k^2)^4,\quad d_+=0,\qquad
p_-=4k^2(1-k^2)^2/(1+k^2)^6,\quad d_-=p_+,
$$
where $p_\pm$ and $d_\pm$ are the photon and blank signal probabilities. At $k=1$ the minus one-to-two amplitude integrates to zero. Conditioning on it is undefined. At $k=0$ neither signal occurs.

## 3. Why no bounded interval instrument can do it exactly

**Statement.** On this same outgoing free line, let the normalized input be $X_e\Omega$ for any unit quadrature label from a real weight supported in a bounded interval, including limits in the one-particle norm. Use an initially independent apparatus and any yes operation with bounded Kraus operators in the algebra generated by this interval's Weyl operators. A nonzero photon success probability with conditional field state exactly $|\Omega\rangle\langle\Omega|$ is impossible. No silence on blank trials is required. An equivalent sufficient hypothesis is that each Kraus operator commutes with all Weyls in some disjoint open interval. This is locality in a chiral light-ray coordinate. A generic dynamical memory in a laboratory need not obey this hypothesis. The output tested is the whole line, without replacing it by an independent system.

**Proof.** Purify the apparatus and keep a yes flag. A pure vacuum marginal forces the yes vector to factor with $\Omega$. Taking a matrix element in the resulting normalized apparatus direction gives a contraction $K$ with $K X_e\Omega=b\Omega$, $|b|>0$. This covers arbitrarily many yes outcomes by coherent compression of their amplitudes. Since $X_e$ strongly commutes with disjoint Weyls $W$, locality gives
$$
K X_e W\Omega=b W\Omega
$$
on their complex span. We need control of an unbounded operator here. Mere density of the vectors would be insufficient.

1. The one-particle labels of an exterior open interval have dense **complex span** in the physical one-particle space. In positive frequencies, orthogonality would give a distribution with only one frequency sign, whose Fourier amplitude is proportional to $\sqrt\omega$ times an $L^2$ function, vanishing as a distribution on the interval. To see uniqueness, convolve in time with any smooth bump supported sufficiently near zero. The result still vanishes on a smaller interval. Its Fourier amplitude is integrable by Cauchy–Schwarz and rapid decay, so it extends holomorphically to one half plane, continuously up to the boundary. Schwarz reflection through the zero segment and the identity theorem force it to vanish. Take an approximate identity. This also explains the cyclicity used in [26E](../Fields/local-proof.md).
2. Up to scalar factors the exterior Weyl vectors are exponential vectors. Their series in particle number converges with the extra norm weight $\sqrt{n+1}$, locally uniformly in finite sums of label parameters, including all finite derivatives. Real finite differences at zero therefore give every symmetrized product of exterior labels in the closure of their span for the norm $\|(N+1)^{1/2}\cdot\|$. Complex linear combinations and step 1 give all finite-particle vectors there. Truncation then gives the full domain of $(N+1)^{1/2}$.
3. Since $\|X_e\xi\|\le2\|(N+1)^{1/2}\xi\|$, the displayed identity holds on that domain. In the oscillator position representation of $e$ take a unit smooth packet supported in $|x|<\delta$ and vacuum in all spectators. It has finite oscillator form energy. Hence $|b|\le\|K\|\delta$ for every $\delta>0$, a contradiction.

This excludes a perfect herald of complete vacuum for the specified photon. It gives no uniform numerical gap on its own. For example use the smooth contraction $K_\delta=\delta X_e/(X_e^2+\delta^2)$ in the local algebra. Then $K_\delta X_e\Omega/\delta\to\Omega$ by dominated convergence in the Gaussian law. Success is asymptotic to $\delta^2$. The blank probability is of order $\delta$ by substituting $x=\delta y$. A nearly empty conditional field by itself makes a poor criterion for a working detector. The cost and attainability with the two fixed pointers are separate questions.

# 33Y · From observer symmetry to a ruler on wave histories

[Reader note](boost.md) · [Prior art and fixed tests](boost-protocol.md) · [Harmonic surface](boundary-proof.md)

## 1. A claim with one polarization

Fix a right-moving plane pulse in vacuum with fixed transverse polarization. Use a real signed field $v(t)$ whose square gives power through a specified transverse area. A collinear change of inertial frame with positive Doppler factor $a$ gives $v_a(t)=a v(at)$ up to time origin. Indeed the phase frequency and the transverse electric field of the null wave both acquire that factor. The matched pulse energy $\int v_a^2dt$ acquires one factor of $a$. This is the plane-wave setting of [Einstein §§7–8](boost-protocol.md). It is not a general rule for a guided mode in matter.

Let $v=f'$ for a real Schwartz primitive $f$. This gives a zero-area pulse and $f_a(t)=f(at)$. Suppose a dimensionless cost $Q(f)$ is a continuous nonnegative quadratic form in the Schwartz test-function topology, invariant under time translations and these dilations. This uses no a priori continuity in a wave action norm.

Then for some constant $c\ge0$,
$$
Q(f)= c\int_{\mathbb R}|\omega||\hat f(\omega)|^2\,\frac{d\omega}{2\pi}
= c\int_{\mathbb R}\frac{|\hat v(\omega)|^2}{|\omega|}\,\frac{d\omega}{2\pi}.
\tag{1}
$$
Use $\hat f(\omega)=\int f(t)e^{-i\omega t}dt$. The integral has units of action. A nontrivial cost requires $c>0$ with units of inverse action. This is a scalar specialization of known invariant norm ideas, not a new Lorentz law.

## 2. Why no spectral weight was hidden in continuity

Polarize the form, complexify to a Hermitian form and take the Fourier transform of the arguments. Call the resulting positive form $B$, antilinear in the first variable. Time translations give
$$
B(g,e^{it\omega}h)=B(e^{-it\omega}g,h).
$$
Integrate against an arbitrary Schwartz function of $t$. Fourier inversion yields $B(g,\phi h)=B(\bar\phi g,h)$ for every Schwartz multiplier $\phi$. The operations are continuous because the seminorms of the modulated functions grow only polynomially.

For compactly supported smooth $l$ define $\Lambda(l)=B(\chi,l)$ for a real smooth compact cutoff identically one near its support. A change of cutoff adds zero by moving a smaller cutoff across the form. On each compact set the same cutoff works, so this is a distribution. Moving multipliers likewise gives $B(g,h)=\Lambda(\bar g h)$ for compactly supported smooth $g,h$. It is positive on squares. For nonnegative smooth compact $l$, choose $\chi=1$ on its support and use the square of $\chi\sqrt{l+\epsilon}$, tending in test functions to $l$. Thus $\Lambda$ is a positive Radon measure $\nu$ by the positive distribution theorem. Reality of the original symmetric form implies $\nu$ is even by conjugating in the time domain.

The scaling law applied to $a^{-1}g(\omega/a)$ and polarized gives
$$
\nu(aS)=a^2\nu(S).
$$
In particular the mass of $\{0\}$ vanishes. For $t>0$ the cumulative mass of $(0,t]$ is $t^2\nu((0,1])$. Its derivative and evenness force density proportional to $|\omega|$. This proves (1) for compact Fourier support. Smooth compact cutoffs approximate every Schwartz spectrum in Schwartz topology and (1) is continuous there, completing the proof. Conversely the right side is invariant by substitution. The [33G integral](boundary-proof.md) equals the least total squared slope of a sheet with boundary $f$.

With two polarizations the density on positive frequencies can carry a constant positive Hermitian matrix. Its conjugate applies on negative frequencies. Collinear boosts alone cannot equalize two separate gains. Real transverse rotations still allow different weights on left and right circular polarizations, since the matrix can be a scalar plus a multiple of $i$ times the real quarter-turn. Reflection symmetry as well removes this freedom. These rotations concern transverse space, independently of shifting the time origin.

If one instead allows arbitrary Schwartz $v$ directly, including a nonzero area, the nonzero-frequency dilation law for its measure has degree zero. A nonzero mass on one annulus would produce infinitely many equal masses accumulating at zero, impossible for a Radon measure. Only a multiple of $|\hat v(0)|^2$ can remain. Thus the zero-area domain or some other infrared provision matters. Dropping quadraticity allows any continuous nonnegative function of (1), including its square, after choosing units.

## 3. How many rescalings?

Exact equality for factors 2 and 3 on **every** test function implies equality for their integer powers and products, including inverses. Since $\log 3/\log 2$ is irrational by unique factorization, this subgroup is dense. Continuity in $a$ gives every positive factor. One exact factor alone permits periodic spectral weights in log frequency. Even a singular positive measure is possible, for example masses $4^n$ at $\pm 2^n$ for all integer $n$ in fixed frequency units.

Multiply the action density by
$$
w_k(\omega)=1+\tfrac14\cos(2\pi k\log_2(|\omega|/\omega_*)).
$$
Doubling is exact for any integer $k$. For tripling the largest change in multiplier is $\tfrac12|\sin(\pi k\log_2 3)|$. This uniformly bounds the absolute change in cost **per unit ordinary action**. Integers with $k\log_2 3$ arbitrarily close to an integer exist by the pigeonhole principle on fractional parts. The full oscillation remains .5. At $k=665$ the tripling error is below .000099. The [search](boost-approx.csv) is illustrative, with floating-point errors in the fractional part at large $k$. This is failure of a uniform approximate inference without spectral regularity. It does not assert a fixed broad pulse can see arbitrarily fine ripples.

## 4. A pulse that resolves one ripple

Specify action density per octave on the folded positive-frequency line. With $l=\log_2(\omega/\omega_*)$, choose $|\hat v(\omega)|^2$ proportional to a Gaussian density of width $\sigma$ in $l$ and extend evenly. This is realizable with a real even Fourier amplitude flat to every order at zero and rapidly decreasing at infinity. Normalize the usual cost to one. Scaling by $a$ translates the density by $d=\log_2 a$. Gaussian integration gives
$$
Q_k(d)=1+\tfrac14 e^{-(2\pi k\sigma)^2/2}\cos(2\pi k d).
$$
The [direct quadrature](boost-data.csv) integrates over ten standard deviations each way with omitted weighted mass below $2\,10^{-23}$. The [mesh scan](boost-grid.csv) includes a misleading case. At $k=53,\sigma=.07,d=0$ the 32- and 64-point values miss by .001473 with opposite signs. At 1024 points every tested result is within $10^{-8}$. The broad and medium curves are nearly indistinguishable at plot resolution.

Finite spectral resolution, a free efficiency curve, a source-specific gain or a detector tied to a laboratory frame can all imitate a different ruler. A rescaled preparation at fixed laboratory settings compares response laws. The mathematical frame-change claim concerns a scalar cost assigned to the same free pulse.

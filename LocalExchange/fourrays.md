# 70Q · Four lines for a transverse wave

[Index](README.md) · [Prior work and test design](fourrays-protocol.md) · [Program](fourrays.py) · [Data](fourrays-data.csv) · [Shells](fourrays-shells.csv) · [Random triples](fourrays-random.csv) · [Sky](fourrays-sky.csv) · [Trials](fourrays-trials.csv) · [Replay](README.md#replay)

**Three directions worked for a scalar wave. A transverse wave can hide a slower vibration from all three.** Light has two independent polarization directions across a beam. The particular slow component we constructed disappears along each coordinate axis. Aim along the body diagonal and it carries a third of the average response.

In the local model below, four lines with any three independent suffice. Check both polarizations at a quarter period on each line. If their averaged real return is exactly zero, every visible mode at every wavelength has frequency magnitude $c|k|$. This is a conditional test of a wave law. It assumes a field normalization and a stationary long-wave response. Deriving these for an actual source remains a separate question.

![The sky map reveals slow weight missed by all three axial probes. The body diagonal detects it at the quarter period](fourrays.png)

## Why the scalar proof needs repair

At nonzero wave vector k the projector $\Pi=I-kk^T/|k|^2$ picks out transverse components. Its direction dependence at zero shows that it cannot itself be the Fourier transform of a compactly supported distribution. In contrast,
$$
 B_0(k)=|k|^2 I-kk^T
$$
is a local differential symbol. It arises by taking a curl on both sides of a scalar wave response. In particular the time derivative of the usual magnetic field commutator, with sign and units fixed and the overall scale divided out, has this form at equal time. [Prior work and conventions](fourrays-protocol.md) include the distinction between a field and its projected potential.

Assume in three spatial dimensions
$$
 B_t(k)=\int_0^\infty \cos(t\omega)\,dM_k(\omega),\qquad
 M_k([0,\infty))=B_0(k),
$$
with positive semidefinite Hermitian matrix measure, and assume the spatial inverse transform of $B_t$ is supported in $|x|\le ct$ for each positive t. Require $B_t(k)=B_0(k)+o(|k|^2)$ as k tends to zero for each fixed t. The measure kills k on every set because its total kills k. The normalization and the leading term are physical premises. They allow hidden modes with different frequencies, as the counterexample below demonstrates.

On a **fixed** real line $k=su$ with unit u and unit transverse polarization e the scalar response $e^\dagger B_t(su)e/s^2$ extends to value one at zero. Indeed the entire function in s has a double zero at the origin. Dividing there preserves the exponential type $ct$ and on the real line the ratio is bounded by one. The [one-dimensional proof](threedirections.md) therefore applies, without assuming that division by $|k|^2$ throughout three-space preserves locality.

## The fourth-degree constraint

For a chosen radius r and $T=\pi/(2cr)$ measure the mean of two orthogonal transverse polarizations,
$$
 e(u)=\frac{\operatorname{tr} B_T(ru)}{2r^2}.
$$
Both terms are nonnegative by spatial interpolation. Zero mean forces zero return in every transverse polarization, since the restricted matrix is positive semidefinite at this time and radius.

Write $B_T^{[4]}$ for the homogeneous degree-four Taylor term in the spatial wave vector at zero. Define
$$
 P(k)=|k|^2B_0(k)+\frac{2}{c^2T^2} B_T^{[4]}(k).
$$
This matrix kills k. For unit u, $e^\dagger P(u)e$ is precisely the dimensionless curvature deficit of [70P](threedirections.md) in polarization e. Thus P is positive semidefinite everywhere by homogeneity and vanishes on every tested line with zero mean. Conversely a zero P on a line forces the straight magnitude on that entire line by the time and moment comparisons of [70O](onequarter.md). Applying that conclusion to a transverse basis forces the positive matrix measure to live on that one frequency, since the trace outside it is zero.

## Four lines suffice

Take three tested directions as columns of an invertible real matrix U. Replace P by $U^T P(Ux)U$, which remains positive semidefinite and kills x. In these coordinates P vanishes on the axes. The fourth direction has three nonzero coordinates.

1. On the plane $x_3=0$, each diagonal entry is a nonnegative binary quartic vanishing on the two axes. Both zeros have multiplicity at least two. Each entry there is thus a constant times $x_1^2x_2^2$. The null relation gives $x_1^2P_{11}=x_2^2P_{22}$ on this plane (take the quadratic forms of the two collinear vectors modulo the null vector). Hence both entries vanish there. Repeat for each plane.
2. Consequently $P_{11}$ vanishes on $x_2=0$ and $x_3=0$. Nonnegativity gives both factors twice. Thus $P_{11}=a x_2^2x_3^2$, and cyclically for the other entries. The fourth direction makes all three coefficients zero.
3. A positive semidefinite matrix with zero diagonal vanishes. Undo the coordinate change. This proves $B_t(k)=B_0(k)\cos(c|k|t)$ for all times and wave vectors.

This proof uses transversality. A generic nonnegative quartic can vanish on four lines without being zero.

## Why fewer lines fail

Take a real matrix A of operator norm at most one. Let $L(k)=k\times Ak$, $D(k)=L(k)L(k)^T/|k|^2$ at nonzero k. Since L is transverse and $|L|\le|k|^2$, $0\le D\le B_0$. Choose $0<v<c$ and set
$$
 B_t=(B_0-D)\cos(c|k|t)+D\cos(v|k|t).
$$
The correction to the fast field starts at degree four and has compact spatial support. Indeed
$$
 \frac{\cos(v|k|t)-\cos(c|k|t)}{|k|^2}
 = t^2\int_v^c a\,\operatorname{sinc}(a|k|t)\,da .
$$
Each sinc transforms back to normalized area on the sphere of radius $at$. Multiplication by the polynomial $LL^T$ differentiates without enlarging support. This construction certifies a local response in the stated sense. It does not assume a full microscopic realization.

All real eigenlines of A miss the slow part. Any three independent lines can be eigenlines of a nonscalar A by conjugating a diagonal matrix and scaling its norm. If three lie in a plane, make A scalar on that plane and choose an independent fourth line as another eigenline. This also handles dependent or repeated tests by completing a basis. Thus for four lines the condition that any three be independent is necessary as well as sufficient.

## A proposed measurement

Set $A=\operatorname{diag}(1,-1,0),\ v=.5,\ c=r=1$. Along the body diagonal the slow weight averaged over the two polarizations is $|L|^2/2=1/3$. The mean amplitude at $\pi/2$ is .235702, versus zero for a pure fast wave. An equal-arm comparator choosing the two orthogonal polarizations uniformly gives ideal bright probabilities .617851 and .5. With gain .8 and absolute rate bias .005, reject the pure model at 2,220 or more bright events in 5,000 launches on this held-out direction. Retain all misses. Binomial false alarm and miss risks are at most $1.22\times10^{-8}$ and $6.48\times10^{-11}$ for these two designs. Calibrate both transverse gains, angular alignment, radial preparation, timing, phase and the global front separately. Passing one such comparison cannot verify exact equality.

The [program](fourrays.py), seed 70017, compares positive matrix weights with independent oscillator-bank projection, resolves the shell integral by separate speed and angular quadrature, and tests 300 nonorthogonal triples with held-out directions. A refined Taylor estimate checks the quartic within $10^{-9}$. The sampled sky mean of $|L|^2$ approaches .4, since $E(n_1^2+n_2^2)=2/3$ and $E(n_1^2-n_2^2)^2=4/15$ for a uniform unit vector. Counting checks at two sizes meet five standard errors. The data are synthetic. Classical and quantum coherent laws give the same comparator. We have determined a possible frequency magnitude, leaving helicity dynamics, absolute action and individual outcomes open.

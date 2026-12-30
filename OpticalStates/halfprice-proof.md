# Exact reduction from unrestricted records to a mixed disk eigenvalue

[Reader](halfprice.md) · [Checks](halfprice-check.md) · [Literature and protocol](halfprice-protocol.md)

## Operational claim

In [51C](halfwave-proof.md) allow an arbitrary unitary circle orbit with integer angular orders $n$, pure or mixed, measuring with an outside standard before the axis is disclosed. Let $B=\langle |G|\rangle$ for angular generator $G$. Domains below use normalized circle measure $dt/(2\pi)$ or the stated unnormalized integrals. Among all such probes and classical records with perfect uniform sign success,
$$B_*=\inf_{0\ne f,\ f=0\ \mathrm{off}\ I}
\frac{\sum_{n\in\mathbb Z}|n|\,|\hat f_n|^2}{\sum_n|\hat f_n|^2}
=\min_{U}\frac{\int_{\mathbb D}|\nabla U|^2\,dA}{\int_{\partial\mathbb D}|U|^2\,dt},
\qquad I=(-\pi/2,\pi/2).$$
Take $H^{1/2}$ boundary traces, $H^1$ disk functions of nonzero trace vanishing on the complementary arc in the trace sense. The last minimum is the first mixed Steklov–Dirichlet eigenvalue. Variation imposes harmonicity, zero trace off $I$ and outward derivative $B_*U$ on $I$ in the weak sense. In these units $\int|\nabla U_{\rm harm}|^2=2\pi\sum|n||\hat f_n|^2$.

## Why allowing any measurement does not lower the price

Purify a mixed probe with generator acting only on the original system. Use the outcome representation of [51C](halfwave-proof.md). The sum or integral of squared boundary norms of the scalar amplitude components is one, and the sum of their angular energies is $B$, by Parseval and preservation of each order's norm under the measurement isometry. For a perfect decision each component is supported on at most half the circle because one member of almost every antipodal pair must be rejected at its outcome. No covariance of the instrument is assumed.

Extend each such amplitude harmonically. Taking the modulus can only decrease its gradient energy while preserving the trace norm. Spherical decreasing rearrangement about a common pole also cannot increase that energy and rearranges its boundary trace to a single cap of the same distribution. This uses [Theorem 4.1, Eq. 4.1](halfprice-protocol.md) on the ball for $p=q=2$. Equivalently the rearranged radial slices converge to the rearranged trace in $L^2$ by contraction of decreasing rearrangement. Its support fits in $I$. Minimizing over the interior can only reduce the gradient energy again. Every component thus costs at least the displayed quotient's infimum times its squared norm. Integrating proves necessity.

Conversely take any normalized competing trace on $I$ as the Fourier amplitude in 51C and measure the conjugate angle. Nearest-endpoint decoding works for every true angle. The signal embedding into two oppositely shifted paths has total mean photon number $B$. Each order $n$ costs $|n|$ photons there, which is also the minimum number needed to realize a difference $n$ in a single pass. Extra occupied modes can cost more. Attainment follows below.

## Computing the same harmonic minimum on a strip

Send the disk to the upper half-plane by $x=\tan(t/2)$ on the boundary, then use the conformal parametrization $x+iy=\cos(s-iv)$ with $0<s<\pi$, $v>0$. Equivalently use an orientation reversal of a conformal map, which has the same energy identity. The active interval is $-1<x<1$ at $v=0$. The sides have zero trace. The two-dimensional gradient integral is unchanged. The active boundary measure becomes
$$w(s)ds=\frac{2\sin s}{1+\cos^2 s}ds.$$
For a trace $\sum_{j\ge1} b_j\sin(js)$ the minimizing extension multiplies each sine by $e^{-jv}$. This follows by separation or one-dimensional square completion, using zero side values. Its energy is $(\pi/2)\sum j|b_j|^2$. Finite energy on the strip with these sides controls the interior norm by the sine Poincaré inequality. Finite sums are dense in the resulting energy norm. Mapping back gives admissible disk extensions, with endpoints understood by trace limits.

Let $D=\operatorname{diag}(1,2,\ldots)$ and $W_{ij}=(2/\pi)\int_0^\pi w\sin(is)\sin(js)\,ds$. Then
$$B_*^{-1}=\lambda_{\max}(K),\qquad K=D^{-1/2}WD^{-1/2}.$$
This positive compact operator has a top eigenvector, so the minimum exists. Since $0\le w\le2$, $K\le2D^{-1}$ and its second eigenvalue is at most one. A trial with only the first sine already gives a reciprocal quotient above one. The [enclosure](halfprice-check.md) uses this gap.

## Interpretation

The disk formula uses the same Fourier weight as the [minimum for wave differences](clock-proof.md). Here the boundary is a probability amplitude as a function of controlled phase and the norm is fixed by the quantum rule. This supplies a geometric answer for a specific information task. It does not derive that rule or set the scale of $\hbar$. The clock and source restrictions of 51C are essential.

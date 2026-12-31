# 63P · One phase setting and the cost of a short scan

[Index](README.md) · [Prior work and test design](quadrature-protocol.md) · [Program](quadrature.py) · [Data](quadrature-data.csv) · [Direct counts](quadrature-steps.csv) · [Series](quadrature-series.csv) · [Quadrants](quadrature-recovery.csv) · [Replay](README.md#replay)

A delay changes the phase of each color by its frequency times that delay. Scan a real path length with enough precision, and the color of the fringes tells you which part of the wave was shifted. **The second phase plate in [63O](coherence.md) is dispensable in the full positive-frequency model.**

The catch is the range and precision of that scan. Two sources can emit into completely disjoint frequency bands and look almost identical throughout a short scan. Extend the delay and their first-port probabilities separate by 90 percentage points. With no upper frequency cutoff there are even examples of exact blindness for the entire short scan.

![Even and odd groups of bands have almost coincident short scans. An infinite positive-frequency example has a whole interval of exactly zero difference](quadrature.png)

## Recovering the missing quadrature

Use the [63O Fourier convention and all relative timestamps](coherence.md) but only phase zero. For fixed $q$, the Fourier-weighted sign at delay $d$ is
$$
R(q,d)=\tfrac12\int B_q(u)\,[e^{iud}+e^{-i(u+q)d}]\,du .
$$
Indeed the real interference term is the average of the two possible products $y(t)\bar y(t-d)$ and $y(t-d)\bar y(t)$. In a joint measurement use $\sum q_j=0$, independent delays and the product of signs. For arbitrary joint states the same formula has the product of the brackets, factor $2^{-n}$ and joint kernel along the vector difference $q$. The integral is absolutely convergent since the joint slice is in $L^1$ by the same trace-class argument as before. A negative delay is available by the relation $R(q,-d)=e^{iqd}R(q,d)$ on each coordinate. It uses a known timestamp correction with arms interchanged.

On the support, both $u$ and $u+q$ are positive. Viewed as a Fourier integral in the delay, only the first exponential has positive frequency. Keep **positive delay frequencies in every coordinate**, multiply by $2^n$, and recover precisely the complex data in 63O. This is uniqueness of the Fourier transform of a finite measure, so no pointwise inversion assumption is needed. There is no atom at zero for these continuous pulses. An unrestricted delay scan is therefore complete in the statistical sense of 63O. The [analytic signal method and cosine spectrometer](quadrature-protocol.md) supply the mechanism.

This argument requires delay of the physical carrier. An envelope shifted while its optical phase is compensated is a different measurement. In a two-sided frequency model even one pulse and its complex conjugate have identical real cross terms and can have entirely different spectra.

## Finite intervals

With bounded frequency support the transform in every delay is entire. Exact values on any product of open intervals fix it everywhere by successive one-variable uniqueness. That is an infinite-precision statement. It gives no usable error guarantee with finitely many samples.

Take a normalized real pulse shape $g$ with flat spectrum on $[-1/4,1/4]$ and zero elsewhere. Use a classical mixture of normalized modes $e^{ikt}g(t)$, with positive integer carrier $k$ and probabilities $p_k$. All frequency bands are disjoint. In the real interferometer each port density is
$$
\frac{g(t)^2+g(t-d)^2\ \pm\ 2g(t)g(t-d)\Re F(d)}4,\qquad
F(d)=\sum_{k\ge1}p_k e^{ikd}.
$$
The direct arrival density is independent of the carrier mixture. The total variation of the two port-and-time records for two choices of $p$ is at most $|\Re\Delta F(d)|/2$, by Cauchy–Schwarz. This also bounds any processing that drops the absolute time. For $n$ independent channels the sum of such bounds applies by telescoping product distributions. For an added phase replace the real part by a rotated real part.

**Eleven bands.** Draw $j$ from a fair binomial of order 10 conditioned to be even or odd in the two sources, and set $k=1+j$. The even and odd supports never meet. Yet
$$
\Delta F(d)=2e^{id}\left(\frac{1-e^{id}}{2}\right)^{10}.
$$
For $|d|\le\pi/3$ the total variation per pulse is at most $2^{-10}$ even allowing a phase plate. At $d=\pi$ the two carrier sums have opposite signs and unit magnitude. Since $\int g(t)g(t-d)dt=\sin(d/4)/(d/4)$, even the integrated first-port probabilities differ by $2\sqrt2/\pi$. Increasing the binomial order gives arbitrarily small short-scan differences. One can keep a bounded overall frequency span by reducing the carrier spacing and the envelope bandwidth together, using the scaled argument in the same bound. The price includes longer pulses and finer spectral resolution.

**Exact failure without an upper cutoff.** On the circle let $b(x)=\cos^8(3x)$ for $|x|<\pi/6$ and zero elsewhere on the principal period. Form
$$
h(x)=b(x-\pi)-[b(x-\pi/2)+b(x+\pi/2)]/2 .
$$
This even function has zero mean, vanishes on $|x|\le\pi/3$ and is nonzero at $\pi$. Its cosine series $\sum_{k\ge1}a_k\cos kx$ converges absolutely, with $\sum k|a_k|<\infty$ by repeated integration by parts at the smooth joins. Since $h(0)=0$, the positive and negative coefficient masses are equal and nonzero. Normalize each separately into carrier probabilities. They have finite mean frequency, no common bands and identical **full time and port distributions** at every allowed short real delay. Independent repetitions and all relative timestamps preserve this equality. Rescaling all frequencies moves this obstruction to any prescribed finite maximum delay. A frequency sorter detects the difference with certainty. A second phase setting measures the sine series as well, so this counterexample specifically concerns the single real setting.

## Replay and instrument

Run **python3 -B quadrature.py** here. The [joint harmonic test](quadrature-recovery.csv) uses an entangled random pair of finite frequency ladders, seed 6316, and direct two-port amplitudes in both paths. Selecting the positive Fourier quadrant recovers the independently calculated complex target to $2.4\times10^{-16}$. With carrier signs mixed the same crop fails by 0.208. The [series truncations](quadrature-series.csv) reduce the observed real discrepancy from 0.313 at six terms to below $10^{-8}$ at 192 terms, while the imaginary component remains visible. Exact failure follows from the series proof.

The [eleven-band scan](quadrature-data.csv) checks the finite sum against binomial powers within $10^{-8}$. Independent [time integration](quadrature-steps.csv) at both test delays on $[-4096,4096]$ has port errors below 0.00027 with 0.031% of the mass outside. On $[-32,32]$ the long-delay rate misses by 0.034. The lost mass counts against the denominator.

Measure first-port fractions on 10,000 independent launches of each parity at both delays. The short predictions are 0.616819 and 0.617784, the long ones 0.049842 and 0.950158. Calibrate spectra, parity probabilities, path jitter at the fastest carrier, losses, invalid events, gates and detector response independently. At absolute bias below 0.01, a discrepancy above 0.035 on any rate has family sampling risk at most $8e^{-12.5}$. The [registered comparison](quadrature-protocol.md) cannot resolve the tiny short-delay difference. It can test the large long-delay contrast. Classical powers have the same prediction. The geometric simplification costs optical delay precision, which an idealized envelope description can hide.

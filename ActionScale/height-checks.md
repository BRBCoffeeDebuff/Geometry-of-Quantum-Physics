# 33U · Independent calculations for the smoothing experiment

[Finding](height.md) · [Proof](height-proof.md) · [Code](height.py) · [Protocol](height-protocol.md)

## 1. A pulse with no frequency cutoff

Set $a=1/2+u$, $x_u(t)=a/[\sqrt\pi(t^2+a^2)]$. Its Fourier transform is $\sqrt\pi e^{-a|\omega|}$. The positive-frequency squared norm density used in [33T](pulse-proof.md) is $e^{-2a\omega}$ per unit angular frequency. Thus
$$
Q=1/(2a),\qquad C=1/(4a^2),\qquad v^2=1/(4a^3).
$$
The linear coherent state has vacuum probability $e^{-Q}$, mean $C$ and variance $v^2$ by its coherent series. For the nonlinear features $Y(x)=f(x)$ of [33T](pulse-proof.md), $\|f'(s)\|=1$ for every scalar $s$. By the chain rule, both the squared time speed and squared depth speed are unchanged. Coherent ray speed here is the norm of the change in its amplitude, by expanding its exact pair probability. For either source the clock variance equals that squared time speed. The nonlinear vacuum probability is obtained by integrating the three squared features. [Independent real-axis quadratures](height-data.csv) verify normalization and both speeds to $10^{-8}$.

The mean involves a different spectral moment. For any of these real vector waveforms $y$,
$$
(y,Ay)=\frac1{2\pi}\iint_{\mathbb R^2}\frac{\|y(t)-y(s)\|^2}{(t-s)^2}\,dt\,ds.
$$
Indeed integrate first over the base time by Plancherel and use $\int_{\mathbb R}(1-\cos\omega h)dh/h^2=\pi|\omega|$. The latter follows by parts and damping the sine integral by $e^{-\eta h}$ on the positive half-line, giving $\arctan(|\omega|/\eta)$. The circular chord is strictly shorter for every nonzero difference. That proves strict energy loss for any nonconstant such $x$ before computing its size.

## 2. Two nonperiodic checks and a periodic control

Substitute $t=a\tan(\theta/2)$, $s=a\tan(\phi/2)$. Then $dt\,ds/(t-s)^2=d\theta\,d\phi/[4\sin^2((\theta-\phi)/2)]$. The input becomes $L(1+\cos\theta)$ for $L=1/(2\sqrt\pi a)$. The double integral equals $2\pi\sum_n |n|\|y_n\|^2$ for angular Fourier coefficients normalized by the circular mean. To check the factor insert a single harmonic and integrate the squared geometric sum of $|n|$ terms.

One calculation evaluates that double integral by the periodic trapezoid rule on the **mapped full line**. Its removable diagonal is the squared angular derivative $L^2\sin^2\theta$ for both models. The second evaluates the Fourier coefficients using the [Jacobi–Anger expansion](https://dlmf.nist.gov/10.12). The extra sine and cosine combine into $(e^{i\pi x}-1)/(\pi\sqrt2)$, with both signs counted in the energy. This gives
$$
E_{\rm bend}=\frac{\pi L^2}2+\frac2\pi\sum_{n\ge1} nJ_n(\pi L)^2 .
$$
For $\pi L\le\sqrt\pi$, the series bound $|J_n(z)|\le(|z|/2)^n e^{z^2/(4(n+1))}/n!$ follows by summing absolute values. Truncation after 32 terms contributes below $10^{-60}$. [Quadrature and cutoff](height-circle.csv) differ by less than $10^{-8}$ at 512 angles for all depths.

A third calculation uses a true finite time box and a discrete Fourier transform. [Separate box and mesh scans](height-line.csv) show the limitation. With 64 samples per unit the nonlinear energy error falls from .000146 at length 128 to .00000917 at length 512. It misses $10^{-8}$ in this scan. The time-grid derivative of depth uses a centered step $10^{-5}$. No simulation point is an independent observation.

## 3. Removing assumptions

* Remove equality and the circular construction passes both speeds, approaches the vacuum and gives .466535 at depth zero in place of .367879.
* Drop the speed control. The standard coherent label $\sqrt2 x$ with the standard clock has mean $2C$. Even the **same mean** as the original can be arranged with a different vacuum probability if the physical output can undergo frequency conversion. Use a label $\sqrt2$ times the unitary dilation sending each one-particle frequency $\omega$ to $\omega/2$. Its mean returns to $C$, vacuum probability becomes $e^{-2Q}$ and depth speed is $\sqrt2 v$. This last example also changes the clock covariance of the input label. It cannot serve as a control with the original time shift. A covariant same-mean control is given below.
* Keep the original clock and use a frequency filter $B$ commuting with time shifts, followed by normalization to mean energy. Set $\alpha(x)=Bx\,\|A^{1/2}x\|/\|A^{1/2}Bx\|$ for nonzero $x$, with $B$ the multiplier $1$ for $|\omega|<1$ and $2$ above. The ratio lies in $[1/2,1]$, so the vacuum limit is preserved. For the boundary spectrum $e^{-\omega}$ the squared norm is $(1+3/e)/(1+6/e)$ instead of one. The energy stays exactly one, but the clock variance becomes $(2+15/e)/(1+6/e)>2$. This breaks the speed premise while preserving time covariance.
* For a near miss use the linear label $\sqrt{1-\epsilon}\,x$ at unit boundary energy. The boundary probability changes by $e^{-(1-\epsilon)}-e^{-1}$. At $\epsilon=10^{-6}$ and depth 100, [bound (5)](height-proof.md#4-scope-and-near-equality) permits .02518, whereas the actual change is only $3.68\,10^{-7}$. The [table](height-stability.csv) retains this loss of precision.

In each control the nonlinear operation acts on the classical label before preparation. No deterministic map on arbitrary unknown quantum states is asserted.

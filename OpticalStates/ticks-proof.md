# 38J · Clocked real quadratures on a positive-energy field

[Reader](ticks.md) · [Screen and frozen protocol](ticks-protocol.md) · [Numerics](ticks-check.md) · [Exponential memory obstruction](ticks-tail.md)

## 1. Turn the geometry into one distribution

Take the [one-way channel of 38I](windows-proof.md). Set the clock period to one. For this note use frequency $\nu$ in **cycles per tick** and the unitary transform $\widehat\eta(\nu)=\int\eta(t)e^{-2\pi i\nu t}\,dt$. The multipliers of $D_\pm$ are $(\pm 2\pi i\nu)^{1/2}$. Use a real raw weight $\eta\in H^1(\mathbb R)$ supported in $t\le0$. The one-particle label $u=D_-\eta$ has unit real norm by calibration. Its translate $u_d(t)=u(t-d)$ defines the quadrature $X_d$ at tick $d$. Each quadrature belongs to the field up to its tick in the following sense. Smoothly cutting off the remote past, shifting slightly away from the endpoint and smoothing approximate the weight by compact past weights in $H^1$, hence approximate its label in the action norm. The Weyl groups converge strongly.

The complex one-particle overlap, linear in the second argument with the [38C choice of quarter turn](blank-proof.md), is
$$
K(d)=(u,u_d)+i(Ju,u_d)
=\int_0^\infty p(\nu)e^{2\pi i\nu d}d\nu,
\qquad p(\nu)=4\pi\nu|\widehat\eta(\nu)|^2. \tag{1}
$$
The integral of $p$ is one. The real part is the normalized vacuum covariance, equivalently the overlap between minimum-energy fillings in [38I](windows-proof.md). The imaginary part is half the commutator divided by $i$. For coherent inputs the means change and this covariance does not. Hence commuting, statistically independent quadratures at every distinct integer pair are equivalent to $K(n)=0$ at all nonzero integers. The Weyl relations give strong commutation, and the joint normal law for every finite set then factors. Independent coins applied separately to these readings preserve independence. Correlated mixtures of input labels can of course introduce correlations.

By Fourier uniqueness for integrable functions on the circle the condition is the [Nyquist criterion](ticks-protocol.md) on a half-line,
$$
\sum_{k=0}^\infty p(x+k)=1\quad\text{for almost every }0<x<1. \tag{2}
$$
Indeed the Fourier coefficients of this integrable sum are $K(n)$ up to sign. The usual white-noise envelope approximation admits disjoint identical time windows as orthogonal modes by a two-sided Parseval identity with a flat spectral weight. It drops both the positive-frequency edge and the raw current factor in (1).

## 2. Frequency cost and nonattainment

Let $\bar\nu=\int_0^\infty \nu p(\nu)d\nu$. Then
$$
\bar\nu=\tfrac12+\int_0^1\sum_{k\ge1}k\,p(x+k)dx\ \ge\tfrac12. \tag{3}
$$
Equality requires exactly the uniform density on $[0,1]$. It fails the assumed raw $L^2$ condition through the $1/\nu$ pole of $|\widehat\eta|^2$ at zero. It also fails causality even for a more permissive label. A band-limited real $u$ extends to an entire function in time by Fourier inversion. If it is supported in the past it must vanish. Here $u=D_-\eta$ is past-supported by the right-sided derivative, or by pairing against test functions in the future using causality of $D_+$. Nor can the full oscillator be confined to this half-line. If both $u$ and $Ju$ were past-supported, a nonzero one-sided-frequency linear combination would have half-line time support, impossible by Hardy uniqueness. Equivalently apply the injective off-diagonal Hilbert block of [33I](../ActionScale/blind-proof.md). Access to one real component is weaker than access to a photon number mode.

With physical period $\Delta$ the infimum of the mean angular frequency is $\pi/\Delta$. A normalized one-particle excitation of this shape has mean energy $\hbar\,2\pi\bar\nu/\Delta$ in the assumed free quantum theory. The scale $\hbar$ has already entered the units. Equations (1)–(3) concern a normalized mode, without any requirement that this energy be supplied to a meter, paid once per mark, or even present above vacuum when the measurement is made.

## 3. Approach the bound with the past alone

Let $a>0$, $S_a(v)=(1+v/a)^{-4}$ on $v\ge0$ and
$$
p_a(\nu)=S_a((\nu-1)_+)-S_a(\nu),\quad \nu>0.
$$
This is the density of a uniform variable on $[0,1]$ plus an independent nonnegative variable with survival $S_a$. It telescopes in (2) and has mean frequency $1/2+a/3$. This auxiliary probability description constructs a spectral weight. It posits no random frequency choice by a photon. The mean approaches (3) from above. At noninteger $d$ the uniform factor in (1) generally does not vanish.

To enforce time support we must factor a modulus. Specify the even amplitude
$$
A(\nu)=\sqrt{\frac{p_a(|\nu|)}{4\pi|\nu|}},\qquad A(0)=(\pi a)^{-1/2}.
$$
It is positive and continuous. At infinity $A(\nu)\sim a^2/(\sqrt\pi|\nu|^3)$. Thus $\int|\log A|/(1+\nu^2)<\infty$ and $(1+\nu^2)A^2$ is integrable. Here is the continuous spectral factor explicitly. For $\operatorname{Im} z>0$ set
$$
F(z)=\exp\left\{\frac1{\pi i}\int_{\mathbb R}
\left(\frac1{s-z}-\frac{s}{1+s^2}\right)\log A(s)\,ds\right\}.
$$
The subtraction makes the integral converge locally uniformly. The real part of the exponent is the Poisson integral of $\log A$, so its boundary value has modulus $A$ almost everywhere. Jensen's inequality gives $|F(x+iy)|^2\le (P_y*A^2)(x)$ for the unit-mass Poisson kernel $P_y$. Integrating over $x$ proves the uniform Hardy $H^2$ bound. By [the half-plane support theorem](ticks-protocol.md) the inverse transform of the boundary value is supported in $t\le0$ with our sign convention. Evenness gives $F(-\bar z)=\overline{F(z)}$, hence a real $\eta$. The weighted integrability gives $\eta\in H^1$. This proves all claims including the finite first moment without relying on a Fourier grid. The zero-phase choice $F=A$ is real even and necessarily uses the future.

**Where the long memory goes.** The construction only puts the voltage weight in the past of each tick. Consecutive translated weights overlap there. [The tail theorem](ticks-tail.md) shows that the past cannot be discarded exponentially fast in the specified norm. Nor does a commuting family of completed observables specify how to measure each on time. A coupling that acts during one partial history can disturb later readings. A physical realization must address those partial histories, initial apparatus state, noise, storage, switching and work. A mathematical joint spectral measure alone does not settle those costs.

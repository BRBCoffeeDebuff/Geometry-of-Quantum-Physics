# 33T · A moving pulse with a unique ground and a nonquadratic cost

[Explanation and observable](pulse.md) · [Prior results and design](pulse-protocol.md) · [Implementation](pulse.py)

## 1. Construction on the time axis

Use real $x\in L^2(\mathbb R)$ in fixed units. Time is measured in tent half-width units and the reference amplitude makes squared amplitude times this duration dimensionless. The physical label advance is $R_t x(s)=x(s+t)$. Define three real output waveforms by the pointwise rule
$$
f(a)=\frac{1}{\sqrt2}\left(a,\frac{\sin\pi a}{\pi},\frac{\cos\pi a-1}{\pi}\right),\qquad Y(x)(s)=f(x(s)).
$$
The first component preserves injectivity, the last two wind around a circle. The squared chord for two values differing by $d$ is
$$
c(d)=d^2/2+(1-\cos\pi d)/\pi^2,\qquad d^2/2\le c(d)\le d^2 .
$$
Thus $Y$ is well defined, Lipschitz in norm, offset-invariant in its distances, and commutes with time shifts. The characteristic-functional form of the resulting probability is prior work. We use a deterministic preparation, with no stochastic noise source.

For a real triple $u$ take the complex one-particle label
$$
(Wu)(\omega)=\sqrt2\,\widehat u(-\omega),\quad \omega>0,\qquad
\widehat u(\xi)=\int u(s)e^{-i\xi s}ds,
$$
using measure $d\omega/(2\pi)$ and the $L^2$ extension. By reality and Parseval this preserves norms as a real map. It sends $R_t$ to multiplication by $e^{-i\omega t}$. Use the ordinary normalized coherent vector
$$
\psi_x=e^{-\|v\|^2/2}\bigoplus_{n\ge0}v^{\otimes n}/\sqrt{n!},\qquad v=WY(x).
$$
Its time generator in sector $n$ multiplies by $\sum_{j=1}^n\omega_j$. Therefore the clock is strongly continuous, nonnegative and has exactly one zero-energy ray, the vacuum. The spectrum approaches zero in moving sectors without an eigenvector there. Restriction to the invariant prepared span retains the same property. No extra stationary coordinate was introduced.

Summing the overlap series yields
$$
p(x,y)=|\langle\psi_x,\psi_y\rangle|^2
=\exp[-F(y-x)],\qquad F(h)=\int c(h(s))\,ds.
$$
This is invariant under **every** common offset, with a continuous pure labeling. Yet $c(d)<d^2$ for $d\ne0$, while
$$
\lim_{\epsilon\to0}F(\epsilon h)/\epsilon^2=\|h\|^2
$$
for each $h$, by dominated convergence. An exactly quadratic $F$ even on a ball would have to equal this tangent cost there. So the one-plane conclusion fails on every open neighborhood of silence.

When $x$ has a square-integrable weak derivative, $Y(x)$ does too, by the chain rule with bounded derivative. Consequently $\int_0^\infty\omega\|v(\omega)\|^2d\omega/(2\pi)$ is finite by Cauchy–Schwarz. This is the mean generator by summing the coherent series. The physical energy needs a unit of action and the time calibration. We have not equated this energy to that of the original wave.

## 2. Two routes to silence

For fixed shape the feature derivative at zero is $h\mapsto(h,h,0)/\sqrt2$ by the same domination argument. Uniform Fréchet differentiability fails. Shrink the duration of a fixed nonzero tent by $w$ while keeping its peak unchanged. Both feature error and label norm shrink by $\sqrt w$, leaving the relative error constant and positive. The ratio of costs also stays fixed. [Data](pulse-squeeze.csv) compare this with reducing amplitude to $\sqrt w$ at constant duration. At $w=1/2048$ the two cost ratios are .803964 and .999880 at the same label norm. This control does not preserve bandwidth.

For $b(s)=(1-|s|)_+$ integration gives
$$
F(ab)=a^2/3+2(1-\operatorname{sinc}(a))/\pi^2,\qquad
\operatorname{sinc}(a)=\sin(\pi a)/(\pi a).
$$
The [independent integrator](pulse-data.csv) instead adds a common nonconstant wave on the support and computes the difference of two three-component vectors point by point. All tested costs agree within $10^{-8}$.

## 3. Where a finite simulation can change the premise

A periodic simulation has a genuine constant mode. Leaving it in the clock introduces extra ground states. Throwing it away changes the probability law, since the constant feature of each prepared pulse can depend on the pulse. For a fixed integrable pulse in a box of length $B$ the missing squared norm is $\|\int Y(x)\,ds\|^2/B$. For a pure time shift of the same pulse the constant cancels from the difference.

[Fourier test](pulse-clock.csv) keeps the zero and Nyquist weights separate. Doubling mesh density from 512 to 1024 per unit at $B=8$ changes the time-integration error from $6.36\,10^{-7}$ to $1.59\,10^{-7}$. The zero-frequency weight remains about .0981. At 512 samples per unit it falls to .001533 when $B$ grows to 512. Parseval including both omitted weights and a shift by .375 agree within $10^{-10}$ on the discrete grid. The reversed sign gives norm error .77305. The reported phase uses the imaginary part of the one-particle product, equal to the coherent phase modulo $2\pi$. No infinite-box precision claim is based on the finite grid.

The construction uses a calibrated temporal label and a choice of preparation. It supplies a counterexample to a deduction about clocks. There is no demonstration that a physical light source performs this nonlinear conversion.

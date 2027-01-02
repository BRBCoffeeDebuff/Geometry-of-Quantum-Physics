# 70M · Two waves with the same leading edge

[Index](README.md) · [Prior work and test design](causalfront-protocol.md) · [Program](causalfront.py) · [Data](causalfront-data.csv) · [Grid](causalfront-grid.csv) · [Field](causalfront-field.csv) · [Angles](causalfront-angles.csv) · [Controls](causalfront-controls.csv) · [Design failure](causalfront-decision.md) · [Trials](causalfront-trials.csv) · [Replay](README.md#replay)

**The first arrival does not fix the wave.** Strike a medium in a small ball. In one model the disturbance passes as a hollow shell. In another it reaches the same outer edge while the material inside keeps ringing. The same leading edge can coexist with different matches on [our moving sphere](light-on-an-expanding-sphere.md).

The one-frequency assumption still does useful work. For a uniform, isotropic scalar wave with one pair of opposite frequencies per wave vector, a finite front leaves just one free parameter once its actual speed is measured. This is the oscillation rate of a spatially uniform disturbance. If that rate is zero, the ordinary light dispersion follows. We have to explain why it is zero.

![A compact velocity pulse leaves an interior tail at nonzero rest frequency, while the positive branch match falls with that frequency](causalfront.png)

## Two experiments, two response functions

Use a real scalar field in three dimensions with independent displacement and velocity data. One oscillator per wave vector k means that a unit velocity impulse with zero displacement has Fourier response
$$
 S(t,k)=\sin(t\omega(k))/\omega(k),\qquad S(t,0)=t\ \text{if }\omega(0)=0.
$$
Use the continuous limit t at any zero. The real nonnegative frequency is continuous and radial. An impulse experiment probes the inverse spatial Fourier transform of S. A separate overlap experiment programs the positive-frequency part $e^{-it\omega(k)}$ on occupied shells, with the geometry and readout of [70L](jitterwave.md). These can share a frequency law without being the same observable. Restricting to positive frequencies ties initial velocity to displacement by a generally nonlocal operator. It does not produce a compact signal from arbitrary compact data.

## A short proof of the scalar restriction

Assume the impulse response is supported in $|x|\le ct$ along some sequence of times decreasing to zero. The [closely related classification on a line](causalfront-protocol.md) uses compactness of both initial-data kernels at a fixed time. Here take $f_t(k)=S(t,k)/t$. Its modulus is bounded by one. For every fixed direction, its third derivative has sup norm at most $C(ct)^3$ by the band-limited derivative estimate. Indeed, in the spatial variable multiply by a smooth cutoff equal to one on a neighborhood of that ball, scaled from a fixed cutoff. In k this convolves with a scaled smooth rapidly decreasing function whose third derivative has that $L^1$ norm bound. For $c=0$ use an arbitrarily small positive upper speed.

Hence the third forward difference with step h satisfies
$$
 |\Delta_h^3 f_t(k)|\le C(ct|h|)^3.
$$
Locally uniformly $f_t=1-t^2\omega^2/6+o(t^2)$. Divide by $t^2$ and pass to the limit. All third differences of $\omega^2$ vanish. For instance restricting to a line, dividing by the cubed step and passing to distributional derivatives gives a zero third derivative. On a line through the origin, evenness then leaves a constant plus a quadratic. Isotropy and nonnegativity on all real k give
$$
 \omega(k)^2=\mu^2+v^2|k|^2,\qquad \mu,v\ge0.
$$
The same proof works if $f_t$ is uniformly within $\epsilon_t=o(t^2)$ of a function with that spatial support, since the added third difference is bounded by $8\epsilon_t$. This is a global multiplier bound, much stronger than small leakage at one detector. The order cannot be weakened to arbitrary $O(t^2)$. Any bounded frequency gives $|f_t-1|\le t^2\|\omega\|_\infty^2/6$, even for the nonquadratic control $\omega^2=2-2\cos|k|$ in test units.

## The missing premise

Substitute the result into the field equation. One gets
$$
 u_{tt}-v^2\nabla^2u+\mu^2u=0.
$$
For $v>0$ the retarded response at $t>0$, with $r=|x|$ and $s^2=t^2-r^2/v^2$, is
$$
 v^{-3}\left[\frac{\delta(s^2)}{2\pi}
 -1_{\{s^2>0\}}\frac{\mu J_1(\mu s)}{4\pi s}\right].
$$
This is the [standard massive Green function](causalfront-protocol.md) after spatial rescaling. The shell term forces $v\le c$, with equality for a tight cone. The tail approaches $-\mu^2/(8\pi v^3)$ just inside. The case $v=0$ consists of independent oscillators at each point. At positive tight speed the following are equivalent **within this model**: zero rest frequency, no interior tail, invariance under adding a constant field, and $\omega=c|k|$. The straight law achieves [70K](shelltimes.md) saturation. For $\mu>0$ each positive-radius slope is strictly below c, so no two distinct radii can fit either straight branch of slope magnitude c. Measuring the tight front alone fails. A zero frequency of the uniform mode must be tested in a calibrated frame since the normalized match hides an overall frequency offset.

## Checks and a failed first design

[Simulation](causalfront.py), seed 70013, uses units with v one. For zero displacement and velocity $(1-(r/.45)^2)_+^6$, multiply the field by r and extend oddly. At time 1.5 the one-dimensional solution integrates the initial odd velocity against $J_0(\mu\sqrt{t^2-(r-y)^2})/2$ over $|r-y|\le t$, then divides by r. The formula follows by substitution into the one-dimensional equation with unit velocity impulse. Compare with a centered second-order time and space evolution. At 320 intervals per length and eight time steps per mesh crossing, both peak-normalized errors are below .00068. At gap four the interior below radius one reaches .624 of the peak magnitude. The analytic response vanishes outside 1.95 in both cases. Mesh leakage is numerical.

For the other test, three isotropic shells of radii 1,2,3 with weights proportional to radius give [70L](jitterwave.md) ideal matches .050661 and .042083 at gaps zero and four. Angular and delay quadratures converge to the endpoint calculation within $10^{-9}$. At gain .8 with absolute bias .0005 the conservative rates are .040028 and .034167. Calibrate the front, timing, angular coverage, radial law and filter efficiency independently and retain every miss.

**The registered design failed.** Below 840 matches in 24,000 independent launches gives false alarm .0000235 but miss probability .24330. The [prospective revision](causalfront-decision.md) for fresh data would reject the zero gap below 2,220 in 60,000. Exact risks for these two candidates are .0000618 and .0000838. The revision used calculated rates and is separate from the original test. The synthetic batches satisfy five-standard-error checks. Neither test distinguishes classical from quantum projection under the same response assumptions. No data were collected.

The usual forward calculation just substitutes a plane wave. The inverse calculation exposes which assumption survived. A tight signal cone plus one gapless oscillator per wave vector suffices. Hidden oscillators are the next challenge.

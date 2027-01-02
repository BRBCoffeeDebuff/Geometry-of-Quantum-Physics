# 63Y · How long must the imitation wait?

[Index](README.md) · [Prior work and test design](waitslice-protocol.md) · [Program](waitslice.py) · [Data](waitslice-data.csv) · [Integer bound](waitslice-certified.csv) · [Mesh](waitslice-steps.csv) · [Delay scan](waitslice-series.csv) · [Replay](README.md#replay)

Suppose a device tries to produce the wave that appears a little way inside the [harmonic sheet](depthfilter.md). The desired answer begins to respond **before the pulse arrives**. Waiting shifts the whole response later, so less of it falls before the input. How much waiting would buy an accurate imitation?

**If the error must be at most 1% of unit amplitude at every frequency, a causal device must wait longer than 9.47 times the chosen depth. Waiting 31.83 times the depth suffices.** The best constant is unresolved. Both numbers are in time units divided by time units. These are engineering bounds on a specific waveform transformation, with no lower bound here on how long a photon takes to reach a detector.

![The shaded part of the target response is inaccessible to a causal impulse response. Upper and lower errors both decrease inversely with the wait at long delays](waitslice.png)

## What the comparison means

Keep [63X's passive causal stationary channel](depthfilter.md) with real impulse response, fixed reference phase, unit input gain calibration and empty initial memory. Its transfer is $H$. Use $y>0$ as time unit, $d=D/y$ for the allowed delay and dimensionless angular frequency $w=y\omega$. The target on the entire axis is
$$
 M_d(w)=e^{-|w|-idw},\qquad
 k_d(t)=\frac{1}{\pi[1+(t-d)^2]} .
$$
Time in this formula is in units of $y$. The error is the essential supremum of $|H-M_d|$, equal by Parseval and concentration of test signals to the worst ratio of error norm to input norm. This is absolute amplitude error with respect to input. No division by the tiny target at high frequencies, normalization of surviving pulses, fitting of extra delays or restriction to a few tones is involved.

**Construction.** Delete $k_d(t)$ for $t<0$. The remaining convolution is causal and passive, since its nonnegative kernel has integral at most one. Its worst error is exactly the omitted integral
$$
 U(d)=\frac12-\frac{\arctan d}{\pi}.
$$
The triangle inequality gives the upper bound, reached at zero frequency by common sign and approached on nearby bands. Its inverse at 0.01 is $\cot(\pi/100)=31.82052\ldots$. This simple construction allows infinite memory into the past. An additional truncation at late times costs at most the integral of that tail. It need not be optimal.

## One pulse certifies a lower bound

Start a unit-energy test wave at time zero. Compare the output with the same wave played backward, entirely before zero. The overlap is zero for **every** causal device from rest. The target would give positive overlap. That difference cannot exceed the worst error.

Use the real function $f(t)=2t e^{-t/L}/L^{3/2}$ for $t\ge0$, zero otherwise, with $\int f^2dt=1$. Its Fourier transform is $F(w)=2\sqrt L/(1+iwL)^2$. The two-sided calculation is an energy-norm probe of the transfer function. It has a DC component and is not itself an input for the action theorem. The physical band projection below removes zero frequency.

For any $L>0$ the claimed lower bound is
$$
 \begin{aligned}
 W(d,L)&=\int_0^\infty\int_0^\infty
 \frac{f(s)f(t)}{\pi[1+(d+s+t)^2]}\,ds\,dt\\
 &=\frac{2L}{3\pi}\int_0^\infty
 \frac{x^3 e^{-x}}{1+(d+Lx)^2}\,dx .
 \end{aligned}
$$
Indeed the kernel between positive input time $s$ and negative output time $-t$ is $k_d(-s-t)$. Integrate the product at fixed $s+t=Lx$ and use $\int_0^a s(a-s)ds=a^3/6$. Cauchy–Schwarz with the unit input and unit reference bounds this matrix element by the error norm. This is a [standard causal approximation test](waitslice-protocol.md).

For the scheduled $L=(1+d)/2$, dominated convergence gives
$$
 \lim_{d\to\infty}d W(d,L)=\frac{1}{3\pi}\int_0^\infty
 \frac{x^3 e^{-x}}{(1+x/2)^2}dx>0,\qquad
 \lim_{d\to\infty}d U(d)=1/\pi .
$$
For $d\ge1$ a constant times $x^3 e^{-x}$ dominates the first scaled integrand. Thus the optimal all-axis error is of order $1/d$ even with unbounded memory. A more sophisticated causal simulator can improve the coefficient.

**Check on the numerical threshold.** At $d=9.47$, $L=5.235$, a [rational lower sum](waitslice-certified.csv) gives $W>0.0100034$. Keeping this **same probe** for every smaller $d$ only increases the integrand. This proves the stated necessity without needing a numerical root or optimality. To reproduce the certificate, partition $[0,20]$ at step $h=1/2048$, discard the tail and integrate $x^3$ exactly in each cell. Use the right endpoint in the denominator and bound $e^{-jh}$ below by $(1-h+h^2/2-h^3/6)^j$ by Taylor's theorem. Round down at each multiplication and lower sum term with $10^{28}$ fixed-point units. Use $\pi<355/113$. The ordinary numerical crossing near 9.47677 serves as a check. For the sufficient delay, a first attempt to use $\arctan(1/d)<1/d$ was slightly too loose at 31.83. Keeping the cubic and fifth-order terms in the alternating upper bound resolves the comparison.

## An instrument with finite bandwidth

For a symmetric measured band $B$, define
$$
 Z_B(G)=\int_B G(w)F(w)^2\,\frac{dw}{2\pi},\qquad
 \eta=1-\int_B |F(w)|^2\,\frac{dw}{2\pi}.
$$
The square, including its phase, comes from the conjugate Fourier transform of the time-reversed reference. The full integral for $H$ is zero by causality. Since $|H|\le1$ even outside the observed range, $|Z_B(H)|\le\eta$. Consequently
$$
 \|H-M_d\|_{\infty,B}\ge
 \frac{\max(0,|Z_B(M_d)|-\eta)}{1-\eta}
$$
when the probe has positive energy on the measured band. Projecting both pulses to the band extends them to times on either side of zero. The $\eta$ allowance is essential. A nonzero projected overlap by itself is no indication of a violation of causality.

At $d=1$ and $0.001\le|w|\le12$, the target score is 0.0722872 and the largest allowed absolute causal score from this test is 0.00151682. **At least 0.07088 amplitude error is required, rounded to five decimals.** The threshold concerns the worst frequency, not every frequency. For $1\le|w|\le2.125$ the omitted energy is 85.3%. The same test then gives zero lower bound. Both long-delay holdouts also give zero in the wider band. The exact obstruction on any open band in [63X](depthfilter.md) does not guarantee this probe will resolve it.

To measure the score, synthesize the projected input with its original normalization and measure the output field coherently against the projected reversed reference. Equivalently, sweep complex transmission and integrate with the signed weights. Fix the clock, phase and gain by a separate through path. Bound spectral truncation, time window, phase error, leakage, sampling between tones, gain drift and random error together to 0.005 absolute on the score. With this verified budget a magnitude above 0.00652 challenges the stated passive causal model. A score differing from 0.0722872 by over 0.005 challenges the literal delayed slice. A wide passband and stable reference are significant experimental requirements. An apparent early response first calls for checks on pre-existing fields, amplification, timing and bandwidth. Standard linear quantum optics on coherent probes has the same mean field as classical filtering. A click-only reader cannot carry out this test.

## Independent interval check

Run **python3 -B LocalExchange/checks/slice_bound.py** from the repository root. This [second calculation](checks/slice_bound.py) uses rational arithmetic without imported simulation data. For $d\ge1$, the function $g(x)=1/[1+(d+Lx)^2]$ is convex since $g''(x)=2L^2[3(d+Lx)^2-1]g(x)^3$. Bound it below by a midpoint tangent and above by an endpoint chord on intervals of width $1/64$ up to 24. Integrate these lines against $x^3e^{-x}$ by the identity
$$
 \int_a^\infty x^k e^{-x}dx = e^{-a}\sum_{j=0}^k \frac{k!}{j!}a^j .
$$
Use monotonicity of $g$ on the tail and propagate alternating Taylor bounds for $e^{-1/64}$ with outward rounding. This independently confirms both limits for 1% error.

At $d=L=1$ the positive-frequency integrand divided by $4/\pi$ is the real part of $e^{-(1+i)w}/(1+iw)^4$. Its complex derivative has magnitude below 6 for $w\ge0$. On $[0,0.001]$ the real part therefore differs from one by at most $6w$. On $[12,\infty)$ use $e^{-12}/w^4$. For the omitted probe norm omit the exponential and bound the low end by one. Subtracting these enclosures from the full-axis result gives
$$
 0.07228<Z_B(M_1)<0.07230,\qquad \eta<0.00152 .
$$
With the unrounded rational bounds the required error on the broad band exceeds 0.07086. These checks bound mathematical integration error only. They say nothing about an instrument's calibration accuracy.

## Reproduction and decision

Run **python3 -B waitslice.py**. In the [five delay comparisons](waitslice-data.csv) the full time integral agrees with direct frequency quadrature of $M_d F^2$ to within $10^{-8}$. The negative-time area agrees with $U(d)$. The [band meshes](waitslice-steps.csv) use a separate logarithmic midpoint rule, and the [curves](waitslice-series.csv) are deterministic. This is a mathematical comparison and proposed analogue experiment. It places no constraint on a source that already knows the waveform.

A delay helps approximate the geometric construction. Assigning a physical path to the auxiliary depth would add a premise and still face the quantified causal barrier. The more useful question is whether the additive quantity in [63V](onepath.md) can govern a distribution of registered events.

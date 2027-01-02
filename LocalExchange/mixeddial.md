# 89F · A constant coupling attains the best response between two zeros

[Index](README.md) · [Prior work and test design](mixeddial-protocol.md) · [Program](mixeddial.py) · [Data](mixeddial-data.csv) · [Scan](mixeddial-scan.csv) · [Programs](mixeddial-probes.csv) · [Budget](mixeddial-trials.csv) · [Replay](README.md#replay)

**Mix the waves while they wait.** In the [three-path experiment](darkdial.md) we split a wave, let each part accumulate phase, then recombined them. The best possible halfway warning was 2.94% at half a cycle, with silence at both ends. Let two components exchange amplitude continuously during the wait. The best halfway warning rises to **4.36%** with the same silence and the same budget of phase from the unknown shift.

The winning design has one constant coupling. Its geometry is a right triangle. One side is set by the coupling we supply, the other by the unknown frequency relative to the middle of the range. The length of the hypotenuse determines how far the two-state wave turns. Choose the coupling so either endpoint gives a quarter-turn of the state vector. At the middle the frequency side vanishes, so the turn falls short and there is a measurable return.

![The driven probe exceeds the parallel midpoint optimum at the same width, with both designs reaching certainty after a full turn](mixeddial.png)

This is a design result within ordinary coherent evolution. The extra control can require power, bandwidth and work. Only sensitivity to the unknown shift is charged against the phase budget. The triangle lives in the space of generator components.

## Sharp bound, including imperfect darkness

Let $x\in[0,1]$ be a calibrated frequency increment, constant through a launch. Permit any finite probe and ancillary systems with evolution
$$
 i\dot U_x=(H_0(t)+xB(t))U_x,\qquad
 \int(\lambda_{\max}(B)-\lambda_{\min}(B))\,dt\le W .
$$
Both generators are integrable Hermitian matrices. The initial state, generators and final output effect E are fixed independently of x. Write p for the probability of the event. The coupled angular frequencies have units of radians per second, so W is relative phase per unit shift. Set
$$
 a=W/4,\quad 0<W\le2\pi,\quad
 0\le\eta\le\cos a,\quad d=\arccos\eta,\quad b=\sqrt{d^2-a^2}.
$$
If $p(0),p(1)\le\eta^2$, then throughout the interval
$$
 \boxed{\quad p(x)\ \le\
 \cos^2\!\sqrt{b^2+\big[W(x-1/2)/2\big]^2}\quad}.
$$
One program attains equality **at every input simultaneously**. The common tolerance is on amplitude, with a squared limit on probability. At $W=0$ the event is independent of x and its maximum is $\eta^2$. Larger tolerances than specified are outside this sharp-envelope claim.

### The two-line conventional calculation

Use a unit time interval in normalized units. Prepare the positive eigenstate of the Pauli matrix $\sigma_y$ and measure return to it. With $z=W(x-1/2)/2$ take the constant generator $H=b\sigma_x+z\sigma_z$. Its coefficient of x has spectral width W. In physical duration T divide H by T. Since $H^2=(b^2+z^2)I$ and its expectation is zero, exponentiating gives
$$
 \langle +y|e^{-iH}|+y\rangle=\cos\sqrt{b^2+z^2}.
$$
This is the familiar driven two-state calculation. A coherent pair of classical modes with the same transfer matrix gives the same intensity fraction. The measured event is return to the initial probe state. It is a warning of a shift between the calibrated steps.

For perfect zeros and $W=\pi$ the driven probability at the center is $\cos^2(\sqrt3\,\pi/4)=.0436379$. For comparison the [parallel optimum](darkdial.md) is $\tan^4(\pi/8)=.0294373$. Turning off the drive gives unit return at the center but also 50% at both endpoints. Ignoring those inputs would give the wrong optimization.

## Why no programmed rotations do better

**Reduce to one bounded amplitude.** Purify the input. Remove the common spectral midpoint of B, an overall phase on real inputs. For complex x the resulting propagator is entire by the ordered integral series. On any vector, differentiating its squared norm gives growth bounded in norm by $\exp(W|\operatorname{Im}x|/2)$, as in [89D](phasewidth.md). In the z coordinate this becomes $\exp(|\operatorname{Im}z|)$. For an interior target $t\in(-a,a)$ project $E^{1/2}U_x\psi$ onto its own unit direction at t. Zero output needs no proof. The resulting scalar f satisfies
$$
 f(t)=\sqrt{p(1/2+2t/W)},\qquad |f(\pm a)|\le\eta,\qquad
 |f(z)|\le e^{|\operatorname{Im}z|} .
$$
The bound holds even outside the physical interval because the linear Hermitian generator extends to every real input.

**Interpolate between the alternating peaks.** Write
$$
 C(z)=\cos\sqrt{z^2+b^2},\qquad
 Q(z)=(z^2-a^2)\frac{\sin\sqrt{z^2+b^2}}{\sqrt{z^2+b^2}}.
$$
Both functions are entire by the even power series in the square root. The zeros of Q are simple and exactly $\pm a$ and $\pm r_k$, $r_k=\sqrt{k^2\pi^2-b^2}$ for integers $k\ge1$. At those outer points $C(\pm r_k)=(-1)^k$ and at the endpoints $C(\pm a)=\eta$.

For each interior t, residue interpolation gives
$$
 f(t)=\sum_{s:Q(s)=0} f(s)\frac{Q(t)}{(t-s)Q'(s)} .
$$
For completeness integrate $f(z)/[(z-t)Q(z)]$ on squares with real and imaginary sides at $\pm R$, $R=(N+1/2)\pi$. On the boundary choose the root asymptotic to $z+O(1/z)$. The sine there has magnitude bounded below by a fixed positive multiple of $e^{|\operatorname{Im}z|}$ for large N, using the half-integer real sides and exponential growth on the horizontal sides. Thus $|Q(z)|\ge c R e^{|\operatorname{Im}z|}$ there, for some $c>0$. The contour integral tends to zero. The series converges absolutely because the outer coefficients are $O(k^{-2})$. This uses the classical [sine-type interpolation method](mixeddial-protocol.md) with the two endpoint samples written explicitly.

Here $Q(t)<0$. Both endpoint coefficients are positive since $Q'(\pm a)=\pm2a\sin(d)/d$. For the other samples
$$
 Q'(\pm r_k)=(r_k^2-a^2)\,\frac{\pm r_k\,(-1)^k}{k^2\pi^2}.
$$
Each corresponding interpolation coefficient has sign $(-1)^k$. The triangle inequality thus gives precisely the interpolation sum for C, since C takes the required endpoint values and all the alternating extrema. C itself obeys the growth bound by the physical construction. Hence $|f(t)|\le C(t)$, proving the stated probability bound. It covers all output events and mixed preparations by the first reduction.

**Strict improvement.** At perfect darkness and $0<W<2\pi$, equality at an interior point forces the projected f, with its chosen phase, to equal C at every sample, by equality in that triangle inequality. Interpolation then forces agreement throughout the interval and hence everywhere. A finite parallel apparatus has f a finite sum of pure exponential phases. But $C(u)-\cos u\to0$ on the positive real axis. A finite sum of distinct real-frequency exponentials tending to zero must vanish identically, since its mean square tends to the sum of the squared coefficient magnitudes. This would force $\cos b=1$, impossible for $0<b<\pi/2$. Since the parallel maximum at the midpoint is attained by three paths, the midpoint gain is strictly positive for every such width. At a full cycle $b=0$ and a plain delay suffices.

## A test with a margin

Allow the parallel competitor endpoint probabilities up to $\eta^2=.0001$. For $W=\pi$ let $A=\cos(W/4)$. Subtract the sum of its two endpoint state vectors divided by $1+A$ from the midpoint vector. The remaining norm is at most $(1-A)/(1+A)$ by the same cosine approximation as in [89E](darkdial.md). Each removed vector contributes at most $\eta/(1+A)$ after projection. This gives the conservative parallel ceiling and the ideal mixed target
$$
 p_0=\left(\frac{1-A+2\eta}{1+A}\right)^2=.0335947,\qquad
 p_1=.0436379 .
$$

Set up two coherently coupled modes or a driven two-level probe. Verify W independently from the uncoupled detuning slope and a calibrated duration. Check the reference, visibility, loss, pulse amplitude and linearity of the imposed shift. Include every trigger, bound the effect of missed or extra records, and keep the preselected midpoint test separate from the control scans.

* With ideal endpoint classification, zero warnings in **43,819** independent launches at each endpoint give one-sided upper limits below .0001 at error .0125 each. Any unaccounted endpoint losses require adjusted limits. If those limits or the width calibration fail, the comparison is inconclusive.
* Allow .001 total probability bias at the midpoint under either prediction. With **114,043** independent midpoint launches, use the threshold $(p_0+p_1)/2=.0386163$. Hoeffding bounds either directional sampling error by .025 using the remaining margin $(p_1-p_0)/2-.001$. Together the two endpoint checks and midpoint error cost at most .05 by a union bound, conditional on the external calibration. For statistical calibration reserve additional error from that budget. The rounded threshold is for display.
* Above threshold challenges any single parallel design in this class. Below challenges the specified ideal mixed target with the stated tolerance. There is an intermediate range of other mixed programs. This is a sensitivity calculation. Zero endpoint events may themselves be hard to obtain if the implementation drifts.

A drive area error of .01 at half a cycle produces endpoint probability about .0000751. Replacing x with $\sin^2(\pi x)$ in a two-path phase test can already give unit probability at the midpoint and zero at the ends. This violates the linear coupling premise. Both controls are retained.

## Independent checks and assessment

Run **python3 -B LocalExchange/mixeddial.py** in the [listed environment](README.md#replay). Seed 8906. Direct matrix exponentials agree with the formula to $5\times10^{-16}$ absolute on the scans. Symmetric split evolutions at 16, 32, 64 and 128 steps converge to within $3\times10^{-6}$ on the finest grid. At each of 96 disordered three- and four-level programs the entire span of the two final endpoint states was projected away. None exceeded the pointwise envelope within $10^{-10}$. These numerical probes are diagnostics. The analytic comparison covers the continuum and arbitrary finite dimension.

One constant coupling suffices where a more complicated control schedule might have seemed useful. The shortest standard derivation and the triangle use the same two generator components. The interpolation proof adds an optimality statement, without deriving the physical frequency increment, the conversion to action or the origin of an individual detection. Requiring an extra integer zero is a different constraint. A two-zero optimum cannot simply be reused.

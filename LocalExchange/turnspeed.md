# 83H · A smooth reversal beats the peak-speed rule

[Index](README.md) · [Prior work and test design](turnspeed-protocol.md) · [Program](turnspeed.py) · [Data](turnspeed-data.csv) · [Quadrature](turnspeed-checks.csv) · [Speed](turnspeed-speed.csv) · [Carriers](turnspeed-carriers.csv) · [Log pulses](turnspeed-logs.csv) · [Precision](turnspeed-trials.csv) · [Replay](README.md#replay)

**A rotation at constant speed shifts frequency by that speed. Is that the most a variable rotation could ever do?** For some unusually simple turns, yes. For a general turn, no. A rounded reversal can change energy per unit action by more than its maximum angular speed. The difference is measurable in principle by recording two real waveforms and their energies before and after the control.

![Two real pulse shapes and a rounded reversal on the left. The work at low speed exceeds the proposed ceiling and falls below it at higher speeds.](turnspeed.png)

In the circled example the peak speed is $1/32$ in pulse units. The pulse carries about 2.700 units of action. The proposed limit on added energy is 0.08437. The two independent calculations give about 0.09104, **7.9% over**. The proof below guarantees at least 3.7% over without a numerical Fourier transform. Widening the rounded corner sufficiently makes this example fail to cross the line.

The tempting rule uses **signed** frequency. A wave rotating one way and a wave rotating the other both carry positive energy. A control that mixes the two senses of rotation need not obey the signed rule. This is a classical property of the pulse model. It has no implication for the speed of propagation.

## Exact rule for a family of turns

Use [83G](turngain.md). Write $g=q_1+iq_2$ for two independent real filtered channels, $P=-i\partial_t$ and $H=|P|$ for the Fourier multiplier $|\omega|$. The input action is $\|g\|^2$ and the energy is $\langle g,Hg\rangle$. A scalar complex notation here describes an ordinary planar rotation. It includes both signs of frequency.

For a smooth gate $u=e^{i\theta}$ with bounded derivative define
$$
 W(u)=\sup_{g\ne0}\frac{|\langle ug,Hug\rangle-\langle g,Hg\rangle|}{\|g\|^2}
     =\|u^*Hu-H\|=\|[H,u]\|.
$$
The supremum is over finite-energy inputs in $L^2$. Bounded extension follows from the first [Calderón commutator theorem](turnspeed-protocol.md), separately for real and imaginary parts. The signed generator gives exactly $u^*Pu-P=\theta'$. In particular
$$
 W(u)\ge\|\theta'\|_\infty .
$$
Indeed use $g=e^{ikt}f(t)$ with a fixed smooth compact envelope. As $k\to+\infty$, the excess of absolute over signed frequency tends to zero on both $g$ and $ug$ by dominated convergence in the shifted spectrum. Localize the envelope near a point of nearly maximal absolute speed. Constant angular speed gives equality directly by the shift inequality $||\omega+k|-|\omega||\le|k|$.

**A more local result.** For $u$ a product of factors $(t-x_j-ia_j)/(t-x_j+ia_j)$ with $a_j>0$, or the conjugate of the whole product, we have
$$
 |\Delta E|\le\int |\theta'(t)|\,|g(t)|^2dt,\qquad
 W(u)=\|\theta'\|_\infty .
 \tag{1}
$$
One can also include a constant phase. For a single positive turn the kernel of $u^*Hu-H$ is
$$
 \frac{1-\overline{u(t)}u(s)}{\pi(t-s)^2}
 = \frac{i\overline{v(t)}v(s)}{\pi(t-s)},\qquad
 v(t)=\frac{\sqrt{2a}}{t-x+ia}.
$$
These are symmetric principal values on smooth functions from the difference form of 83G. Telescope the numerator for a product. Each $v_j$ acquires a multiplier of modulus one made from the preceding factors. The operator is a sum of $v_j^* i\mathcal H v_j$ with $\mathcal H$ the norm-one Hilbert transform. Bound each quadratic form by $\|v_j g\|^2$ and sum. The sum of the weights is precisely the angular speed $\sum_j 2a_j/((t-x_j)^2+a_j^2)$. Conjugation preserves the absolute bound. This proves (1), including equality for the supremum by the carrier test. For nonnegative frequencies only, the positive-turn product keeps that support and the signed formula applies exactly. For instance $g=1/(t+i)$ with $u=(t-i)/(t+i)$ gives work per action 1, half the peak.

## A finite counterexample without a fast carrier

Set $y=1/(1+t^2)$ and use the two real signals
$$
 g=A+iB,\qquad A=3y-6y^2+2y^3,\quad B=y-9y^2+8y^3 .
$$
They were selected by testing three rational basis functions and rounding the coefficients of a high-response combination. This is a constructed counterexample. It is not a blind test. First consider the linear response to a small angle proportional to $|t|$. Then round the corner, stop the gate and make the rotation finite.

Use input $e^{-i\eta\phi/2}g$ and output $e^{i\eta\phi/2}g$ with the same base $g$ and real $\phi$. The gate is $e^{i\eta\phi}$. Define $D_\eta=\Delta E/(\eta\|g\|^2)$. For $\eta>0$ and peak $|\phi'|=1$ this is the plotted ratio. The linear value is
$$
 D_0(\phi)=\frac{2}{\|g\|^2}\int \phi(t)\big(A(t)HB(t)-B(t)HA(t)\big)dt.
$$
Differentiate the two quadratic forms at zero. The rational functions and their products with $|t|$ lie in $H^1$. For the needed integrals
$$
 Hy=2y^2-y,\quad Hy^2=4y^3-2y^2-y/2,\quad
 Hy^3=6y^4-3y^3-3y^2/4-3y/8 .
$$
For example start with $H(a/(a^2+t^2))=-\partial_a(a/(a^2+t^2))$ from its exponential Fourier transform, differentiate again in $a$ and set $a=1$. Then $2(AHB-BHA)/y^2$ is
$$
 F(y)=9/2+(63/2)y-157y^2+236y^3-120y^4 .
$$
Using $\int y^j dt=\pi\binom{2j-2}{j-1}/4^{j-1}$ for $j\ge1$ gives
$$
 \|g\|^2=55\pi/64,\qquad
 \|Hg\|^2=353\pi/128,\qquad
 \int(1+t^2)|g|^2dt=111\pi/32 .
$$
Substitution on the positive half-line and evenness give
$$
 D_0(|t|)=\frac{\int_0^1 F(y)dy}{55\pi/64}
 =\frac{35/12}{55\pi/64}=1.080324\ldots .
$$

### Smoothing and finite strength

Put $\delta=1/200$, $R=16$ and $\eta=1/32$. Let $S(x)$ rise smoothly from zero to one on $[0,1]$, constant beyond it with $S(1-x)=1-S(x)$. In the code it is the logistic function of $1/(1-x)-1/x$ on the open interval. Take
$$
 \phi(t)=\delta/2+\int_0^{|t|}\big[S(r/\delta)-S((r-R)/R)\big]dr.
$$
It agrees with $|t|$ between $\delta$ and $R$, has peak slope 1 and is constant beyond $2R$. One can subtract the exterior angle to make the gate the identity there. This only rotates input and output by constant angles.

* Inside the rounding interval $|\phi-|t||\le\delta/2$. Cauchy–Schwarz bounds the error in $D_0$ by $\delta\|Hg\|/\|g\|$.
* Beyond $R$ the angle error is at most $|t|-R$ and $|F(y)|<5$ from the polynomial. Integrate $5(|t|-R)/t^4$ there and divide by $\|g\|^2$.
* In the pair integral (1) of 83G the exact difference divided by $\eta$ replaces the linear kernel by that kernel times $\operatorname{sinc}(\eta(\phi(t)-\phi(s))/2)$. Indeed the numerator after the two opposite preparations gives $2\sin(\eta(\phi(t)-\phi(s))/2)\Im(g(t)\overline{g(s)})/\pi$ when the common denominator is $(t-s)^2$. Using $|1-\operatorname{sinc} x|\le |x|/2$ by integrating $1-\cos$ and the slope bound gives an error at most $\eta\|g\|_1^2/(4\pi\|g\|^2)$. Weighted Cauchy–Schwarz bounds $\|g\|_1^2$ by $\pi\int(1+t^2)|g|^2dt$.

Together
$$
 D_\eta\ge\frac{35/12}{55\pi/64}
 -\delta\sqrt{353/110}-\frac{5}{3R^2\|g\|^2}
 -\frac{\eta}{4}\frac{222}{55}
 >1.0374 .
$$
This disproves the peak-speed rule for a smooth reversal of finite duration. The same pulse with either base component removed gives equal energies by conjugation symmetry, since the half-angle preparations are opposite. Reversing the sign of the second base component reverses the work.

### A second way to see why the reversal matters

For $\phi=|t|$ write $t=\pm e^x$ and take the even signal $g(t)=|t|^{-1/2}e^{ikx}\sin(\pi x/h)$ on $0<x<h$ and zero otherwise. The factor $|t|^{-1/2}$ makes action ordinary squared amplitude in $x$. In the pair formula for $D_0$, same-side pairs give $1/(2\sinh(u/2))$ and opposite-side pairs $\sinh(u/2)/(2\cosh^2(u/2))$, with $u=x-x'$. These follow by dividing the radial difference by the squared distance and multiplying by $e^{(x+x')/2}$. Thus $D_0$ is
$$
 \frac{1}{\pi}\int_0^h \sin(ku)
 \left[(1-u/h)\cos(\pi u/h)+\sin(\pi u/h)/\pi\right]
 \left[\frac1{\sinh(u/2)}+\frac{\sinh(u/2)}{\cosh^2(u/2)}\right]du .
$$
The bracket with $h$ is the normalized overlap of the two sine envelopes. It tends to one and has magnitude at most one. The remaining integrand is bounded at zero and decays exponentially at infinity. The limit is $\tanh(\pi k)+2k/\cosh(\pi k)$. For the first term expand $1/\sinh(u/2)$ as a geometric series and use the logarithmic derivative of the product for $\cosh(\pi k)$ over positive half-integers. For the second integrate by parts and use the Fourier transform of $\operatorname{sech}(u/2)$, obtained by $s=e^u$ and the beta integral. At $k=1/2$ the limit is 1.31569. At $h=2$ it is only about 0.270 for that frequency. The opposite-side pairs account for all of the excess above the same-side term. This argument concerns linear response. The finite rational example avoids extremely large time ranges.

## Numerical and experimental checks

* [Pair integration](turnspeed-checks.csv) uses the sine formula directly, analytic diagonal limits and intervals extending to infinity by inversion. Varying quadrature nodes and the smooth-step interpolation grid separately gives 1.07907520 for the example. [Direct Fourier calculation](turnspeed-data.csv) integrates the positive energy of each actual waveform. Half-window 256 at 1,024 samples per time unit failed a $10^{-5}$ agreement check by giving a difference 0.0001124. Extending to 1,024 at 512 samples per unit gives a difference 0.0000072. Rounding over 0.5 instead of 0.005 lowers the ratio to about 0.972. The [speed scan](turnspeed-speed.csv) uses a shorter half-window 128 and is for illustration. These are truncation checks, without statistical sampling.
* [Carrier checks](turnspeed-carriers.csv) approach 1.99976 against peak 2. The one-sided rational example has a slow tail. Its finite FFT gives 1.00500 at half-window 128 and 1.00031 at 2,048 against exact 1. A small excess from that grid would be spurious. [Logarithmic pulses](turnspeed-logs.csv) separately test the response formula.
* A prospective test would use the calibrated two-channel line and filters of 83G with the finite rational input above. Measure the energy difference of both raw fields, divide by independently verified action and peak speed in the same units. Include tails, timing, filter and wave-shape errors in the budget. For one selected setting with independent launches, a bound of 0.01 on total systematic error of the normalized mean and sub-Gaussian proxy deviation at most 0.1 per pair, 256 pairs give a one-sided 1% margin including bias of 0.02897. Reject the proposed ceiling above 1.02897. A mean below 1.05010 challenges the simulated gate value under the same precision assumptions and a separate one-sided 1% rule. These are prospective, with combined size at most 2%. Other scans are controls. No measurements were made.

The real-space argument isolates the interference term lost in a signed-frequency shortcut. Ordinary Fourier optics gives the same answer with the same input and gate. The work counts net energy added to the wave. A passive operation preserving its canonical phase is already excluded by 83G. The next physical issue is the cost of reproducing such a rotation on the **mean** of a quantum field while allowing extra fluctuations.

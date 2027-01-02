# 61L · Two timed pulses put a lower bound on response time

[Index](README.md) · [Prior work and test design](two-windows-protocol.md) · [Program](two-windows.py) · [Data](two-windows-data.csv) · [Controls](two-windows-tests.csv) · [Replay](README.md#replay)

A pair of timed flashes can do two jobs. It can disprove the claim that the delayed dimmer path always gives the smaller response. If the claim holds, interference between the flashes puts a **minimum price in time** on that coherence. The first comparison needs only a few readings. The time estimate additionally needs the receiver's total sensitivity across temporal modes.

![The same pair can reverse the optical order at one phase and conceal the effect at another. The timing bound is conservative in the protected examples.](two-windows.png)

## A probe requiring no trace calibration

Use the [61J convention](coherent.md) with a fixed observation time. The variable $t$ is the age of a sample in units of the maximum delay. Let $u$ be a **recent** unit waveform and $v$ an **older** one, with disjoint supports. Choose a delay $\tau$ large enough that the entire recent signal has yet to arrive and the older one has arrived. Write $z=S_\tau^\dagger v$ for the shifted older signal. For the quadratic response $Q$ let
$$
A=\langle u,Qu\rangle,\quad B=\langle v,Qv\rangle,\quad
C=\langle u,Qv\rangle,\quad F=\langle z,Qz\rangle .
$$
Take the inner product linear in the second argument. The four phase readings $p_\theta$ on $(u+e^{i\theta}v)/\sqrt2$ determine $C$ by
$$
2C=p_0-p_\pi+i(p_{3\pi/2}-p_{\pi/2}).
$$
Assume a linear response in the input intensity matrix, or the conventional quantum effect on normalized one-photon inputs. A nonlinear voltage-to-click curve must be independently calibrated and inverted before interpreting a voltage effect this way.

If the order holds on all inputs at this one lag then
$$
\boxed{|C|^2/A\le B-wF}
$$
for $A>0$. Indeed the signal $v+\alpha u$ has open reading $B+2\operatorname{Re}(\bar\alpha C)+|\alpha|^2 A$ and delayed reading $wF$. The least open reading is at $\alpha=-C/A$. For a unit input divide both readings by $1+|\alpha|^2$. This is the usual Schur complement. It checks the whole two-dimensional subspace. For $A=0$ positivity forces $C=0$ and only $B\ge wF$ remains.

**Example.** Set $w=1/4$ and use normalized rectangular modes in $[0,1/12]$ and $[9/12,10/12]$. Delay by $8/12$ so that $z$ lies in $[1/12,2/12]$. Set $A=F=0.20$, $B=0.05$ and $C=0.08$. This is a valid effect on the three modes with zero other cross terms. Its two-mode block has eigenvalues between zero and one. On isolated $v$ the two paths give identical readings. On $(v-0.4u)/\sqrt{1.16}$, open and delayed readings are **0.01552 and 0.04310**. Changing $C$ to $0.08i$ leaves the isolated readings unchanged and hides the reversal at that phase. The [controls](two-windows-tests.csv) recover it with a quarter-cycle adjustment. A zero cross term passes this local test but proves nothing for other modes.

## A finite cost in mean lag

Now require order for all shifts in $[0,1]$, and assume a finite total sensitivity normalized to $\operatorname{Tr}Q=1$ as in [61K](purity.md). Put $a=\sqrt w/(1+\sqrt w)$. Let the support of $v$ lie in a region $Y\subset[a+d_B,1)$ while $Y-\tau\subset[0,a-d_A]$, with $d_A,d_B>0$. The earlier condition on $u$ remains necessary. Then
$$
\boxed{m(Q)-\frac{\sqrt w}{1-w}\ \ge\
\frac{\min(d_B,d_A/w)}{1-w}\,(B-wF)
\ \ge\ \frac{\min(d_B,d_A/w)}{1-w}\frac{|C|^2}{A}.}
$$
If the measured effect has trace $L$ instead, divide the right hand terms by $L$. An upper bound on $L$ suffices for a conservative lower bound. This $L$ is total response across orthogonal modes, distinct from a bound on the slope of a detector. Multiply by the physical maximum delay to recover time.

**Proof.** Write $q$ for the normalized age density. The positive operator $Q-wS_\tau Q S_\tau^\dagger$ has expectation $B-wF$ on $v$. Its trace restricted to $Y$ is at least this expectation and equals $\int_Y[q(t)-w q(t-\tau)]\,dt$. On the first interval write $q=(1-w)g$, where $g=(q-wS_1q)/(1-w)$ on the whole half-line. Its fold $h$ equals the fold of $q$. Thus $g=h-b$ on the first interval, where $b\ge0$ integrates to the mass of $g$ outside that interval. Write $M$ for the essential supremum of $h$ before $a$. The restricted trace is at most
$$
(1-w)\left[
\int_Y(h-wM)+w\int_{Y-\tau}(M-h)+w\int_0^1 b
\right].
$$
The first two integrals inside the brackets, with their coefficients, are bounded together by $\max(1/d_B,w/d_A)$ times the within-interval gap of [61K](purity.md#1-the-sensitivity-densities-must-converge). The last integral before its coefficient is at most the excess number of whole intervals, by the formula there for $g$. Since $\max(1/d_B,w/d_A)\ge w$, adding the two bounds proves the claim. All terms are nonnegative. The argument works for any waveform on each indicated interval.

For the example intervals $d_B=5/12,d_A=1/6$, so the multiplier is $5/9$. The deliberately violating example above cannot be used to infer a mean lag. In a **protected** example with two equal lobes of width $1/12$ the response values are $A=C=1/48,B=1/32,F=1/24$. The excess mean is at least $5/432=0.01157$ from the probe. The actual excess is $5/12=0.41667$. This local bound can be loose.

## Checks and an instrument proposal

The [code](two-windows.py) builds ordered responses by averaging translates of a two-lobe mode against the [optimal age density](purity.md). In that seed the lobe separation is $3/4$ and the older lobe has weight $x$. For lobe width $h$ the seed mean, and thus the excess, is $h/2+3x/4$. It integrates products of rectangular overlaps by two-node Gaussian quadrature on each interval between their breakpoints. The integrands there are at most quadratic. Direct combined-field projections, phase reconstruction and the bounds agree within $10^{-9}$ over five widths, fifty weights and eleven phases, seed 614491. [Data](two-windows-data.csv) retain the zero-phase curves. The other phases check the complex signs.

For the single [registered comparison](two-windows-protocol.md) use a calibrated source of unit excitations in the specified coherent two-bin superposition. The three-mode effect can be realized by mixing into its eigenbasis and detecting each output with its eigenvalue as efficiency. Count all pulses with a fixed readout deadline, independently randomized between the two conditions with 100,000 independent trials in each fixed block of data. Calibrate phase, pulse overlap, time origin, dark rate, input occupation, recovery and transmission. Record excluded late energy separately. Require total error at most 0.002 per rate and count missing trials unfavorably. Under ordering the observed mean difference is at most 0.004 including bias. Reject above 0.016. The two-sample Hoeffding error is at most $\exp[-100000(0.012)^2]<5.6\times10^{-7}$ plus calibration failure. For the specified real control the adverse mean gap is 0.02359, giving power above 99.68% by the same inequality. The other phases are controls. Using the most favorable phase selected on these data requires an additional test.

The ideal one-excitation response here is ordinary quantum mechanics. Passive classical waves have exactly the same mean quadratic transfers. Equating an analog fraction with a chance of firing would be a further assumption. This test diagnoses the operating premise of a specified device. An upper bound on the best mode **without knowing its support** still needs a global argument.

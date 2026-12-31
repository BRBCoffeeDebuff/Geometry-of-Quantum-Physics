# 67C · The price of hiding a delay

[Index](README.md) · [Prior work and test design](erasepath-protocol.md) · [Program](erasepath.py) · [Data](erasepath-data.csv) · [Band](erasepath-band.csv) · [Calibration](erasepath-grid.csv) · [Trials](erasepath-trials.csv) · [Replay](README.md#replay)

Two pulses arrive a little apart. Suppose the detector could tell them apart by any difference in the incoming wave. Can a filter send just their common part to the detector?

**Yes for a known delay. With a whole interval of uncertain delays the answer depends radically on the pulse model.** For ideal rectangular waves a filter can keep 87.5% of each arm's action even if the delay can be anywhere between zero and a quarter pulse width. For a finite-action pulse with frequencies bounded below, exact matching over any open delay interval forces both filtered waves to vanish. Even a filter with unlimited memory cannot avoid this constraint.

This changes how we should read [the switched train](beforetail.md). Perfectly separated time slots are useful idealizations. Two different positive-frequency amplitudes cannot agree exactly over any earlier time interval, then separate in a later tail. A reference to an exact complex field is a strong assumption about what the detector can read.

![A matched mode weights each edge at half strength. The triangle loses its advantage as delay grows in the rectangular model.](erasepath.png)

## What the filter must keep

Take the [three static settings](watchedtap.md) and the [delayed arm](earlypiece.md). Let $f$ be a unit vector in the space of square-integrable complex amplitudes. The surviving tapped arm carries $f_d(t)=f(t-d)$, with any specified carrier compensation included in this vector. We use the full waves and allow a common delay before latching. No time selection is used. At A the difference between its AB and AC waveforms is

$$
 \frac{1-e^{i\pi/3}}{2\sqrt2}(f-f_d).
$$

At B the multiplier is its complex conjugate. The tap C repeats exactly. Thus a fixed local complex-linear contraction $K$ must satisfy $Kf=Kf_d$ at each allowed delay. A contraction increases no input norm. This is passivity for the chosen action norm, with no claim of zero work for a clock, a switch or a memory.

Let $M$ be the closed span of the differences. Each lamp has the sharp bound

$$
 \|Kf\|^2=\|K P_{M^\perp} f\|^2\le H,\qquad H=\|P_{M^\perp}f\|^2.
$$

If $H>0$, take the unit vector along the projected wave, take the inner product with it and emit that coefficient into one common normalized mode. This attains equality. It is the standard projection construction in the [literature screen](erasepath-protocol.md). Rejected modes must be inaccessible to the lamp. This construction can require collecting the entire signal. In a finite slot model one can buffer the slots and use a unitary mixer with the selected unit vector as its first row.

The accepted repeated A and B powers are now each $H/2$ and C retains $1/2$. For one incident photon the ideal mean disagreement over AB, AC, BC is

$$
 S=\frac{H+(1+H)/2+(1+H)/2}{3}=\frac{1+2H}{3}.
$$

Separate filters obey the same upper bound because their two individual transmissions are each at most $H$. To beat the triangle value $2/3$ requires $H>1/2$ even without count noise. This uses the ordinary one-photon prediction for a passive mode transformation with vacuum auxiliary inputs. A classical wave gives the same power table and needs an additional rule for individual marks.

## One known delay

Write $\rho=\langle f,f_d\rangle$. Project away one vector $f-f_d$ to get

$$
 H=1-\frac{|1-\rho|^2}{2(1-\operatorname{Re}\rho)}
 =\frac{1-|\rho|^2}{2(1-\operatorname{Re}\rho)}.
$$

If $f_d=f$, take $H=1$ separately. At real overlap the answer simplifies to $(1+\rho)/2$. A relative phase error alone, $f_d=e^{i\epsilon}f$ with $e^{i\epsilon}\ne1$, forces $H=0$ however small the error is. A filter can discard the direction of a difference. It cannot discard a multiple of the only wave it needs. This example concerns the fixed reference and exact complex equality.

For true translation with finite second angular-frequency moment, $\rho=\mathbb E e^{i\omega d}$ in our convention. Taylor expansion under the spectral probability measure $|\hat f|^2d\omega$ gives

$$
 \lim_{d\to0,\,d\ne0} H=\frac{\operatorname{Var}(\omega)}{\mathbb E\omega^2}.
$$

The numerator in the formula for $H$ is $\operatorname{Var}(\omega)d^2+o(d^2)$ and the denominator is $\mathbb E\omega^2 d^2+o(d^2)$. Finite second moment justifies both by dominated convergence. Without phase correction a narrow optical band can therefore lose almost all its light. For a flat band of width one in cycles per time and center 10, the limit is $1/1201$. Subtracting the known carrier phase replaces $\omega$ by $\omega-\mathbb E\omega$ and gives limit one. At center 25 the uncorrected limit is $1/7501$. Fixing the phase for a known delay and tracking an unknown delay are different physical controls.

An ordinary linear **time-invariant** filter cannot attain this projection at nonzero delay for a continuous spectrum. In frequency space each output multiplier times $(1-e^{i\omega d})\hat f$ must vanish. The parenthesis vanishes on a countable set of zero measure, even with a constant phase correction. Hence the filtered signal vanishes almost everywhere. A clocked mode sorter is a substantive apparatus change.

## A continuum of delays in the envelope model

For $f=\mathbf 1_{[0,1]}$ and all $0\le d\le D$, an accepted analyzing mode $g$ must give a constant integral on every interval $[d,1+d]$. By absolute continuity this is equivalent to $g(t+1)=g(t)$ almost everywhere on $[0,D]$. Put $D=m+r$ for integer $m\ge0$ and $0\le r<1$. Inside $[0,1+D]$ the value at $0\le u<1$ must appear

$$
 c(u)=\begin{cases}m+2&u<r,\\m+1&u\ge r\end{cases}
$$

times. Any component outside that range wastes norm. By weighted Cauchy–Schwarz,

$$
 \left|\int_0^1 g(u)\,du\right|^2
 \le \int_0^1 c(u)|g(u)|^2\,du\ \int_0^1\frac{du}{c(u)}.
$$

Equality holds for $g$ proportional to $1/c$, repeated as required. Therefore $H=(1-r)/(m+1)+r/(m+2)$. For $D=1/4$ the accepted mode weights both edges half as strongly as the middle, retaining $7/8$. A flat integrating mode keeps just $1/(1+D)=4/5$. Projecting onto the prompt wave keeps it all but leaves a difference of .08839 at a repeated lamp for the largest delay. The triangle premise then fails.

## Why the same argument fails for physical spectra

Suppose the normalized spectral amplitude is square integrable with frequencies bounded below. Even subtracting a fixed carrier leaves such a lower bound. Choose any output vector $v$. The scalar function

$$
 b(d)=\langle v,Kf_d\rangle
 =\int_{\omega_*}^\infty \overline{\widehat{K^\dagger v}(\omega)}\hat f(\omega)e^{i\omega d}\,d\omega
$$

has an integrable spectral density by Cauchy–Schwarz. It is continuous up to the real axis and analytic in the upper half-plane. If $Kf_d=Kf$ on an open interval, $b(d)-b(0)$ has zero boundary values there. Schwarz reflection across a smaller interval and the identity theorem give a constant function throughout. The Riemann–Lebesgue lemma sends that constant to zero at large real delay. As $v$ was arbitrary, $Kf=0$. This proof even allows noncausal bounded linear processing. It excludes a discrete line at the compensation frequency and retuning $K$ according to the actual delay.

The rectangle has arbitrarily negative envelope frequencies. No finite carrier shift can remove them. Likewise the [positive-frequency uniqueness theorem](erasepath-protocol.md) applied to the **difference** of two such finite-action waves forbids exact complex equality on a time interval unless they agree everywhere. This limits [67A](beforetail.md) and [67B](decaytrain.md) when interpreted literally. It does **not** forbid equal real local signals over an interval, equate the analytic signal with an observable available instantaneously, or allow signalling into the past. No bound here says how well a detector can resolve a small difference.

## Verification and a proposed measurement

The [envelope check](erasepath-data.csv) eliminates differences between shifted waveforms on 16 and 64 bins per pulse, then tests 99 independent interior delays per case by integrating the overlaps. The two solutions agree within $10^{-9}$ including the held-out widths. The [band check](erasepath-band.csv) projects the spectral difference directly with 12 and 40 quadrature nodes and compares with the stable sinc formula within $10^{-8}$. Subtracting almost equal squared overlaps loses precision. The compensated case is the row with zero carrier.

A [finite calibration](erasepath-grid.csv) gives a deceptive result. For the compensated flat band, matching seven delays from 0 through 1 on a uniform grid gives $H=.207071$ and calibration residuals below $10^{-14}$. At the extra delay $.37/6$ the amplitude difference is $8.42\,10^{-8}$. It is small and nonzero. With just three calibration delays the extra error is .00334. Direct null-space projection agrees at 32 and 56 quadrature nodes. An alternative computation uses $H=1/(\mathbf 1^\dagger G^{-1}\mathbf 1)$ for the Gram matrix of the translated waves. This follows by minimizing the squared norm of a vector with unit overlap against all of them. The normal equations lose about $3.1\,10^{-8}$ at seven delays, with condition number $2.8\,10^{10}$. We kept that failed precision check.

For $D=1/4$ the envelope model predicts **91.67%** ideal and **75.445%** noisy disagreement. Use the [66W number mixture](watchedtap.md), .85 efficiency and .0001 dark probability at each recovered early counter. Direct enumeration and silence probabilities agree within $10^{-10}$. Read all four flags ABCR, where R is an ideal isolated monitor for either rejected output. No flags are used for selection. The [simulation](erasepath-trials.csv) gives 22,636 points from 30,000 launches. A score above .71 with independent uniform choices and launches and at most .015 adverse bias gives a false rejection bound $\exp[-60000(.71-.015-2/3)^2]$ and a miss bound $\exp[-60000(.754449-.015-.71)^2]$.

These are conditional estimates for an ideal mode model. A real instrument would need independent bounds on all routes by which a setting could reach the reader, including the rejected light, memory, timing and carrier control. A handful of calibrated delays cannot establish that. We should drop **exact** passive cancellation over an uncertain interval as the basis of a physical test. Return instead to the energy question. If a lamp can use a shared random number to imitate a single arrival, what local store has to pay for a full mark when the incident wave has split?

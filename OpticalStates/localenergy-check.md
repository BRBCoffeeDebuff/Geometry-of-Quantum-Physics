# 42I · Two integrations and one signed reference

[Guide](localenergy.md) · [Proof](localenergy-proof.md) · [Frozen comparison](localenergy-protocol.md)

## What an instrument can measure

Prepare the one-cycle or four-cycle signed field, each with unit energy and duration in chosen units. Mix with a phase-locked copy of the one-cycle field on a balanced, flat, real two-port mixer. Calibrate delay, polarity, gain, bandwidth, preparation jitter, reference purity and loss independently. Use a fresh trigger per preparation. The difference output is $(v-v_1)/\sqrt2$. Its energy in units of one input energy is $1-\int v v_1\,dt$, equal to zero or one because the four-cycle trace is orthogonal to the first. Half the combined energy exits there for four cycles. An ordinary power measurement without the reference cannot separate the examples. Ideal sharp edges are mathematical limits, so bound the contrast error from the measured input shapes first.

Use the bounded normalized contrast $C=(E_+-E_-)/(E_++E_-)$ and statistic $1-C$ on $[0,2]$, with a predefined value of one for an empty read and a separate missed-trigger log. Here $E_\pm$ are integrated output energies. Assume the two mean predictions are independently calibrated within .01 including misses and normalization bias. Choose four cycles at sample average at least .5. The bounded Hoeffding calculation gives **39 independent launches** for error at most .01 in either direction. The range has length two even though the two ideal means differ by one. This is the primary wave test. It needs an analogue field or enough energy to control meter noise. No photon-count interpretation of the field contrast is required.

An alternative coherent quantum test takes the action of $v_1$ as one photon on average by a separate overall intensity calibration. All modes on the difference output feed one threshold detector. The mean incident number is $A((f-f_1)/\sqrt2)/A(f_1)$, either zero or .480446. With efficiency .70 and dark rate .001 the click probabilities $1-.999e^{-.70\bar n}$ are .001 and .286314. The [same decision method](localenergy-test.csv) on one bit gives 131 launches with midpoint .143657 and bias .01, if used alone. Check gate tails, response across frequency, false clicks, dead time and recovery on every trigger. This uses a coherent-state vacuum law and one calibrated action unit. It is a separate design, with no second discovery claim.

Neither test measures relative entropy in one shot. The relative entropies are predictions derived from the power profile **under the specified current model**. The sign control detects a difference ordinary waves already predict. An unexpected result would challenge waveform, response and state assumptions before any fundamental conclusion.

## Action by two independent methods

For zero-integral compact $v$, inserting an exponential high-frequency regulator and using
$\int_0^\infty e^{-\epsilon k}(\cos(kx)-1)\,dk/k=-\log(1+x^2/\epsilon^2)/2$ gives

$$
 A=-\pi^{-1}\iint v(t)v(u)\log|t-u|\,dt\,du.
$$

A change of time unit adds a constant that cancels. For bounded compact steps the logarithmic limit is integrable. The second antiderivative of $\log|x|$ used on each bin pair is $x^2\log|x|/2-3x^2/4$, zero by continuity at zero. The first two half-bins give $\log(2)/\pi$. The same routine computes the [difference wave](localenergy-control.csv).

Independently, put $\theta=\omega/(2m)$ for the alternating profile. The squared jump polynomial is $G(\theta)=4\sin^2(m\theta)\tan^2(\theta/2)$ with removable zeros or poles evaluated by limits. Fold the positive frequencies by its period $2\pi$. This gives

$$
 A=\frac1{\pi(2m)^2(2\pi)^2}\int_0^1 G(2\pi u)\,\zeta(3,u)\,du .
$$

The Hurwitz zeta sums all high-frequency periods. [Quadrature](localenergy-grid.csv) at order 12 misses most of the 64-cycle action. Order 1,024 agrees to below $10^{-10}$ across the [seven cases](localenergy-data.csv). The separate midpoint estimate of primitive norm fails when the clock misses sign changes and converges more slowly. Only the action comparison uses the $10^{-7}$ target.

## Cutting off the spectrum

For 1 and 4 cycles project sharply at $R=2\pi p$, $p=16,64,256,1024,4096$. Both centered transforms vanish there. Up to a constant phase their real coefficient is $z(\omega)=2\sin(\omega/2)\tan(\omega/(4m))/\omega$. After projection let $c$ be the norm and $V$ the squared norm of the projected derivative in frequency, using measure $d\omega/(2\pi)$. No derivative delta appears at these zeros. Original centered time second moment is $1/12$. By disjoint frequency supports the squared norm of $(t-1/2)(v_R-v)$ for the normalized projection is $1/12-V+(1/c-1)^2 V$. Sum $4\pi$ times those square roots to estimate the uniform bound of the [proof](localenergy-proof.md). This is numerical evaluation of an analytic inequality, without interval arithmetic certification.

Directly reconstruct the low-pass waves from sine integrals at the bin edges. Sample all intervals with endpoints on the grid from −1 to 2 by eighths, using four then sixteen time cells per frequency period count per unit time. [Refine frequency integration separately](localenergy-orders.csv). At the last cutoff the sampled maximum is .00001946 while the evaluated bound for all intervals is .09755. The action gap is .17804. A clock dilation by $R$ keeps the example inside angular frequencies $[-1,1]$ with energy $1/R$. The stronger fixed-energy proof starts with smooth examples and is independent of this simulation.

Run [localenergy.py](localenergy.py) and [localenergy_plot.py](localenergy_plot.py) per [Replay](README.md#replay). Six tables and a figure reproduced byte for byte. Deterministic integrations use no random seeds.

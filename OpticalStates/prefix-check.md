# 39J · Measure the signal before the final switch

[Reader](prefix.md) · [Design](prefix-protocol.md) · [Proof](prefix-proof.md)

## An electrical comparison

Use the two power-normalized streams, timescale $\tau$ and independent circumference calibration $L$ of [39I](turns-check.md). The instrument under test maps these streams to two other waveforms. Prepare one stream at $L/\tau$ and the other at zero. Make a random isolated choice at $3\tau/4$ between continuing and reversing the first drive to $-3L/\tau$. Record the complete inputs, output waveforms, encoder angles, resets, control work and the time the switch could first have influenced the device. Time gates are fixed in advance. Include all launches, blanks, losses and recovery intervals. Test for timing, spectral and amplitude clues using independent upstream monitors and separate randomization hardware.

The dimensionless primary reading on a returning trial is
$$
Z=\operatorname{clip}_{[0,1]}\left[
\frac{1}{\sqrt2 L}\int_0^{3\tau/4}(v_{1,\mathrm{out}}+v_{2,\mathrm{out}})\,du\right].
$$
The coherent signed sum requires a common time and sign reference. No photodetection or postselection on output winding is involved. The [projection bound](prefix-proof.md) and equality of early laws give $Z\le0.530330086$ almost surely under the ideal compact model. Ordinary undelayed mixing gives $0.75$ on every trial. Clipping preserves both predictions.

For 329 independent returning trials and total adverse expectation shift 0.02 per side, the cut is 0.64016504. With $d=0.08983495$ the [sum of two Hoeffding bounds](prefix-test.csv) is $2\exp(-2\cdot329d^2)<0.01$. A minimum mean above the cut challenges the compact, causal, energy-limited model. A maximum mean at or below the cut challenges the specified ordinary undelayed response. Record uncertain launches with interval $[0,1]$. The randomly chosen input is an intervention. Keep and publish the steady trials as well. With fair independent choices, 329 returning trials require 658 total launches **in expectation**. Decide the number by preparation labels alone. The risk calculation applies to the one specified comparison, conditional on independently validated controls.

## What has to be established separately

* A steady **per-record** energy cap of $L^2/\tau$ and closure of both outputs are strong premises. A mean bound cannot be substituted in the proof. Independently measure energy delivery, external sources, memory preparation and final angle. A lossy detector hiding the last part of a turn or a reset outside the gate does not establish closure. Finite samples cannot prove an almost-sure constraint. An independently bounded exceptional fraction $\epsilon$ can cost up to $\epsilon$ on the clipped score. Otherwise claim only a test of the joint specification.
* At an energy cap of 1.01 instead of 1 the [upper limit](prefix-power.csv) rises to 0.57363. This alone exceeds the 0.02 bias allowance. Use the formula with a separately certified cap. A sufficient bound on integrated area error in the projected direction is the sum of the two absolute area errors divided by $\sqrt2 L$. Clipping is 1-Lipschitz. Include gain, angle and delay uncertainty, as well as the effect of any possible difference in the early input laws. A total variation bound $\epsilon$ on those laws gives at most $\epsilon$ in clipped expectation for a common causal response.
* The exact shared start is appropriate to an actively switched source. Two distinct strictly band-limited traces cannot agree on an open interval. A finite-band reconstruction using later data can leak information into earlier times. Use a causal acquisition chain, verify its impulse response and fix the integration window at the actual outputs. If a delay, when credited, lets the device use the ending, apply the delayed theorem. Do not silently align the traces after the experiment.
* A normal wave splitter has no reason to close an auxiliary dial on the steady drive. A single-photon state has no such prescribed signed mean. The result rules out a combination of added premises. It is neither an optical anomaly nor evidence for or against a physical future boundary.

## Independent checks and broken controls

Run [prefix.py](prefix.py) and [prefix_plot.py](prefix_plot.py) as in [Replay](README.md#replay). No random trials or seeds. The [five input budgets](prefix-data.csv) cover both sides of the half-period threshold. For each fixed grid, least squares on all remaining velocity bins enforces each candidate integer endpoint. Separately, constrained optimization on the complete two-channel record maximizes the measured projection. At cap one a unit endpoint exhausts the norm budget and is treated exactly. Larger caps test the nonsaturated cases. The endpoint square searched is $[-2,2]^2$ since the largest projection cap is three, and the nearest destination for steering has coordinates zero or one.

The first SLSQP run with tolerance $2\times10^{-12}$ reported a line-search failure on the 12-bin, quarter-period, zero-endpoint case even with constraint residual about $5.34\times10^{-11}$. At tolerance $2\times10^{-10}$ every case passed, including independent checks of the constraints and $10^{-8}$ agreement with the analytic extrema. The [grid](prefix-grid.csv) separates optimization accuracy from timing error. Rounding 0.9 to the nearest of 12 bins changes the energy by 0.34315. With 96 bins the error is $-0.06863$. The primary three-quarter time is exactly on every grid.

[Controls](prefix-controls.csv) show why all three conditions matter. The ordinary linear mixer fails closure. Keeping the DC input separately gives different early outputs on identical starts. Delaying the playback permits a reversal halfway through its output. A powered correction after the decision can finish at $(1,1)$ using 2.51472 energy units. Keeping just the original axis attains the compact projection limit while failing balanced mixing. An incorrect sign on the second channel gives zero projected area. The [profile](prefix-profile.csv) traces the earlier deadline limits for other switch times. The curves are mathematical predictions.

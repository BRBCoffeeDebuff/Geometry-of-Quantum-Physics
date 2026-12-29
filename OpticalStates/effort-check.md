# 39R · Check the push as well as the reading

[Reader](effort.md) · [Optimality](effort-proof.md) · [Bounds](effort-bounds.md) · [Protocol](effort-protocol.md)

## A measurement that could fail

Program the trial marked **20-0-s** in the [array](effort-trial.csv) using the slope-to-weight rule in the [proof](effort-bounds.md). This is one of the cases with a modest cost. Mix the 20 parallel signals equally into one incoming channel, leaving the orthogonal combinations in vacuum. On a blank this mixing is unnecessary. Suspend free pointer motion during the coupling. Prepare a centered Gaussian with momentum variance about 9.1127 and position variance about 0.0274343. Read its position at the end. Keep every attempt, including saturation and trigger failures.

* In separate calibrations use the field off and the coupling disabled to verify pointer preparation, resolution and recovery. Independently map the signed impulse response and mode overlap with coherent reference probes. Check both signs at full input on held-out repetitions. The mean reading should be about $\pm2.2698$. Measure outgoing power through the entire response and subtract the baseline with coupling off. The expected excess on a blank is $6.57\hbar/\tau$. Require a combined deterministic uncertainty below $0.1\hbar/\tau$ for this work check. Any calibrated energy discrepancy larger than that allowance plus the sampling interval challenges the implementation. Count the common pointer cost once.
* For the primary blank comparison, the vacuum alone gives variance 0.0917668. The position readout includes the independent initial pointer uncertainty and gives 0.1192011. At absolute calibration error up to 0.002 per variance, threshold the unbiased sample variance at 0.1054839 over 2,000 independent blank launches. Above that midpoint reject the calculation that omits pointer noise. Below it reject the stated finite-pointer prediction against that alternative. Under the two specified normal laws the exact chi-square tails after adverse calibration are below 0.00008 and 0.00056 respectively. [Trial calculation](effort-test.csv). Only this comparison has a preassigned error rate. Additional windows and energies are diagnostics. Failed assumptions of normality, independence, fixed response or common recovery invalidate these tails. A discrepancy then needs a noise and timing investigation.
* The classical forced line with the same stochastic quadrature covariance and pointer preparation gives the same output. Classically the two initial pointer variances need not obey a quantum uncertainty relation. This experiment tests an implementation and its noise model. It does not demonstrate a universal energy cost for observing light.

## Independent calculations and errors

Use the [pinned environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. From the root run

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/effort.py
python3 -B OpticalStates/effort_plot.py
~~~

[Code](effort.py), [plot](effort_plot.py) and [bounds checker](effort_cert.py) use no randomness. The checker can run separately on the saved trials without SciPy. Eight tables and their figure reproduced byte for byte in a fresh directory.

1. [Grid and solver checks](effort-grid.csv) use cell integration, eigenvalue decomposition and a zero-integral multiplier on a graded mesh. Independently a uniform Toeplitz system solves two right-hand sides, eliminating the multiplier after each solve. The last global row at 2,048 uniform cells for 15 signals still gives about 2,153. The 256-cell estimate was about 66,478 and 64 cells missed the target throughout the tested range. Uniform steps are inefficient near the singular ends. The finer graded estimates at 512 and 1,024 cells are about 2,042 and 2,039. Only the [trial certificates](effort-bounds.csv) justify universal claims. The independent refinement is much easier with 16 and 20 signals. An early trial using the single-cell chord bound without subdivision made the residual allowance too large. Subdivision improved the upper bound without fitting a new waveform.
2. [Independent noise check](effort-check.csv) uses the cosine series of the free logarithm in the angle coordinate $\cos\theta=2(s+a)/L-1$. The constant term vanishes against zero-mean slopes. Thus $V=(2/\pi)\sum_{k\ge1}|\int g(s)\cos(k\theta(s))\,ds|^2/k$. Integrating each slope interval analytically and summing 32,768 terms gives differences from the corner method below $10^{-9}$ on all five designs. The second power in the cost uses the directly integrated squared slope. Setting the pointer's input variance to zero while retaining finite momentum variance would predict effective strength 14.04 instead of 10.81 in the selected case. Such a state violates uncertainty.
3. [Control weights](effort-controls.csv) include the rounded 39Q ramp and the simple polynomial $h=s(1-s)(2s-1)$. The latter has $M=1/16$, $D=1/5$ and $V=1/(12\pi)$ by direct log integration of its quadratic derivative. Its ideal strength at 16 is only 10.679, so even infinite meter energy cannot reach 10.8 with this shape. At 20 its threshold is about 7.99. For the 64-piece ramp with 15 the threshold is about 2,923. The absolute best ideal time weight has infinite squared slope. A finite ramp wins on that resource. These failures concern the fixed precision, not the possibility of some other lower-cost decision.
4. [Curves](effort-data.csv) and [optimized weights](effort-shape.csv) illustrate the two limiting laws. The coefficient at very high energy is sensitive to resolution. The analytic result does not extrapolate these finite points.

## Accounting

One full-strength signal costs $\pi/\log 2$ in mean input energy at this pulse shape and normalization. The work table counts what the meter adds even to vacuum. The preparation energy of a squeezed pointer, active control, coincidence recovery, memory, a physical timing reference and the final decision are excluded. An exact first measurement at a mathematical endpoint leaves no guaranteed positive guard time for a later actuator. Under this convention the measured quantity is the state of the pointer at that instant.

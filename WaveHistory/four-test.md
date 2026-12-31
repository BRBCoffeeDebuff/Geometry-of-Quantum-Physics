# 27N · From four phases to an instrument test

[Short account](four.md) · [Proof](four-proof.md) · [Predeclared comparison](four-protocol.md) · [Choice before trials](four-choice.md) · [Simulation](four.py) · [Plot](four_plot.py)

## The apparatus

Use the [27L preparation](shadow-test.md#single-primary-comparison). A label $A=1$ is set before the quadrature choice, with quantum design rate $1/e$ from a unit-mean coherent mode undergoing a nondestructive number measurement. A heralded source with separate calibrations can replace it if the rate and power are recomputed. A total survival of 0.95 from an ideal one leaves a known mixture with vacuum. Measure a single mode by balanced homodyne detection. Pick an independent local oscillator phase from 0, 45, 90 or 135 degrees with equal probability on every launch. Integrate the difference current in the same temporal mode and divide by an independently measured vacuum RMS. Keep the flag, phase, current, time and status, including untagged trials, failed readouts and saturation.

Use a late independent phase generator isolated from the preparation. Blind and interleave a coherent reference with independently scanned phases and powers. Measure actual phase errors, gain, electronic noise, detector recovery and linearity through both tails. Independently bound mode mismatch, false heralds, earlier trials affecting new ones, photon contamination and tag timing. Attenuate or split bright reference pulses for an independent check of clipping, without selecting favorable output trials. A saturated or invalid reading receives score zero and its original tag is retained. The power estimate includes such failures in its error budget. A meter that silently maps a large input into the peak region can fake the result. A finite calibration scan never proves linearity for all hidden amplitudes. The test requires justified limits on the probability of all unmodeled errors.

This probes the linear projection hypothesis. A physical model in which the local oscillator helps create a nonlinear measurement result can evade the argument. [Garg, Halliwell and Venkataraman, abstract and §I](https://doi.org/10.1103/qb27-86s1) analyze the related issue of dynamical assumptions in precession tests. Here the reference phase changes on a fresh preparation, so the analogous premise is how the instrument reads the prepared mode.

## Decision and power

Use the [frozen score and cap](four-choice.md) at $\epsilon=0.01$ vacuum RMS, phase errors up to $\alpha=0.001$ radian and $C=0.718616148189255$. Independent launches give the statistic $Y=A[h(\hat X)-C]$ of range length one. The entire adverse change of unconditional mean from invalid records, residual setting bias, contamination and other exceptions must be bounded by $\delta=0.0015$. These are design assumptions. Establish them independently or enlarge the bound. Do not subtract estimated imperfections from the data.

Reject the positive planar projection model at one-sided size 1% only for

$$
\bar Y>\delta+\sqrt{\log(100)/(2n)}.
$$

The null expectation is at most $\delta$. The quantum score changes by at most $\epsilon/s$ for valid readings. Phase errors do not change a rotationally invariant quantum preparation. With $p=1/e$, the gap between the adverse mean predictions is at least $G=p[Q(\eta)-\epsilon/s-C]-2\delta$. Hoeffding gives 95% power for

$$
n\ge\left\lceil(\sqrt{\log 100}+\sqrt{\log20})^2/(2G^2)\right\rceil,\qquad G>0 .
$$

Here $G=0.0060853151$ at 0.95 survival, or **202,931 launches**. For the same errors a positive guaranteed gap needs survival above 0.892505 approximately. Doubling both valid reading and angle bounds loses this guarantee at 95%. [Precision and held-out survival](four-precision.csv). With the designated fixed primary design, no auxiliary condition can substitute for rejection. A null result would leave the positive model viable for this statistic. It would conflict with the fully calibrated quantum benchmark only if its own lower prediction is separately excluded.

One ideal tent and four knot grids were examined theoretically and one simplified score frozen before the random trials. Only the 95% row is the primary decision here. To test 27L, 27M and 27N on the same research campaign and report any success, replace $\log100$ by $\log300$ for a 1% family error budget and reserve extra coverage for uncertain calibrations. The proposed 300,000 launches also exceed the resulting sufficient count for 27N with fixed calibration bounds.

## What happened in the simulations

Seed 271400. Each row has 300,000 independent simulated launches. Number-state draws use a random sign and square roots of chi-square samples with three or one degrees of freedom under survival or loss respectively. Independent uniform reading errors apply except for the adverse classical control. The [per-axis table](four-data.csv) has tag counts, exact score sums to file precision and bin counts split at $-sD,-s,0,s,sD$, where $D=2+\sqrt2$. Both tails are included. The [test table](four-test.csv) keeps all untagged counts and sampling errors. No misses were simulated.

| Model | Mean tagged score | Full launch statistic | Above 0.00427043 |
|---|---:|---:|---|
| One, survival 0.95 | 0.749194 | 0.011268 | Yes |
| One, survival 0.90 | 0.736015 | 0.006370 | Yes |
| Half survival | 0.620827 | −0.036046 | No |
| Ideal saturating arrow with added noise | 0.707374 | −0.004141 | No |
| Adverse phase shifts and response errors | 0.712908 | −0.002097 | No |
| Long arrows beyond $R_*$ | 0.022835 | −0.256177 | No |
| Early setting leak | 0.997648 | 0.102626 | Falsely |
| Silent saturation at score peak | 0.997632 | 0.102693 | Falsely |

The primary statistic has sampling standard error 0.000228. The 90% control had benign random errors, while the count guarantee allows adversarial errors. The last two controls deliberately violate the model. Aligning an arrow of length $s$ with the selected axis yields a perfect ideal score. An arrow of length $4s$ at angle $\pi/8$ has all projections above the peak in magnitude. Clipping the signed readings to $[-s,s]$ also yields a perfect score.

The [mesh check](four-grid.csv) uses independent trigonometric projections on five polar grids. For each setting it computes the interval of attainable absolute projections under angular error, extends by the reading tolerance and selects the point closest to the score peak. The maximal observed mean is about 0.71322 versus the analytic safe cap 0.71862. These mesh points are deterministic checks with no confidence levels. Direct integration and the moment formula agree within $10^{-8}$. Nothing here reports a laboratory detection or an observed failure of standard quantum theory.

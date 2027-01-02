# 85Z · What changes if the detector remembers?

[Index](README.md) · [Prior work and test design](memorymeter-protocol.md) · [Program](memorymeter.py) · [Data](memorymeter-data.csv) · [Feedback checks](memorymeter-trials.csv) · [Replay](README.md#replay)

The detector can remember its last reading, even all its earlier ones. What matters for the [one-meter test](onefraction.md) is how much that memory can move the response on the next launch, and whether the next hidden wave really is fresh.

In the three-port example a reference drift limit of .10 ray radians changes the rejection threshold from 28 to **41 exact readings of each kind**, provided every reading is exactly zero or one. At 45° of allowed drift, an apparatus can switch between zero and one without consulting the incoming wave at all. This last example concerns the broad sensitivity model, without requiring the nominal pulse shape.

![The usable test coefficient decreases as memory can move the response. Conditional means can move to either side of half.](memorymeter.png)

## What remains fixed

Use a fixed effect, an independent uniform complex residual at each launch conditional on the past, and a device whose setting can depend arbitrarily on that past. Include all pre-launch memory in the history $h$. For every such setting keep the same sensitivity cap, so the [85X chord](twogroups.md) gives
$$
 v_h=\mathbb E[Q(1-Q)\mid h]\ \ge c\min(p_h,1-p_h),
 \qquad p_h=\mathbb E[Q\mid h].
$$
For [85Y](onefraction.md) take $c=.042$. This is a conditional requirement. Fixed-time marginal averages alone do not give it.

Assume one common reference response $Q_*(z)$ with an unknown fixed mean $p_*$. At each allowed setting and the **same** residual $z$, assume
$$
 |\arcsin\sqrt{Q_h(z)}-\arcsin\sqrt{Q_*(z)}|\le w\le\pi/4.
$$
A bound on output-ray distance suffices by [85V](turnmeters.md). With a common input and a difference of angular-frequency Hamiltonians $\Delta H_h(t,z)$, one physical upper bound is half the integral of its spectral spread. To see this, follow the actual output in the interaction frame of the reference. Its speed is at most half the spread of the conjugated difference, unchanged by conjugation. Add an initial-state angle allowance if needed. Take a uniform bound over all histories and draws. A bound on changes **between consecutive** trials need not control accumulated drift relative to one reference.

## A single coefficient valid throughout

Replace $c$ in both of the [running products](onefraction.md) by
$$
 c_w=c\,\frac{1-\sin(2w)}{1+\sin(2w)}.
$$

Indeed Cauchy–Schwarz gives
$$
 \sqrt{p_hp_*}+\sqrt{(1-p_h)(1-p_*)}
 \ge \mathbb E_z\left[\sqrt{Q_h Q_*}+\sqrt{(1-Q_h)(1-Q_*)}\right]\ge\cos w .
$$
Thus $|\arcsin\sqrt{p_h}-\arcsin\sqrt{p_*}|\le w$. If $p_*\le1/2$, then every $p_h\le(1+\sin 2w)/2$, so $v_h\ge c_w p_h$. If $p_*\ge1/2$ the reflected inequality holds throughout. At least one fixed side therefore has conditional multiplier expectation at most one at **every** time. Ville's inequality still applies even with feedback. No knowledge of the side is required.

For exact endpoint readings the necessary count of each is the ceiling of $\log(100)/(4\,\mathrm{arctanh}\,c_w)$ when $c_w>0$. Fractional readings and intervals use the actual two products. These are sufficient tests with no optimality claim for the count. Independently of this drift calculation, if controls guarantee all conditional means stay on one side of half, the original coefficient works.

| Maximum drift, radians | Coefficient | Exact count per side | Power by 128 trials against the matched exclusive control |
|---:|---:|---:|---:|
| 0 | .04200 | 28 | .99953 |
| .05 | .03438 | 34 | .98282 |
| .10 | .02808 | 41 | .78121 |
| .25 | .01478 | 78 | 0 |
| .50 | .00362 | 319 | 0 |
| $\pi/4$ | 0 | No finite count | 0 |

## Why memory matters

Allow $w=\pi/4$. Take a constant reference angle $\pi/4$. On each launch choose either constant angle zero or constant angle $\pi/2$ according to memory. Every individual response is perfectly smooth in the residual and satisfies the conditional inequality with zero on both sides. The two settings can reproduce **any preloaded binary sequence**. An independently refreshed residual cannot rescue the inference if the device is free to ignore it in this way. This counterexample does not implement the fixed Note 12 dynamics. It shows why a sensitivity bound alone cannot suffice when replacing them by a larger class of time-dependent responses.

## Independent tests and protocol

[The code](memorymeter.py) tests a simplified feedback device on the uniform two-component ray of [85U](twoturns.md). Take its latitude $s$ and set the reference angle to $\pi/4\pm.14+3\pi s$ clipped to $[0,\pi/2]$, then shift by $+w$ or $-w$ and clip again. Use the negative sign for the shift if the last reading was at least half. Read the squared sine. Its normalized angular sensitivity is at most six. The binary spherical comparison suffices for the conservative .042 coefficient here. This is a geometric control, separate from the three-port simulation.

Integrating the ramp pieces with 16 and 32 Gauss–Legendre nodes agreed within $10^{-10}$. Both possible reference sides have the required conditional multiplier bound in all six cases. At .10 the lower-reference conditional means range from .47064 to .50004, crossing half. At .25 they range from .43468 to .53753. The [feedback checks](memorymeter-trials.csv) include 2,048 histories of 128 trials for each setting and side with seed 85026. Exact binomial summation and a separate CDF calculation agree within $10^{-12}$ on the control probabilities. In the data, −1 denotes no finite count.

For one primary experiment use .10 only if the uniform drift limit is independently supported. At an integrated spread budget .20, with the incident ray fixed and no additional preparation error, this suffices. Prepare the next residual independently after the device setting is established. Bound every normalized reading by its calibration interval and use the smaller factors as in 85Y. A reference error that drifts with time must be covered in the same budget. Reject only when both calibrated products reach 100 together. A failed test challenges this conditional response model. An agreement supplies no evidence of a universal action scale or an independent mechanism selecting one record.

# 80I · Can we measure the crossing cost?

[Index](README.md) · [Prior work and test design](shortprobes-protocol.md) · [Program](shortprobes.py) · [Data](shortprobes-data.csv) · [Risks](shortprobes-risk.csv) · [Missed pulses](shortprobes-spike.csv) · [Sequential controls](shortprobes-trials.csv) · [Replay](README.md#replay)

**A short pulse can be invisible to a speed scan. Its effect on the state can still be obvious.** We tried two ways to estimate how much the two recorded answers can differ, without assuming a shape for motion around the equator. One takes snapshots of speed at random. The other runs shorter sections of the apparatus on their own.

The second method is a familiar temporal triangle test. It needs no derivative or peak bound. It does need each separate run to reproduce the corresponding piece of the full motion. A controller that behaves differently under calibration can fool both comparisons.

![Measured disagreement and two calibrations for a steady drive, ramp, reversal, fresh labels and changed controller. A very short pulse usually evades 10,000 point samples.](shortprobes.png)

## Two optional controls on the same programmed memory

Use the balanced apparatus of [80H](equatorflow.md). The quantity of interest is $M=1$ if the first and last labels differ, zero otherwise. Independent balanced inputs and fresh ranks have $E M=.5$. The closed uniform memory gives $E M=1-2\Pr(AA)$. All launches, including unresolved records, stay in the denominator. For a conservative comparison score unresolved main trials as zero and unresolved probes at their maximum cost, and include their impact in the power budget.

**1. Random speed probes.** Assume a hard time-dependent upper envelope $|u(\phi,t)|\le\Omega(t)$ for equatorial normal speed and known $L=\int\Omega\,dt>0$. Independently choose time with density $\Omega/L$ and longitude uniformly. Prepare that equatorial state and measure its instantaneous normal velocity, with gate width, noise and absolute-value bias included in the error allowance. Report

$$
 C_v=\frac L2\frac{|u(\phi,t)|}{\Omega(t)}.
$$

Times of zero envelope have no weight. The mean cost is exactly twice the integrated one-way flux of 80H. Thus $E M\le E C_v$, with $0\le C_v\le L/2$. This removes the angular slope requirement. It requires access to the instantaneous field or a validated finite-window conversion. A hidden spike in an uncalibrated interval remains dangerous.

For instance put an extra right-angle rotation entirely into a fraction $w$ of the time, outside the assumed envelope. Its peak scales as $1/w$. The chance that 10,000 uniformly timed probes miss the pulse completely is $(1-w)^{10000}$, about .99005 at $w=10^{-6}$. One can make that probability arbitrarily close to one at any fixed sample count. Smooth pulses of compact temporal support give the same obstruction. This violates the speed certificate. It is a counterexample to drawing conclusions from point samples alone.

**2. Run a randomly chosen half.** Split the actual drive into two consecutive sections. Select one with equal probability. Start the selected section with uniform sphere area, play its actual time schedule, and compare its endpoint signs. Take $C_s$ equal to two for a change and zero otherwise. On each whole trajectory, different first and last signs imply a change in at least one section. At the joining time the sphere is uniform. Provided the state is complete and controls faithfully replay the selected section, the two separate-run probabilities therefore sum to $E C_s\ge E M$. This argument holds even for very short drives. In particular it charges the hidden right-angle rotation if confined to one segment. A pulse and its inverse inside a segment can go undetected because they make no net change.

This is the ordinary triangle inequality for binary disagreements, equivalent to a [Leggett–Garg inequality](shortprobes-protocol.md). It is independent of the velocity calculation. No intermediate probe need be inserted in a main run. Unobserved memory, an invasive first observation or time dependence not reproduced on a replay breaks the calibration. The control is appropriate to a programmable wave emulator with verified state preparation. Photon counters alone give no right to equate those preparations.

## A possible count comparison

For a horizontal rigid drive of total angle $\pi/3$, with no reversal, both probes have mean $1/3$ by the spherical lune formula. Use the same calibration for a reference in which fresh inputs determine the two main labels independently of this drive. The predicted main-minus-probe score changes from zero to $1/6$. That reference explicitly decouples the device under calibration from the answer. It is a benchmark for sensitivity, not a prediction that an actual photon experiment contains that device.

Fix 10,000 independently initialized main pairs and 10,000 independent probes per chosen design. Bound the total systematic error in the mean difference by .02. Reject the common calibrated memory if $\bar M-\bar C>1/12$. With probe range length $b$, the worst one-sided Hoeffding error in either direction under the stated benchmarks is

$$
 \exp[-2(10000)(1/12-.02)^2/(1+b^2)].
$$

It is below $4.54\cdot10^{-28}$ for $b=\pi/6$ and $1.08\cdot10^{-7}$ for $b=2$. Adding these bounds covers both planned variants even with reused main data. The stated risks exclude calibration failure. Independent checks must include preparation, drive logs, reset, readout timing, window losses and the response to interleaving main and calibration runs. A controller given $\pi/2$ on main runs and $\pi/3$ on probes produced the same apparent excess as fresh randomness. It would be incorrect to infer a fundamental distinction.

## A different experiment on a single qubit

For an initially maximally mixed qubit and a pair of projective measurements separated by a rotation through $\alpha$, the first observation prepares an eigenstate. Squaring the off-diagonal element of the rotation gives a change probability $\sin^2(\alpha/2)$. With adjacent angles $\pi/4$ the whole-run change rate is .5, above the sum $2\sin^2(\pi/8)=.292893$ in the two separate shorter runs. The marginals stay fair. A passive uniform sphere instead predicts .25 per short run. This is a known temporal correlation, not a prediction for two independently prepared photons. It identifies a premise worth challenging. Reading the first label may change the hidden state even when no frequency changes at the next gate.

## Numerical record and decision

Run `python3 -B LocalExchange/shortprobes.py` in the [replay environment](README.md#replay), seed 80009. With 240,000 samples per direct control, the ramp gave main .333975, speed estimate .333162 and halves .335075. A reversal gave zero main disagreements despite estimates near one third. The altered-controller case gave .49943 versus .33330 and .33507. The hidden-pulse miss curve uses 2,000 repetitions of 10,000 time samples at each width. The sequential check uses a two-component rotation matrix and a separate uniform sphere sampler.

**Decision.** Direct sampling removes the assumed angular profile. Finite sections also remove the speed certificate if one can reproduce the state and controls. Retain the temporal inequality as established prior work. The more interesting next question is the least disturbance required by a sphere model when the measurement is allowed to change the state.

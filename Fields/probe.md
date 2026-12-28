# 26K · Can a two-state probe tell whether the receiver is empty?

28 December 2026 UTC · [Research index](README.md) · [Prior work and test plan](probe-protocol.md) · [Derivation and numerical methods](probe-proof.md)

**Yes, under an ideal frequency law. The first answer changes the wave it measures.** A second register lets us keep the answer while reversing that disturbance. This gives a physical model for one missing step in [the receiver calculation](approx.md). The interaction still assumes a ladder of equally spaced detunings, and it produces a reversible correlation. It cannot explain why nature records just one answer.

## Why a clock can miss two excitations

Suppose the probe is like a clock hand that turns one extra revolution per unit of stored excitation over the test time. If we look only halfway through, the hand points the other way for one excitation. For two it is back where it began. The simplest interference test reports even versus odd. It mistakes two for zero.

One can look at more phases. [Earlier proposals](probe-protocol.md) can distinguish multiples of any chosen integer. That suffices with a known upper limit on the number. Every fixed finite list of phase waits has a blind spot somewhere on an unlimited ladder, even if the times are irrationally related.

![The shaped probe drive, the recurrence at eight for instantaneous rotations and the phase left behind in occupied states](probe.png)

**Drive the probe during the turn.** The incoming wave has already been collected. Each excitation stored in the receiver shifts the probe's angular frequency by $\chi$. Set the drive on resonance for an empty receiver. A carefully weighted drive flips the probe completely at zero and cancels for every positive integer. In a frame rotating with the drive, the calculated flip probability at detuning $x\chi$ is

$$
P(\mathrm{report\ empty})=\left(\frac{\sin\pi x}{\pi x}\right)^2 ,
$$

with the limiting value 1 at zero. This is the familiar diffraction curve of a uniform interval. A constant drive fails because the probe can flip back while it is being driven. The [pulse construction](probe-proof.md#3-building-the-pulse-without-assuming-inversion-at-a-spectral-singularity) accounts for those reversals. It uses a drive slightly stronger in the middle. The exact curve describes a limiting bounded pulse. A finite sequence of constant steps approximates it.

One full turn, $2\pi/\chi$, is the shortest possible duration for exact discrimination of the entire ideal ladder in this simultaneous drive model. The pulse can start and stop abruptly. No claim is made that its rise time, coherence requirement or infinite range of linear detunings can be realized in a laboratory.

## How to catch the wrong explanation

| Predicted probability of reporting empty | Zero stored | One stored | Two stored |
|---|---:|---:|---:|
| Half-turn Ramsey parity test | 1 | 0 | 1 |
| Constant drive over one turn | 1 | 0.02626 | about 0.0022 |
| Shaped drive with 128 equal time steps | 1 | $1.23\times10^{-9}$ | $6.28\times10^{-10}$ |

For the [26J single Gaussian](approx.md), the one-photon source leaves exactly two excitations in the receiver only about 8.27 times per million trials. Consequently the parity shortcut and the desired test predict occupied rates of 4.16695% and 4.16778%. Agreement on that preparation could conceal a complete failure on two excitations. A prepared two-excitation state is the useful control.

The 4,096-step scan found its largest false-empty probability near the step count, at 4,095 stored excitations. It was about $2.42\times10^{-9}$ over the [tested integers](probe-errors.csv). A proof controls even higher levels in the large-step-count limit. This is a property of the ideal model. In a [separate control](probe-controls.csv), a 1% error in the shift changes the 128-step error at one excitation to about $9.87\times10^{-5}$. A 1% drive calibration error raises the total false alarm rate of the single Gaussian on an empty line from about 0.00994% to 0.03460%. These are different errors.

## What the answer costs

If the input is a superposition of one and two excitations, both parts give the answer “occupied.” Nevertheless their relative phase changes by about $-0.210$ radians. Recombining them with a known reference can reveal that change. The [phase proof](probe-proof.md#6-what-remains-after-the-binary-answer) shows why a single regular pulse leaves a residual phase on the occupied sector even with exact binary probabilities. Copy the probe's label to a blank register and undo the interaction. In the ideal model this restores the relative phase. It takes a second turn plus separate gates. The extra register now carries the distinction.

The oscillator keeps its excitation number throughout. In fact the probe absorbs energy from its drive when the receiver is **empty**. This readout does not deposit a photon in a detector. A conversion into heat, a lasting mark and an actual outcome needs further physical input.

## Prospective test

Prepare independently verified receiver states with zero, one and two excitations. Interleave the two measurement settings, Ramsey parity and the 128-step pulse. For each of the six rates use 1,713 independent launches. The simultaneous 95% Hoeffding half-width is at most $\sqrt{\log(240)/(2\cdot1713)}<0.04$. Add a separate absolute bias allowance of 0.01 per rate. Reject the specified calibrated model if any predicted rate is outside its interval even after missing assignments are counted both ways. This design detects a gross alias. It cannot validate errors of one part in a billion.

Characterize the three probe lines by separate spectroscopy. Calibrate pulse area, relaxation, probe preparation, state decay and assignment errors independently. If losses during the pulse, higher probe levels or drift exceed the allowance, leave the comparison inconclusive. Do not use the high-occupation scan as a hardware prediction outside the measured dispersive range. A later coherence test would need a separately calibrated phase reference and a new error budget. No experimental data were taken.

## Is the geometry earning its keep?

The usual approach evolves one two-component spin for each oscillator number. The geometric argument replaces a search over durations with a short argument about a missing arc of a circle. The number of state coordinates, the frequency calibration, the drive and the predicted observables stay the same. The interaction makes the conditional probability test explicit. Its postulates include the integer spectrum, the linear shift, coherent dynamics and a conventional readout of the probe.

A continuous classical action could instead give $x=1/2$ and hence a probe flip probability of $4/\pi^2$ under the same spin law. The zeros of the response curve cannot force the source to supply only integers. Returning to the origin of that ladder is more useful than refining an already highly selective pulse.

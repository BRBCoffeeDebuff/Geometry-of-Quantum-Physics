# 33T · The clock argument breaks for a pulse

A tone comes back to the same place after one cycle. A pulse keeps moving down the time axis. This difference defeats the attempt to use a [one-tone argument](ground.md) to explain the probability law for every light pulse.

Imagine drawing three traces from one input. The first follows the signal directly. The other two track a point on a circle whose angle changes with the instantaneous signal. The three traces move together in time. Adding the same signal to two inputs rotates both circular points together at every instant, preserving their distance. Small changes on the circle look straight. Larger changes cut across a chord.

The [construction](pulse-proof.md) turns those traces into ordinary coherent states. There is a single state at the lowest energy and every fixed-shape calibration near silence gives the usual squared length. Still, a finite pulse can depart sharply from that rule. Rapidly compressing a pulse offers a second way to approach silence while retaining the bend. This costs bandwidth.

![Triangular pulses give distinct similarities despite identical fixed-shape tangent calibrations](pulse.png)

## Compare two predictions

For a triangular pulse of half-width one and peak $a$, a linear coherent source gives probability $e^{-2a^2/3}$ of matching silence. The circular construction gives .58510 at $a=1$ and .21525 at $a=2$. A linear source using the weak calibration gives .51342 and .06948 respectively. Any quadratic law, even with a different scale, gives the unit-peak probability raised to the fourth power at double peak. The circular preparation misses this comparison by .09805.

Use [the signed swap procedure](ground.md#what-an-instrument-could-decide) with one peak-two pair and four independent peak-one pairs against silence per block. Multiply the latter four signs. The [primary test](pulse-test.csv) uses 31,474 independent blocks. Reject the quadratic identity if the absolute difference of means exceeds .04902451. Union Hoeffding error is below .01 at each specified prediction with at most .005 systematic bias per **aggregate** mean. Calibrate the peak ratio, waveform and time base, including unintended harmonics and bandwidth. Independently bound state impurity, common drift and readout loss. Randomize arm order and retain missing measurements as zero. Require a new error budget if these controls fail. Other amplitudes and compression tests are descriptive. A null result excludes the specified bend at this sensitivity. It leaves many other responses possible.

Both are quantum preparations. Classical field measurements followed by the corresponding exponential calculation can reproduce either mean. The nonlinear model introduces a response curvature and two additional waveform components. It costs more than linear coherent preparation. Its use is to disprove an inference. The physical calibration of energy versus the input waveform remains an independent question.

[Proof and Fourier checks](pulse-proof.md) · [Prior work](pulse-protocol.md) · [Cumulative record](README.md)

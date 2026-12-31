# Checking the last arrival

[Finding](lastwave.md) · [Design before computation](lastwave-protocol.md) · [Proof](lastwave-proof.md)

Run [lastwave.py](lastwave.py) and [lastwave_plot.py](lastwave_plot.py) with [the recorded environment](README.md#replay). These are mathematical checks. No light was measured.

* [Two arms and three additional passive sections](lastwave-circuits.csv) act on complex amplitudes directly. The latter use rank-one projections drawn with NumPy seed 4424. Check loss, phase offset and deliberate excess duration separately. The endpoint allowance in this diagnostic is at least the actual bad power, with a floor of $10^{-5}$. The extra and cascade examples exceed that floor and are excluded from the primary design. No violation above $10^{-7}$ on 65, 513 or 4097 points.
* [Linear programs](lastwave-lp.csv) maximize and minimize the angle at the held-out frequency subject only to adjacent slopes on 4 to 256 intervals. These agree with the outer bounds to $10^{-7}$. [Continuous curves sampled for display](lastwave-data.csv) compare with the reference pole. Grids give no trial count or certificate of physical realizability.
* [Long weak tail](lastwave-tail.csv) gives a fixed 70.71 percentage point shift despite falling endpoint leakage. [Cutting off the previous resonator](lastwave-gate.csv) at $\pi/2$ produces total power reaching 1.155 times the input in the scan. Truncating its transform breaks passivity. A real time gate on a finite pulse also changes the measurement.

## One proposed measurement

Use a linear optical or microwave two-port sorter, with one input, referenced to an empty line. Sweep a narrow tone and calibrate the endpoint outputs, receiver gain and loss against input power. Establish the differential span by construction and bound residual reflections independently in integrated absolute amplitude. Verify linearity, source linewidth, settling time and frequency registration. Reserve the tone one quarter of the way up the interval. Measure the fraction of **incident** energy emerging in port one. The two calibrated endpoints alone cannot certify finite duration or passivity throughout the real line.

The ideal single-excitation version uses one excitation of the driven mode per trial and a number measurement at that output. Every missing or other-port event contributes zero. Ordinary coherent propagation gives the same mean fraction. Assuming independent bounded records with total systematic bias at most .005 including all loss corrections, spectral averaging and residual tail allowance, the compact class with $B\le\pi/2+.01$, $e\le10^{-5}$ has ideal upper limit .86101181. The specified pole gives .9. Reject the compact class above .88050590, and reject that pole at or below it. At 20,000 trials [one-sided Hoeffding risk](lastwave-test.csv) is below .000225 in either case. Use this single comparison only. For averaged analog readings use an independently established error interval instead of counting ADC samples as trials. Unbounded late echoes, poor calibration or uncertain front times invalidate the claimed separation.

This distinguishes implementations. No probability law for individual detections is derived.

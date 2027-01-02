# 59X · First readings and a calibrated lower limit

[Reader](wrongdate.md) · [Proof](wrongdate-proof.md) · [Literature and protocol](wrongdate-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B wrongdate.py
OPENBLAS_NUM_THREADS=1 python3 -B wrongdate_plot.py
~~~

[30 clocks](wrongdate-data.csv) · [54 window comparisons](wrongdate-scales.csv) · [Code](wrongdate.py) · [Plot](wrongdate_plot.py)

The number model names are the correct-date probabilities conditional on reporting for a cyclic position and constant loss per tick. The scalar model is a single rotation with an offset phase and a stuck display. The unmonitored unitary can return an amplitude to the active sector. Random unitary controls use complex Gaussian QR with NumPy seeds $5930+N$. Compare interrupted and uninspected histories, stacked Gram matrices and a generator obtained from the Schur form. All declared identity residuals are below $2.06\times10^{-15}$. The two survival amplitude sequences can differ by 1.756 in the 32-step scalar example. Using the actual check number to overwrite the internal date falsely violates (1) from eight ticks onward in these tests.

The long-window table applies (2) to analytic exponential counts at a fixed horizon. It samples 2,048 positive penalties and three predetermined window scalings. Each value at a single penalty is a lower estimate. These are numerical evaluations of the inequality, separate from the state propagation. The timing law is exact input, so there is no inference from choosing a best setting.

### Primary test

For 32 steps use only (1). Compare a meter claiming $h\langle G\rangle\le0.15$ to data with the illustrated 95% conditional success. Calibrate the fixed blank instrument, time alignment and independent energy ceiling. Prevent feedback from the audit clock. Keep silent launches in the denominator. Use 10,000 independent launches, with 0.0125 one-sided error for each of the two fractions, 0.025 for simultaneous calibration and generator confidence, and independently established bias at most 0.005 per fraction. Decrease early success and increase wrong reports by $\sqrt{\log(80)/20000}+0.005$ each. Reject if the resulting right side exceeds the upper bound on the generator. At the illustrative means this gives 0.1883 or more. The simulated device itself uses about 3.14 and passes. In a real setup a hidden operation within the silent sector or a time-dependent readout changes the model. This tests a budget and reporting convention, with no claimed departure from conventional quantum mechanics.

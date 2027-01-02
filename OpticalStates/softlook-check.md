# 58W · Conditional calibration and waveform checks

[Reader](softlook.md) · [Proof](softlook-proof.md) · [Literature and protocol](softlook-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B softlook.py
OPENBLAS_NUM_THREADS=1 python3 -B softlook_plot.py
~~~

[23 cases](softlook-data.csv) · [Simulation](softlook.py) · [Plot](softlook_plot.py)

Seeds 582300 through 582322 are recorded by row. At four bins with one future clue, independent one-dimensional Gaussian quadrature sums the likelihoods over both endpoints and the missing future sign. The conditional response identity agrees within $2.3\times10^{-16}$. Quadrature drops tails beyond 16 for unit-variance normals centered at $\pm1$ and uses absolute integration tolerance $10^{-13}$. At $\lambda=1$ predicted mean dark fraction 0.015372, measured in 16,384 simulated launches 0.015395 with standard error 0.000085. No bin is treated as a separate launch. The exact integrals of piecewise constant slopes are evaluated by a Toeplitz product and checked by dense multiplication on the smallest case.

At larger sizes use 768 independent launches per case and a window of $n/16$. This fixed window fraction illustrates bounded cost. It is not the prescription for a prechosen leakage ceiling in the proof. The two controls use the same one-time laws but different couplings across times. At 1,024 bins and $\lambda=1$ the estimated actions are $1.153\pm0.016$ and $3.819\pm0.075$ in squared height units, one standard error. Figure bars show two standard errors. Redrawing the blur defeats the smoothness argument. These finite estimates do not prove a rate of divergence for that control.

A deliberately wrong version includes the current sign in the estimate. The measured mean product of that imbalance and its calibration residual is 0.02078 with standard error 0.00061 in the coupled 1,024-bin case. The correct target gives $-0.00031\pm0.00081$. Correlation of its residual with **earlier** hidden imbalance remains $0.02081\pm0.00061$. These are diagnostics. The conditional calibration proof uses the likelihood identity.

### Distinguishing a specific controller

Predeclare four bins, $\lambda=1$, one future hint and 200,000 independently interrupted launches of a wave analogue. Compare the matched dark fraction prediction 0.015372 to zero for the ideal probe. With output fractions in $[0,1]$, the two-sided 0.005 Hoeffding margin is below 0.00388. Require independent simultaneous calibration uncertainty below 0.002 including the splitter, input normalization, loss and switch access, with 0.005 failure probability. A mean above 0.0077 excludes the ideal case and below 0.0077 excludes this particular copy, counting any unresolved launches adversely. Only this test is proposed. Changing the window can shrink the difference further. There is no universal positive phase gap.

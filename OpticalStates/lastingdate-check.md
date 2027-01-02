# 59V · Numerical comparisons

[Reader](lastingdate.md) · [Proof](lastingdate-proof.md) · [Literature and protocol](lastingdate-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B lastingdate.py
OPENBLAS_NUM_THREADS=1 python3 -B lastingdate_plot.py
~~~

[180 comparisons](lastingdate-data.csv) · [48 checks](lastingdate-checks.csv) · [Code](lastingdate.py) · [Figure](lastingdate_plot.py)

For a prescribed cumulative law use an initial superposition of possible first dates and a stationary no-report branch. On each date branch use a cycle of length $N+1$. A fixed readout returns blank until the tick reaches the assigned date, then keeps that date through the horizon. Compute the evolution directly by Fourier matrices, all time probabilities, the full Gram matrix and its silent part. Compare the folded generator with the predicted mean. Test zero declarations, 25%, $1-e^{-1}$ and certain declaration on uniform, exponential and final-tick laws. No sampling, seed or numerical optimizer.

Maximum finite identity residual below $9.82\times10^{-15}$. After the next tick the cycle returns to its start to within $5.26\times10^{-15}$. The age control uses its exponential Gram matrix with the desired *fixed-date* diagonal subtraction. At sixteen ticks the minimum eigenvalue is −0.592. This is incompatible with the first-date assumptions even though the timing probabilities agree. The code also checks the counterexample to the rejected scaled minorant. The final table uses the shifted-kernel bound and the degree-one bound only.

### An operational scale

At $N=16$, rate one and unit horizon choose $m=2$ **before** measurement. The early report probability through tick 15 is 0.608394. The degree-one test requires $h\langle G\rangle$ at least that large. For 10,000 independent launches the one-sided 97.5% Hoeffding allowance is under 0.01359. Given verified exact record dynamics and total adverse bias at most 0.01, reject a specified generator cap if its independent 97.5% upper limit is below the empirical early fraction minus 0.0236. For example a claimed cap of 0.55 would be testable. A generator upper limit needs a known floor, calibration and high-energy tail control. Unknown clock work, extra inspections, branch-dependent feedback and unverified overwriting invalidate this inference. Testing imperfect records requires an additional robustness argument. The numerical maximization over $m$ is for exact input laws. Data-dependent maximization would require simultaneous intervals.

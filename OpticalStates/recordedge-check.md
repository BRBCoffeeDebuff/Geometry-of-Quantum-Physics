# 58S · Two independent ways to check the action

[Reader](recordedge.md) · [Proof](recordedge-proof.md) · [Literature and protocol](recordedge-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B recordedge.py
OPENBLAS_NUM_THREADS=1 python3 -B recordedge_plot.py
~~~

[39 rows](recordedge-data.csv) · [Calculation](recordedge.py) · [Plot](recordedge_plot.py)

The main computation propagates fair sign counts to calculate variance at each time and uses prefix sums for all lags. The cost of one pulse uses its slope jumps and the twice-integrated logarithm $B(x)=x^2(\log|x|/2-3/4)$ with $B(0)=0$. The separate check enumerates all report prefixes through eight bins, forms the actual field on half-bin cells, verifies each average and the return to zero, and integrates the log kernel over every pair of cells. This tests cross-term cancellation without inserting it in the second calculation. The largest discrepancy for either bound is below $5\times10^{-16}$ against $10^{-8}$ tolerance. Later empty cells indicate checks not run. There is no Monte Carlo sampling.

The fixed tolerance curve optimizes a proven bound over integer exclusions of short lags. It is not a fitted recorder. A separate algebraic check halves the point-example cost by doubling the logarithmic radius range. This control does not model finite bandwidth.

### Bench comparison

One can generate the probability records conventionally and send them to a programmable line. At 64 bins and $\lambda=1$ the specified recording pulse gives mean normalized action 0.65161 and the waveform-independent lower bound is 0.13237. Predeclare this case. Calibrate $H$, the primitive baseline, line impedance, timing and high and low frequency response independently. Record the signed voltage with a phase reference, calculate its integral and all bin averages, and integrate the action spectrum including the reset. Missing high frequencies can falsely lower the result. Require an upper allowance for unmeasured tails from a separate bandwidth and energy audit.

For a conditional check on measured records calculate the sum of squared normalized bin differences divided by $\pi(r+1)^2$ over unordered pairs, per launch. It cannot exceed the normalized action on that same launch. Use simultaneous measurement error intervals on every bin and on spectral action. An upper limit below the lowest compatible pair sum breaks the calibrated channel description, even on one fully controlled trace. Allocate 0.01 family error across all calibrations and tested traces. For example an action uncertainty of 0.02 and pair-sum uncertainty of 0.01 can separate a discrepancy larger than 0.03 in these units. Keep failed and censored traces as unresolved. This comparison tests a recorder. Inferring that the monitored quantum system must itself supply the recording wave would add a physical premise.

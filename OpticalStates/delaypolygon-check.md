# Checking the transient and defining one measurement

[Reader](delaypolygon.md) · [Proof](delaypolygon-proof.md) · [Literature and protocol](delaypolygon-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B delaypolygon.py
OPENBLAS_NUM_THREADS=1 python3 -B delaypolygon_plot.py
~~~

[Ring table](delaypolygon-data.csv) · [Networks](delaypolygon-networks.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 53024. Times in radians. All results are analytic or simulated.

* For each fixed generator compute $K=(G-iI)^{-1}(P_L-I)/L$ by solving a linear system. Invertibility follows for example from Gershgorin disks tangent to the imaginary axis only at zero. The largest absolute real score over inputs and readouts is exactly the largest row sum of absolute entries of $\Re K$. Choose that row's sign vector. This optimizes over detectors for a given network, not over generators.
* Six families at 3, 8, 32 and held-out 7, 19, 37 states, over 1, 4, 16 and 64 periods, gave no violations. The stopped chain has a Jordan block. Direct DOP853 integration of the backward equation and both quadratures at four periods for every network and 16 for the seven-state networks gave maximum errors $3.27\,10^{-8}$ and $2.78\,10^{-12}$ after tightening. The refined pass meets $10^{-8}$. The ring formula was checked separately on the marked rows. At 16 periods the 32-state ring with cosine detector scores 0.05062, its optimized real score is 0.06403 and the 2,048-state ring with cosine detector reaches 0.46335. A discrete swap passes all 33 half-turn probes.

## Proposed single comparison

Use a narrowband, mutually coherent pair from a balanced splitter. Set one relative phase by a homogeneous delay, recombine on a second balanced splitter and read the difference in energies divided by **incident** energy per launch. The field amplitudes $(1\pm e^{it})/2$ give $y=\cos t$. The ideal single-excitation state in the two arms gives exactly the same mean with signs assigned to the exclusive ports. Test with analog light first. Use bounded readings, record missing launches as zero and retain saturation flags. A click interpretation would need separate accounting for losses and multiple events.

Randomly and independently draw the actual delay uniformly over 16 periods for each launch. Score $Y$ equals the signed reading times $\cos t$. The main risks are a changing measurement basis and imperfect randomization. Verify source coherence, incident power, splitter balance, fixed readout and delay composition on independent data. Use an independent phase reference and monitor timing. A sufficient error budget is 0.005 mean absolute score-weight error from phase calibration, 0.005 total variation from uniformity of actual phases **over the full interval** (cost 0.010), and 0.005 bounded mean readout error. Ordinary jitter in a planned delay grid does not by itself certify this. Any finite discrete grid is singular relative to continuous uniform sampling. The continuous-test conclusion then requires a resolution argument or a separate bound. If calibration fails, report inconclusive.

For 4,096 independent launches with these deterministic budgets, one-sided Hoeffding radius for $[-1,1]$ at 1% is 0.047420. Reject this whole class with at most 32 labels if the mean exceeds $B(32,16)+0.020+0.047420$, about 0.29590. The ideal mean even with adverse bias is at least 0.48. The same inequality gives at least 99% power there. Statistical calibration uncertainty must be budgeted separately if bounds are estimated. This is one fixed endpoint with no window or frequency search. A null would leave many classical clocks viable. A positive result distinguishes neither ordinary optics from quantum mechanics nor the nature of individual deposits.

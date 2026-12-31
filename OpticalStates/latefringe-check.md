# 58Q · Distinguish a bad grid from a failed inequality

[Reader](latefringe.md) · [Proof](latefringe-proof.md) · [Literature and protocol](latefringe-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B latefringe.py
OPENBLAS_NUM_THREADS=1 python3 -B latefringe_plot.py
~~~

[155 comparisons](latefringe-data.csv) · [Scripts](latefringe.py) · [Figure](latefringe_plot.py)

The quantum check multiplies three diagonal likelihood amplitudes and separately passes the two first-report branches through a mixer. A causal random wave calculation enumerates all eight report cells. A third calculation optimizes distributions of intermediate amounts conditional on the first label, retaining both directions of movement. It relaxes last-step costs to absolute differences of conditional totals. Thus a lower value would need further scrutiny even on a good grid.

Five strengths from 0.1 to 0.96, 31 points each. Largest three-label total variation below $4\times10^{-16}$. With the candidate support available among 41 grid points plus two additional states, the relaxed costs agree to $1.1\times10^{-13}$ or better against tolerance $10^{-8}$.

**Failed variant.** A uniform grid of 31 states declared 18 cases infeasible. Even 301 states miss one case. Linear interpolation of the concave fringe at the required mean gives the exact discrete ceiling. Each infeasible run exceeds this ceiling. The maximum excess cost on feasible grids fell from 0.00880 or less to 0.00081 or less. The analytic inequality and explicit construction settle the continuous problem. A broken control replaces the state after learning the setting and passes both requested tests at cost 0.42 on continuation runs.

### A proposed analogue experiment

Use a phase-stable two-path memory with a randomized late switch. Predeclare $c=0.6$ and one signed phase comparison. In the two phase groups use 2,000 independent launches each. With probability at least 0.995 the difference error is at most $2\sqrt{\log(800)/4000}<0.082$ by two Hoeffding bounds. Allow 0.03 additional contrast error on independent calibration of splitter, load, phase, loss and switch isolation. Contrast above 0.60 excludes the specified single-jump model, below 0.60 excludes ideal square-root updates with these allowances. Check the first meter separately. Keep missing outputs in the least favorable completion and report all three-label cells from the continuation group.

To test the wider movement inequality with imperfect reports, use the two agreement rates from 10,000 independent continuation launches and subtract $\sqrt{\log(400)/20000}$ from each for a simultaneous one-sided error at most 0.005. Also subtract calibration bounds and compare with a separate upper bound on movement. Allocate a further 0.01 failure probability to the joint calibrations. The two decisions test calibrated devices. There is no inference about a universal action unit.

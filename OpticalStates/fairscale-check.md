# 59B · Checking direct and staged probes

[Reader](fairscale.md) · [Proof](fairscale-proof.md) · [Literature and protocol](fairscale-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B fairscale.py
OPENBLAS_NUM_THREADS=1 python3 -B fairscale_plot.py
~~~

[1,887 evaluations](fairscale-data.csv) · [Code](fairscale.py) · [Figure](fairscale_plot.py)

The calculation builds normalized diagonal amplitudes from each target split and evaluates the full joint report and reveal weights. It compares the two prices with the cross term derived directly from the target posterior. Maximum discrepancy below $10^{-15}$ at tolerance $10^{-10}$. The affine and blank controls pass. The curved example passes all equal-input cases and the two-path face tests for three or more paths. With four and eight available paths, biased-input gaps exceed 0.052 and 0.061 respectively. The sample grid gives examples, without extremum or statistical claims. No random seed or fit.

For the three-path example at first share $0.6251851852$ and starting point halfway to the first vertex, staged and direct predictions are 0.41288 and 0.36613. An instrument would report calibrated display vectors at the start, after the optional report, and at final reveal. Independently verify the endpoint transition law and squared distances. This example’s marks and all intermediate points are within the ball of squared radius $2/3$ about the center. Each staged score is bounded by $16/3$ and a direct score by $8/3$. With the direct expectation calibrated separately, 200,000 independent staged records give a conservative 95% Hoeffding radius below 0.0163. Including up to 0.005 absolute total systematic uncertainty, reject equality for a discrepancy above 0.0213 on this one setting. Keep losses as full-range uncertainty. The scan is descriptive. This tests a calibration postulate, with no reason yet for a physical meter to obey it. Both ordinary Bayesian and quantum calculations allow the bend.

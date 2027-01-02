# 59D · Independent checks on lists and coherent probes

[Reader](shortlist.md) · [Proof](shortlist-proof.md) · [Literature and protocol](shortlist-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B shortlist.py
OPENBLAS_NUM_THREADS=1 python3 -B shortlist_plot.py
~~~

[332 comparisons](shortlist-data.csv) · [60 grid problems](shortlist-grid.csv) · [Code](shortlist.py) · [Figure](shortlist_plot.py)

The script constructs every mask, sums amplitude products, normalizes posterior rows and checks cost including at four and eight paths. Largest direct discrepancy below $4\times10^{-16}$. A separate deletion recursion enforces the conditional means at every reachable subset and checks the accumulated squared movements at the integer sizes. No random sampling.

The linear programs for two through four paths impose all pair moments separately and allow nonuniform posterior states. At 12 and 24 subdivisions per coordinate, all required uniform faces are represented. Largest absolute error below $5\times10^{-15}$ at tolerance $10^{-9}$. Grids with 11 and 23 subdivisions miss several knots. The worst finite excess drops from 0.004331 to 0.001003 or less. At full interference those grids entirely miss the unique feasible point. The table preserves the infeasible rows. Zero and full visibility and the settings 0.27, 0.5 and 0.72 are included. No grid point is an experimental repetition.

### Experimental comparison

Prepare equal amplitudes on three paths and calibrate the conditional path likelihoods with each input alone. Verify the three pair interference factors separately with phase scans on the unconditional output. With all paths illuminated and $C=1/2$, retain the reports, including uncertain and missing ones. A conclusive single-path label occurs with probability 0 for the optimal list meter and 0.5 for the occasional whole-path measurement. Use this one endpoint on 200 independent launches. Its two-sided 95% Hoeffding radius is below 0.097. With an independently justified allowance of 0.04 for missed and erroneous reports and setting errors, reject a designated instrument above 0.137 absolute discrepancy. This concerns two specified devices, with calibrated likelihoods and recorded labels. A fringe measurement without access to the label has zero predicted separation. No conversion from the displayed shares to deposited action is assumed.

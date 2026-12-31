# 59M · Exact interval response and a timing check

[Reader](timeblur.md) · [Proof](timeblur-proof.md) · [Literature and protocol](timeblur-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B timeblur.py
OPENBLAS_NUM_THREADS=1 python3 -B timeblur_plot.py
~~~

[132 comparisons](timeblur-data.csv) · [Program](timeblur.py) · [Figure](timeblur_plot.py)

The calculation starts at the joint law already checked by [direct evolution](firstlabel.py). It sweeps the starts and ends of all delay intervals, comparing their signed densities with differences of cumulative sums. A one-cycle kernel also has an independent boundary calculation since the interior cancels. Maximum formula error below $8\times10^{-16}$ at tolerance $10^{-9}$. Midpoint grids at four and two tick widths test resolution. The unit grid integrates the boxes exactly because their endpoints are on ticks. Two and five paths give the same limiting pattern. Exact stamps contribute separately as atoms. No stochastic seed. The reported cap uses the known pre-delay discrepancy and the audit bound for the box only.

### One primary setting

Use twelve ticks on three paths and declaration probability 1/2. Independently calibrate the timing response on known pulses, including latency shifts, dead time and late events. The analysis below assumes genuinely exact stamps are distinguishable from the continuous part. With actual finite electronics predeclare small acceptance windows about tick starts and account for both lost nominally exact stamps and continuous spill as systematic errors. Score zero outside the windows and on silence. In a window score the indicator of the scheduled label minus 1/3. With 20% exact stamps plus independent uniform delay on the remaining 80%, the ideal point-window score is 1/15. With only continuous delay it is zero. A registered exact-stamp flag can be used if the device actually supplies one. For 5,000 independent launches the two-sided 95% Hoeffding radius is under 0.0193 for this range-one score. Including 0.009 absolute total uncertainty, reject a designated response above 0.0283 discrepancy. If calibration cannot support this accuracy, the ideal numerical contrast is inadequate evidence. Other timing widths are diagnostics. A path-dependent latency can give a false signal even with independent true times.

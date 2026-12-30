# Route enumeration and an extra label

[Reader](portprice.md) · [Proof](portprice-proof.md) · [Literature and protocol](portprice-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B portprice.py
OPENBLAS_NUM_THREADS=1 python3 -B portprice_plot.py
~~~

[495 rows](portprice-data.csv) cover nine widths and 55 diversion fractions. Each candidate was run through explicitly conserved local column maps and a joint projection with tolerance $10^{-9}$. For five fractions at each width one through six, the independent calculation enumerated all nonempty subsets of the allowed levels and maximized the direct two-record projection by constrained SLSQP. Largest difference from the path optimum was below $1.1\times10^{-13}$ against the $10^{-8}$ cutoff. The proof supplies global optimality. The nonlinear solver alone would leave that open. No randomness or time steps. The flat interior control loses for general weights. Blank entries denote tests outside their selected cases. The additional label beats the one-tick ceiling. The grid is illustrative.

A local bench test could prepare matched energy labels at fixed total one and a calibrated left excitation, then compare both net receipts and the later inverse preparation test. The simple spectrum bound $F+M\le1$ holds for every rate at this width. With one preset half-diversion preparation and 8192 independent launches, score the sum of the two indicators per launch. Reject at one-sided 1% above $1+0.01+2\sqrt{\log(100)/(2\cdot8192)}$ for a separately bounded upward bias of 0.01. At the three-label example the mean is 1.088885. Even a 0.01 downward shift leaves power at least $1-\exp[-8192(0.088885-0.02-2\sqrt{\log(100)/(2\cdot8192)})^2/2]$ by Hoeffding. Do not pool the scanned settings.

Calibrate the level multiplicity, source, absence of shared drives and correlated random controls, the output calorimeters including waste, and inverse preparation independently. A genuine failure of the exactly-one premise independently invalidates the model. Do not discard such launches or assume that flag readout certifies that premise. This challenges only a restricted apparatus model. Ordinary quantum mechanics predicts the higher rate if the extra label exists.

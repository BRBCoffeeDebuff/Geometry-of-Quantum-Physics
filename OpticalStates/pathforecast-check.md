# 58Y · Fresh pointer controls and an explicit shared-noise failure

[Reader](pathforecast.md) · [Proof](pathforecast-proof.md) · [Literature and protocol](pathforecast-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pathforecast.py
OPENBLAS_NUM_THREADS=1 python3 -B pathforecast_plot.py
~~~

[Main table](pathforecast-data.csv) · [24 pointer controls](pathforecast-control.csv) · [Code](pathforecast.py) · [Plot](pathforecast_plot.py) · [Input from 58X](signedhistory-data.csv)

Use the 58X table or run signedhistory.py first. A count recursion propagates the endpoint probabilities. Convolution computes the expected weights at each index. Small independent trees enumerate the joint prior, the side reading, the full sign string and the weighted conditional variance at each prefix. A separate calculation constructs two-outcome diagonal meters at six unequal or equal priors and 101 fringe ratios. Largest discrepancy below $1.8\times10^{-13}$ across finite identities versus tolerance $10^{-8}$. Controls include no information, perfect path information and two intermediate strengths. At eight bins with $\lambda=1$ a side pointer of strength 0.8 yields $G/B=0.40431$ with $A=0.6$, above the required 0.36. The full-list control passes at eight bins even though its assumptions fail. At 64 bins it falls below the bound by 0.14257. These are joint probability calculations, without sampling.

### A sensitivity calculation

Preselect 64 bins and $\lambda=1$. Use the independently calibrated signed line of 58X and two opposite phases chosen fairly at the randomized index. For independent launches the normalized per-run magnitudes are bounded by $3.446/B$ for the signed reading and 2.649 for the fringe reading. With five million full launches and 200,000 interruptions, one-sided Hoeffding allowances at error 0.0025 per statistic are 0.04031 and 0.02051. With additional independent calibration budgets 0.015 and 0.01, at the list predictions the upper signed score is about 0.2094 and the squared lower contrast is 0.2643. Reject the calibrated path-only description if the former is strictly smaller than the latter, clipping the lower signed contrast at zero before squaring. Require simultaneous calibration failure probability below 0.005 including weights, marginal-law uncertainty, normalization, timing and loss. Use worst-case completions and never interpret the other grid points as additional tests.

The sample sizes reflect conservative range bounds. Calibrating the record against premature writing and future electronics is difficult. A simpler direct test of identical noisy probes would be valuable.

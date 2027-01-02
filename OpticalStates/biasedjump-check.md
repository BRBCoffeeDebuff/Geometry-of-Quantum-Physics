# 59C · Checking the biased receiver

[Reader](biasedjump.md) · [Proof](biasedjump-proof.md) · [Literature and protocol](biasedjump-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B biasedjump.py
OPENBLAS_NUM_THREADS=1 python3 -B biasedjump_plot.py
~~~

[1,009 running comparisons](biasedjump-data.csv) · [90 independent optimizations](biasedjump-grid.csv) · [Computation](biasedjump.py) · [Figure](biasedjump_plot.py)

The direct calculation propagates the unresolved pair by diagonal amplitudes, accumulating the actual expected squared steps. It checks total mass, posterior mean, conditional visibility ratio, net overlap and the variance formula, with maximum error below $3\times10^{-15}$ at tolerance $10^{-9}$. A first implementation clipped failure probabilities only from above. It failed at full visibility for a biased input because their product was too small. The lower clip at $C^2$ restores the product, including for swapped labels. With zero unresolved probability the recorded share in the table is a harmless placeholder of 0.5.

An independent linear program allows arbitrary distributions on a uniform posterior grid. Constraints are total mass, mean and mean square-root overlap. No candidate support is specified. Maximum objective excesses at 1,000, 4,000 and 16,000 intervals were $1.56\times10^{-7}$, $1.04\times10^{-8}$ and $6.29\times10^{-10}$ or less. No value undershot the proposed minimum beyond tolerance, including the 0.93 and 0.999 inputs. These are deterministic checks without sampling or a seed. The grid alone cannot certify a continuum extremum.

### Which report to count

Use separately calibrated 70/30 pure preparations and $C=0.8$ relative signed fringe. Calibrate each conclusive declaration on both definite paths, including cross-talk and lost reports. On the designated mixed-path setting count declarations of path 0 per launch. A tailored meter predicts zero and a fixed occasional reveal predicts 0.06. At 4,000 independent launches the two-sided 95% Hoeffding radius is 0.02148 or less. Allow up to 0.005 absolute total uncertainty from settings, mislabeling and missing records. Reject a prespecified candidate if the observed fraction is farther than 0.0265 from its prediction. No other setting is confirmatory. The statistic is a report frequency, independent of any assumed conversion of fractional action into clicks. Conventional optical implementations predict both behaviors for their respective probes.

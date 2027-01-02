# 58P · Search over transitions independent of the proposed strategy

[Reader](manylate.md) · [Proof](manylate-proof.md) · [Literature and protocol](manylate-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B manylate.py
OPENBLAS_NUM_THREADS=1 python3 -B manylate_plot.py
~~~

[42 rows](manylate-data.csv) · [Flow and words](manylate.py) · [Plot](manylate_plot.py)

A linear program uses nonnegative probability flows between every pair of grid amounts for each report. Outgoing flows obey calibration and incoming conservation. Only adjacent label tables are prescribed. Four and ten evenly spaced amounts plus the initial amount allow intermediate alternatives. Separately enumerate every prefix through 14 reports in the main case, retaining all signs. Compare the one-jump process with both the binary likelihood product and its posterior trajectory. No sampling or fitted parameters.

At the finer grid, largest cost discrepancy below $2\times10^{-15}$. Largest prefix total variation below $2\times10^{-16}$. Both beat the $10^{-8}$ tolerance. Controls include reversed response, three labels, perfect contrast, unequal stages, zero and tiny shares. A blind final stage after one informative reading permits zero cost. Neither identifiability at zero sensitivity nor finite precision uniform in arbitrarily small sensitivity follows.

### One possible instrument check

On independent half-load preparations record three labels and absolute transfers to a separate calibrated reserve. With yes responses 0.2 and 0.8 compute $W=(0.4\,1_{I_0=I_1}+1_{I_1=I_2})/1.4$ per trial. At the reference law $E W=0.68$. Any controller with $C_2\le0.30$ permits at most $0.62858$. Predeclare this single test, 10,000 independent launches. A one-sided 0.005 Hoeffding margin is 0.01628. Reject that controller class if the lower limit on $E W$ exceeds its ceiling plus independent allowances. For instance allow 0.01 total on the score for calibration, including the conversion of transfer-meter error, with separate failure probability 0.005. Retain incomplete rows at the least favorable value. No reuse of pairs as independent trials. Conditional calibration against injected histories and loads is the primary obstacle. Counting answers alone cannot bound an unrestricted controller.

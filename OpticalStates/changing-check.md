# 44F · Tests for conservation of the total

[Explanation](changing.md) · [Proof](changing-proof.md) · [Screen](changing-protocol.md)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/changing.py
python3 -B OpticalStates/changing_plot.py
~~~

[Environment](README.md#replay) · [Program](changing.py) · [Figure source](changing_plot.py). Deterministic, no seeds.

* [Bounded tree](changing-data.csv) checks mass, mean total, first share and mean-square imbalance on seven settings including both endpoints. [Curve](changing-curve.csv) varies the setting at fixed cutoff 8192 in the fractional example.
* [Direct enumeration](changing-direct.csv) compares each truncated tree at $k=2,4$, $\alpha=.5$ through 15 branches with a second calculation using only the conditional first two moments of extensions. The largest error including second moments is below $1.1\times10^{-14}$. The [longer sums](changing-tail.csv) use the latter calculation. With 8192 terms the worst discrepancy from the analytical mass, first mean, total mean and imbalance moment is below $10^{-14}$ at the tested settings. The raw total second moment is a separate diagnostic. At $p=.01,k=2$ the first eight branches give mass .999989 yet miss the total mean by .00460 and give a second moment of 6.48 against the resolved value 18.10. The table uses unnormalized partial sums. No uniform truncation error in the setting is asserted.
* For the uncompensated control the formula is $k+\alpha p^{k-1+\alpha}$. It breaks average conservation. None of the grid sizes represents a trial count.

## One prospective test

Use repeated preparation of a fixed source and a passive splitter. A conventional comparator with the same balanced histogram as the bounded tree is a .25/.50/.25 mixture of one, two and three quanta in a single input with vacuum in the other. Count total one in externally calibrated units. The unconditional probability must be the same at both settings for any fixed input total law with ideal number readout. In the bounded tree it rises from .05 at .1 to .45 at .9. A classical lossless splitter with a fixed distribution of incident energy also preserves the sum.

Randomize 180 independent trials per setting. Keep no-response, overflow and ambiguous readings as non-one. Calibrate total-one classification on held-out known energies with both outputs and independent power references. Include source drift, efficiency, splitting calibration, dark records, recovery, timing windows and total-meter errors within .02 absolute probability per setting. Saturation and source changes correlated with the dial are particularly damaging.

Reject constant rate in this one direction if the high-setting count minus the low-setting count is at least 37, equivalent to a proportion difference greater than .20. Under the null the expected difference is at most .04 and under this alternative at least .36. Hoeffding for the two independent sums bounds either error by $\exp(-180\cdot.16^2)<.01$. [Exact binomial convolution](changing-test.csv) gives a worst alternative miss probability of .00007951. All other cases are exploratory. A rejection tests setting-dependent totals or calibration failure. A pass at two settings cannot certify conservation of every total or a passive mechanism.

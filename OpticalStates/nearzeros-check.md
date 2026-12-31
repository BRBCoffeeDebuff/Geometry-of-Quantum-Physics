# Small separations, sampling and the error cost

[Reader](nearzeros.md) · [Proof](nearzeros-proof.md) · [Literature and protocol](nearzeros-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B nearzeros.py
OPENBLAS_NUM_THREADS=1 python3 -B nearzeros_plot.py
~~~

[430 rows](nearzeros-data.csv) · [Code](nearzeros.py) · [Plot](nearzeros_plot.py) · [Protocol](nearzeros-protocol.md)

The table reports normalized costs for the squeeze, raw costs for finite menus, and quiet fractions for the coverage checks. In the latter rows the column $h$ is the dial offset. For $n$ subintervals per side the settings are $-s_j/\sqrt\eta$ and $h+s_j/\sqrt\eta$ with $s_j=.4(j/n)^2$, $0\le j\le n$. At fixed $h=.02,\eta=.2$, $n=1,2,4,8$ give lower bounds 1.409, 1.852, 2.222, 2.424 in units of $10^{-4}$, tending to 2.537. The independent interval record costs 2.925 in those units. The two exact nulls alone give 0.800.

* The code refines $n$ up to 16,384 separately from the 66-point scan of $h$ per efficiency. The finite sums increase toward the lower integral, with final relative discrepancy under $2\times10^{-5}$. Independent adaptive quadrature, a transformed 240-node Gauss rule and, at larger separations, direct integration of the affinity agree within $10^{-8}$ relative or $10^{-13}$ absolute. No quadrature grid is an experimental sample.
* Independent and shared radii both pass direct coverage checks using 200,000 draws per efficiency and six standard errors, seed 55706. Only shared radii recover the center exactly. The strictly positive background comparator passes four numerical integrations. Comparisons on the same intervals are correlated.
* **Exploratory sensitivity, after seeing the scan.** For 18 settings and two inputs, worsen every left coordinate to $(x+\epsilon,y-\epsilon)$ and use the reflected right coordinates. At $\epsilon=2\times10^{-6}$ slopes remain ordered. The conservative bound is 0.00021743 versus wave cost at most 0.00020199 for $h\le.0201$. This uses the same response degradation as [57E](twonulls-proof.md). For empirical intervals, use the worst allowed left and reflected rates for each point and the concave upper hull, always permitting trivial coin tests. Reject the intermediate wave distance limit only if this lower bound exceeds the largest calibrated wave cost. With 36 independent binomial cells, absolute statistical half-width $10^{-6}$ and .004 simultaneous error, Hoeffding and a union bound suffice at $4.90\times10^{12}$ launches **per cell**. That is a conservative precision budget, not a power estimate. Reserve another $10^{-6}$ for rate bias and .001 joint failure probability for calibration of amplitudes, extinction, backgrounds, drift, timing and leakage. The worked margin applies when the total adverse displacement of the rate limits from the targets fits the budget. No such precision has been established. The three scanned error allowances are illustrative, with no separate rejection claims.

Keep all gates and use the [same randomized protocol](twonulls-check.md). A null narrows only the calibrated finite comparison. No finite experiment proves divergent speed. The high-efficiency two-choice design is more practical.

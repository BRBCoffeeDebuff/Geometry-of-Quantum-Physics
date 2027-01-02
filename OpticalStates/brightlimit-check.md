# Finite enclosures, simulation and detectability

[Reader](brightlimit.md) · [Proof](brightlimit-proof.md) · [Literature and protocol](brightlimit-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B brightlimit.py
OPENBLAS_NUM_THREADS=1 python3 -B brightlimit_plot.py
~~~

[1,215 rows](brightlimit-data.csv) · [Code](brightlimit.py) · [Plot](brightlimit_plot.py)

## Numerical checks

For b equal to 0.04 and 2.4, vary late fractions 0.1, 0.25 and 0.6 and means from 10 to $10^{10}$. Fixed, slow, middle, fraction and fast rows use 2, floor of square root, floor of mean over log mean, half mean and double mean. Lower uses the stronger bound from the cap and a threshold below the mean (threshold column). Scan admissible logarithmic miss multipliers, including values near the proof choices. Upper takes the smaller of the conditioning and uniform indicator bounds. Leading is the theorem's equivalent. Extra gives the squared expression using the lower blank quantile endpoint. The enclosures use analytical inequalities in floating point. They do not certify last-place rounding.

The blank quantile lies between the signed roots of twice the Poisson divergence at $K-1$ and $K$ by the [intersection inequality](brightlimit-protocol.md). Compare to a direct inverse normal log tail when resolved. For unresolved pulse misses use the final lower-tail mass divided by $1-(K-1)/\lambda$ in the region $K-1<\lambda$. Resolved miss probabilities agree to $10^{-7}$. Use log normal inverses throughout. Overlap rows bracket independent optimal costs from [56Y](allthresholds-data.csv) in leading. The bounds can be loose at moderate means, for example 0.631 to 9.343 around 2.667. Zero rows give the entropy cost at zero late variance and its fixed-cap limit.

For mean $10^{10}$ at blank 0.04 and 25% late noise, a cap of two gives cost per count between 0.3333631605 and 0.3333631622. A cap near mean over log mean gives 2.736 to 2.921 after rounding outward to the nearest 0.001. Even that brightness has a sizable correction to the limit of three. The unlimited-cost equivalent need not lie inside a pair of finite bounds.

Sample rows draw the conditional stopping position by inverse normal tail and add fresh Gaussian late noise (seed 55626). For 10,000 and 160,000 trials compare raw top-bin miss frequency to the allowed upper bound plus six binomial errors and five observations. Leading, extra and other give steering cost, standard error at the upper bound and sample size. This checks the sufficient raw response before randomization. [56Y](allthresholds-check.md) tests the actual reader.

## How to challenge the limit

Precision rows use fixed cap $K$ and store bounds for the exact law. Extra gives $\delta_K$, leading gives $\lceil\log(0.05)/\log(1-\delta_K)\rceil$, the number of independent pulse gates for at least 95% chance of a miss. Large trial numbers are approximate. This is a visibility calculation, not a test with 95% power against all alternatives. Approx rows compare actual total variation and its upper bound, with fixed mixture weight 0.0005. Other in precision or leading in approx gives the corresponding brightness-independent cost ceiling.

At mean 20, blank 0.04 and cap 2, matching to within 0.001 in total variation needs at most 18.118 cost units, already below the exact lower bound 22.157. A detector that always saturates on these bright gates can be challenged by one verified miss. Such a claim needs independent bounds on dropout, source fluctuations, calibration drift, gate loss, recovery and recording faults. At 69 million gates even a spurious-miss probability of $10^{-8}$ per gate is consequential. A known noiseless saturation rule is not available here. Keep the [one predeclared weak-pulse comparison](allthresholds-check.md) as the practical test. No new empirical significance is assigned to this sweep.

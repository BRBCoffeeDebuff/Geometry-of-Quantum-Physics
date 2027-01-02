# Predicting unmeasured settings from finite data

[Reader](noiseshape.md) · [Proof](noiseshape-proof.md) · [Literature and protocol](noiseshape-protocol.md) · [864 rows](noiseshape-data.csv) · [Calculation](noiseshape.py) · [Plot](noiseshape_plot.py)

From OpticalStates under the [recorded environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B noiseshape.py
OPENBLAS_NUM_THREADS=1 python3 -B noiseshape_plot.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 55726. Tolerance $10^{-9}$.

## Distinct calculations

The generator uses pure wave amplitudes, squared two-row minors and independent products of two one-particle probabilities. It never uses the fitted covariance to make a record. The fit uses off-diagonal pairs only and a linear solve for a symmetric four-by-four matrix. Six independent aligned measurements give a second estimate of the directional noise matrix. Full unitary completions and rotations of the complementary outputs check the untouched pair distributions. Histogram coordinates are rounded to ten decimals.

Each design used four explicit examples and twenty mixtures. Each model was then tested against twelve held-out complex bases, with the same preparation within each comparison. The four-port designs operate in dimension four and the five-port design in dimension five. Numerical conditioning depends on coordinates. These numbers use unweighted upper-triangular entries of the real symmetric matrix.

| Training settings | Rank out of ten | Largest held-out covariance error | Largest discrepancy against six aligned directions |
|---|---:|---:|---:|
| One regular tetrahedron | 6 | 0.290 | 0.357 |
| Regular and distorted tetrahedra | 10 | $1.28\,10^{-15}$ | $1.30\,10^{-15}$ |
| Poles and equatorial trine | 10 | $7.22\,10^{-16}$ | $1.00\,10^{-15}$ |

For the single tetrahedron the reported fit is the minimum-norm solution. The impossibility proof uses the full matched histograms, independent of the fit convention. The two full-rank condition numbers were 13.13 and 6.50, respectively. The largest half sum of absolute pair histogram differences under changing unused outputs was below $6.18\,10^{-16}$. No event sampling or time stepping enters these sums. The 864 rows count settings and models, not independent experimental trials.

## One prospective discriminator

The cleanest test of the four-output ambiguity is a source comparison. Work in linear units with total two. Preselect one Cartesian axis. Compare the uniform six-wave source with the diluted filled pair of [§5](noiseshape-proof.md), including the fixed deterministic background. The second source requires the specified counting rule or a programmed emulator. These are different physical models for an identical training histogram. A held-out setting distinguishes those particular extensions. Ordinary optics and conventional determinant probabilities supply the comparator predictions exactly.

After checking the original six patterns, take 500 independent new starts along the chosen axis. Score one if the selected output differs from one by at least 0.5. Ideal rates are 1/3 for the waves and zero for the diluted pair. The cutoff is an explicit test statistic. It does not create indivisible readings. Record every launch, scoring missing records both ways as an interval. Use independent level, loss, phase and mode-alignment calibration to bound absolute systematic shifts in this rate by 0.02, with failure probability at most 0.005. If this is impossible, declare the comparison inconclusive.

Use the midpoint 1/6 as the preselected decision boundary. Classify only if the entire observed interval is strictly on one side. For either named model the one-sided sampling allowance at error 0.005 is $\sqrt{\log(200)/(2\cdot500)}$, giving a combined allowance below 0.093 with the systematic shift. This is below 1/6. The joint error for a wrong classification under either model is at most 0.01. Neither model need be true. Check both absolute predictions before accepting either, and report a miss of both. No scan over possible axes is included in the budget.

For a uniform noise ceiling using three aligned axes, simultaneous one-sided bounds are sufficient. In each axis use $K$ disjoint independent pairs with score $(X-X')^2/L^2$. Add $\sqrt{\log(3/\alpha)/(2K)}$ and a separately calibrated upper correction for downward bias to each empirical score, counting missing pairs as one. Multiply their sum by $L^2/2$ to upper-bound $\operatorname{tr}Q$ with sampling failure probability at most $\alpha$. The calibration failure budget is separate. This very conservative estimate can require many trials when the target is tiny. All results assume the setting geometry and completion consistency. Exact darkness and universal validity across untested bases are not experimentally certified here.

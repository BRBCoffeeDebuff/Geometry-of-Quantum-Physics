# Tests of a common three-bin display

[Reader](allthresholds.md) · [Proof](allthresholds-proof.md) · [Literature and protocol](allthresholds-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B allthresholds.py
OPENBLAS_NUM_THREADS=1 python3 -B allthresholds_plot.py
~~~

[451 rows](allthresholds-data.csv) · [Code](allthresholds.py) · [Plot](allthresholds_plot.py)

## Numerical audit

Seed 55625. Mean pairs $(0.04,0.84)$, $(0.7,1.6)$ and $(2.4,4.1)$. Solve the nonnegative dual by L-BFGS-B and refine positive coordinates with the covariance Hessian. Check complementarity and feasibility. Midpoint grids at spacing 0.02 and 0.009 on $[-34,34]$ agree in cost within $10^{-6}$. Independently integrate the normalized stopping density times its log, and all final probabilities, by adaptive vector quadrature. Check probabilities to $10^{-7}$ and costs to $10^{-6}$. The density relative to blank is bounded by $\exp(\sum\theta_j)$ with $\sum\theta_j<450$ on these cases. Even that crude factor times the normal mass beyond 34 is negligible. These are numerical checks, not certified interval bounds on the optimum.

An initial grid ending at 13 was inadequate at 95% late variance. At means 0.04 and 0.84 it gave 46.94 units and disagreed with an unrestricted integral evaluated using the same tilt. The widened, subdivided calculation gives 46.63. The original single-event grid also needed widening at this new extreme. We retained the extreme case. A second control omits the stochastic matrix. At means 2.4 and 4.1 with 25% late variance this gives pulse probability 0.99179 versus 0.98343 for at least one. The extra step really matters.

For cap 2 with 25% late variance a separate linear program builds an explicit common stochastic matrix on three intervals. Sample the stopping point by normal rejection using piecewise upper bounds on the monotone tilt, add independent final noise, then apply the matrix. Check every bin for 12,000 and 120,000 launches per preparation to six standard errors plus five observations. Sampling uses the exact tilted stopping law up to numerical precision, bypassing time discretization. See [56X](lastnoise-check.md) for a separate drift simulation.

| Rows | value, reference, check | se, trials if used |
|---|---|---|
| cost | dual cost, greatest single upper-tail cost, output entropy relative to blank | grid change, integrated primal cost |
| tail | multiplier, required pulse tail, raw pulse tail | single-tail cost, blank tail |
| middle | exact-one cost, full cost | |
| matrix | output index, transition probability from row index | |
| blank or pulse | sampled, predicted, uncorrected frequency | binomial error, sample size |
| curve | joint cost, first and second tail costs | first raw excess, first multiplier |
| design | upper blank, lower pulse, joint lower bound | blank and pulse event counts |

## Prospective experiment

Choose a single known-phase mode at unit calibrated coherent input, 80% efficiency, independent Poisson background 0.04 and a counter saturating at two. The classical comparator with direct access to incident intensity and a Poisson emission rule gives the same target. Randomly interleave 200,000 gates per input. Retain all launches including misses and coincident counts within the gate. Independently verify phase, flux, pileup, dark triggers, recovery, leakage and afterpulsing with separated known injections. For the writing model establish isotropic independent final noise fraction at least 0.25 and total mean control cost at most 2.30 with no saved intermediate observation. Finite command limits and a calibrated monitor are needed to bound unobserved cost. Failure to establish these premises makes this comparison inconclusive.

Use only the one joint test with fixed weights 4.5 and 5.5 on the at-least-one and at-least-two events. Form one-sided exact binomial upper blank and lower pulse limits for both tails at error 0.002 each. Increase blank rates by 0.0004 and 0.00005 respectively, reduce both pulse rates by 0.003. Require all calibrations and corrections jointly valid except with probability 0.002. Nesting of event counts needs no independence between the two thresholds. The total error bound by union is 1%. Evaluate the dual at these rates and late fraction 0.25. Monotonicity in the blank and pulse rates and inclusion of the allowed control classes make this conservative. Bound the integral above by right endpoints on a mesh of 0.001 from −10 to 10 with both tails included. Reject the specified writing model only if this lower bound exceeds 2.30.

At hypothetical event totals (7,842, 156) for blank and (113,658, 41,131) for pulse this lower bound is 2.4683. It survives calibration while the largest of the separate ideal event costs, 2.1642, is below budget. These figures describe a proposed test in a monitored analogue. No detector measurements were made.

# Separating the physical channel from its arrow description

[Reader](wholephase.md) · [Screen and decision](wholephase-protocol.md) · [Proof](wholephase-proof.md)

## A conditional experiment

Use the same [one-input, three-carrier experiment](phaseprice-check.md) with six uniform phases and one randomly chosen receiver. Randomize the source settings without giving them to the distribution device. Send the phase command for the matched sign only to the selected analyzer after distribution. A separate information channel from the preparation system to the distributor could invalidate the limit. Standard prediction for the central Dicke isometry is $R=2/3$. A common planar description of all three outputs of any such qubit channel requires $R\le(\sqrt5-1)/2$. Given calibrated independent efficiency .90, score a detected plus as one, minus as negative one, and missing, multiple or invalid events as zero. Keep every launch.

| Forecast | Registered plus | Registered minus | Empty | Mean |
|---|---:|---:|---:|---:|
| All-receiver bound at equality | .7281153 | .1718847 | .10 | .5562306 |
| Unrestricted central isometry | .7500000 | .1500000 | .10 | .6000000 |

No local double should occur for the stated single-occupancy input and deterministic output encoding. Distinct receivers can register simultaneously. Require the independent source, leakage, gate, multiphoton, phase, background and process calibrations in [49C](phaseprice-check.md). In particular, confirm the additional carriers are independent of the source phase. Confirm marginal sign, timestamp and missed records do not change with other readouts. Calibrate actual channel performance separately. Unknown losses or nondeterministic success can invalidate the comparison.

The [predeclared single comparison](wholephase-test.csv) uses 32,307 independent launches under .005 total mean bias per model. Above .5781152949375 reject the joint-arrow hypothesis for the specified input and instrument. At or below it reject the calibrated central isometry forecast in this comparison. One-sided risks are below .01 by Hoeffding with margin $(.6-.5562305898749)/2-.005$ and score range two. These two forecasts leave room for other devices. This design does **not** resolve the small difference between the optimum for the pairs and the optimum for the whole.

The contrast comparison reuses 49C's settings. To report both it and the pair-only test, freeze a common 56,049-launch sample before data collection and use the two thresholds .5781152949375 and .58125, budgeting .005 one-sided risk per comparison. By the union bound their family risk is at most .01 under the corresponding decision assumptions, without treating shared launches as independent replications. No experiment has been run.

Using the single matched sign assumes the one-qubit input and fixed channel or independently established first-harmonic law. To relax that premise, use additional common-dial settings to measure the correction terms in the [proof](wholephase-proof.md). Include confidence and loss corrections for products of $k$ signs, which are reduced by $\eta^k$ under independent erasure. The single-score trial budget does not cover this more general test.

## Reproduction and attempts to break the answer

Run [wholephase.py](wholephase.py) and [wholephase_plot.py](wholephase_plot.py) with Python 3.12.14, seed 4904 per [Replay](README.md#replay). Six tables and one figure reproduced byte for byte in a clean directory.

* [Full complex states and counts](wholephase-full.csv) for one to seven receivers compare a fixed Kraus map against the finite product ensemble, including all sign strings for common and independently varied dials, phase zero and three extra source phases. Maximum state and sign errors below $10^{-15}$, mass errors below $3\times10^{-15}$.
* [Random-order check](wholephase-gram.csv) enumerates up to 5,040 permutations of different arrows and compares every matrix diagonal to direct subset averages. Floating point errors below $10^{-8}$.
* [Independent linear programs](wholephase-grid.csv) optimize positive angle weights on two shifted grids, refining each four ways. This tests attainability in the simpler shared-angle class. Grids containing the exact directions reproduce the formula within $10^{-8}$ including 11, 19 and 32 receivers. At 32, sampling 34 points including the direction opposite the source yields only .50 versus .50214205 after the half-step adjustment. A numerical grid alone gives a lower bound.
* [Channel and wave](wholephase-data.csv) compare the symmetric-basis map through 64 outputs with a separately diagonalized temporal loss matrix. Increasing the claimed contrast by .001 with no extra harmonics produces a negative eigenvalue in each case. The unrestricted values use the [established phase-cloning formulas](phaseprice-protocol.md).
* [Probe checks](wholephase-probes.csv) use shared dials on $2n+1$ nodes. Perfect label copying leaves all aligned harmonics at one and violates the single-input law on a sufficiently rich set. Two antipodal inputs are orthogonal, so the same perfect copying is physically allowed on that set. A grid of $n+1$ input angles can alias a legitimate first harmonic into the order $n$ average. The alias vanishes for $n+2$ and $2n+3$ probes. This tests the chosen proof and gives no minimality claim for the number of probes.

All tables describe calculated probabilities, bounds or deterministic checks. No sampled grid is an experimental population.

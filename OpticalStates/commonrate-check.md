# 44A · Testing the common-geometry slopes

[Reader guide](commonrate.md) · [Proof](commonrate-proof.md) · [Frozen design](commonrate-protocol.md)

Run the [solver](commonrate.py) and [plot script](commonrate_plot.py) from the root in the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/commonrate.py
python3 -B OpticalStates/commonrate_plot.py
~~~

[Rate table](commonrate-data.csv) · [Figure](commonrate.png)

## Verification

* [Exact recurrences](commonrate-exact.csv) plus a Bernstein tail bound give global slopes. Independent [linear programs](commonrate-lp.csv) use floating point Legendre evaluations with nonnegative harmonic weights, total mass and edge response as constraints. They recover the two endpoints within $10^{-9}$ once the extremal degrees are included. At $\delta=0.005$ odd degrees through 12 give a false lower bound 0.6925125. Degree 13 lowers it to 0.6917693. The held-out $-3/5$ target needs degree 31 to reach the reported upper slope.
* [Actual features](commonrate-arrows.csv) use real and imaginary components of normalized spherical harmonics. At $\delta=0.005$, 256 fresh Haar rotations per construction test the scores and direct finite Gram eigenvalues. Target and edge comparisons are within $10^{-9}$. The [controls](commonrate-controls.csv) include degree 101, a degree-four failure of complementation, and the [plateau](threepoints.md) and [bump](seventyrate.md) alternatives. The latter have negative eigenvalues below $-1$ on the sampled 96-setting lists. These negatives refute a common geometry for those mathematical tables. Absence of negatives on one list would not prove global validity.
* [Anisotropic check](commonrate-rotation.csv) uses the global arrows given by a latitude twist of strength $\pi$. At 100,000 rotations the target mean is 0.48733 with Monte Carlo standard error 0.00095. Direct quadrature in [43Z](seventyrate-orientation.csv) gives 0.48890. Both are inside the mean bound. Fixed orientations sampled in the same test range from below 0.001 to above 0.97. The twist does not preserve antipodes. NumPy seed 4401 is used sequentially for the constructed features, random rotations and controls. The standard errors concern synthetic settings. They exclude detector noise.

## Repeating the 70/30 precision comparison

Use [43Z's one-qubit preparation and binary measurement](seventyrate-check.md) with freshly randomized common rotations and **the same diagnostic 80% alternative**. The conventional qubit answer at $2/5$ is 0.7. A classical analyzer gives the same power fraction. Converting it into a yes rate is additional physics. A general common geometry predicts a bound, not necessarily equality.

For a two-sided theorem allowance 0.008 choose $d=0.008/R$ at exact geometry where $R$ is the larger absolute slope. Require an empirical edge rate at most $0.25+d/2$, independently bounded systematic error $d/10$, and one-sided statistical allowance $0.4d$ at error probability 0.002. Hoeffding gives $\lceil\log(500)/(2(0.4d)^2)\rceil$ independent calibrations. [Counts](commonrate-sampling.csv) are sufficient designs. They are not optimized sample minima.

| Premise | Admissible edge excess | Calibration launches |
|---|---:|---:|
| Previous three scalar shape bounds, design as run | 0.000010 | 194,206,503,076 |
| One common contrast geometry | 0.00328947 | 1,794,779 |
| Also reverse the analyzer by swapping signs | 0.00485984 | 822,282 |

With an independent model approximation error $\eta$ replace $d$ by $(0.008-\eta)/R-\eta$ if positive. For example an error of 0.001 takes the ordinary common-geometry design to 5,504,765 calibrations. The measurement error budget is separate.

**For rejection toward 80% only**, the upper slope is all we need. The [one-sided calculation](commonrate-upper.csv) gives 48,552 edge calibrations using $d=0.02$ in the unrestricted model. In the ideal reversal model no edge estimate is needed to test the upper ceiling alone. This is a consequence of the same two inequalities, not an additional rejection opportunity. It does not estimate the lower bound or verify the reversal premise.

Use the original independent target rule, **at least 494 yes records in 656 launches**. The worst rates 0.71 and 0.79 include the additional 0.002 target measurement allowance under the candidate and total 0.01 under the diagnostic alternative. [Exact tails](seventyrate-sampling.csv) give size below 0.00781 and miss below 0.00985 conditional on qualification. Adding the edge error probability keeps size below 0.01. The other cases are mathematical controls. Require independent calibration of angular separation, source drift, label reversal, rotation uniformity, readout and failures. Assign all invalid attempts a fixed binary result and include them in the bias budget. Failed calibration makes the conditional test inconclusive.

These savings purchase a stronger premise. Testing a general contrast law needs accurate tables on many settings and control of hidden modes. Neither these counts nor the two simulated examples establish that every physical apparatus admits such a geometry. No new measurements were made.

# Testing a continuous alternative and the many-mode law

[Reader](onecalibration.md) · [Proof](onecalibration-proof.md) · [Literature and protocol](onecalibration-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onecalibration.py
OPENBLAS_NUM_THREADS=1 python3 -B onecalibration_plot.py
~~~

[636 rows](onecalibration-data.csv) · [Code](onecalibration.py) · [Plot](onecalibration_plot.py)

**Comparison.** Full inputs span the first $d$ coordinates. The detector basis is given by the rows of a unitary. With equal uncorrelated classical input powers the deterministic mean power in a row is the sum of squared overlaps with the full inputs. This is an allowed receipt law if that power is read on each trial. For the conventional Slater state the code instead expands each alternating amplitude over permutations and squares its modulus. It sums the resulting full detector patterns to compute every subset probability. It separately takes the corresponding principal minor of the projected matrix of overlaps. The probabilistic mixture between the deterministic and the discrete models is a control. In particular its mean agrees even where individual values fail.

Under seed 55721, the script checks dimensions 4 through 8, including ranks 1 through 5 in selected pairs, with 12 bases per pair. The first basis mixes one full and one empty channel 70/30. Others include a reversed detector order and complex frames. An independent unitary remixes the complement of the first two outputs. The largest absolute discrepancy of the inclusion formula is below $3\times10^{-15}$, of the four untouched joint probabilities below $10^{-15}$, and of the covariance law below $10^{-15}$, against tolerance $10^{-9}$. The frame rows store the mixing coefficient, first output mean and variance, covariance of the first two outputs, squared off-diagonal entry and the three errors. Rows sharing a basis are dependent checks.

The final 300 rows are three-mode checks. Fraction gives the probability of a half. Each trial has three rows. The program also checks the six pattern weights, marginals and nonnegativity on 20,000 simplex draws and 3,465 varied completions at fixed first weight. Algebra proves validity on the full domain. These tests show feasibility of the counterexamples, without assuming a laboratory realizes them.

### A finite calibration and one held-out test

Use a lossless, calibrated four-mode mixer with the first two input modes full and the remaining two empty. Analyze nonnegative amounts relative to an independently established full reading. At a 70/30 mixing of full with empty, the ideal full law gives zero mean of the bounded score $4X(1-X)$, while the deterministic continuous law gives .84. A 43% discrete mixture gives .4788. At a second, held-out 50/50 mixing the predictions are 0, 1 and .57. A thresholded click is insufficient. Verify phase, mixing, calibration of intermediate amounts, input reproducibility, leakage, timing, recovery, dead channels and residual cross talk independently. Check the marginal after remixing the other outputs. No finite selection verifies all-basis consistency.

Suppose the bounded score is available with per-arm systematic mean error below .01 including out-of-range and invalid trials. Retain all launches and use the adverse endpoint on invalids for each bound. Allocate .001 joint calibration failure probability. With 50,000 independent launches per arm, set $e=.01+\sqrt{\ln(500)/100000}\approx .01789$. Under the theorem the true mean of the second score is the first divided by .84. Reject the common-coefficient prediction only if the measured second mean minus $e$ exceeds the measured first mean plus $e$ divided as a whole by .84. Total one-sided false rejection is at most .005 by Hoeffding and a union bound. For a zero empirical calibration score, the predicted upper bound on the second true mean is about .02131. No data collected. A pass leaves fractional models with a common coefficient viable, and the finite test does not verify the full determinant law.

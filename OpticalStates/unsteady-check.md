# Noisy preparations, numerical controls and a measurement design

[Reader](unsteady.md) · [Proof](unsteady-proof.md) · [Literature and protocol](unsteady-protocol.md) · [560 rows](unsteady-data.csv) · [Calculation](unsteady.py) · [Plot](unsteady_plot.py)

From OpticalStates use the [pinned environment](README.md#replay) with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B unsteady.py
OPENBLAS_NUM_THREADS=1 python3 -B unsteady_plot.py
~~~

### Independent event sums

The script generates whole records from squared minors for the filled branch and a single occupied orbital carrying the whole amount on the rare branch. It adds deterministic power before summing the individual records. Neither the covariance identity nor the error bound generates any outcome. The code compares the histogram of the two-output sum against a separate aligned measurement, the measured covariance against the split formula, and the same pair covariance computed from both orthogonal completions using independent sign reversals. Global multiplication of every record by four must multiply the score by sixteen.

There are 320 two-mode examples including a deterministic wave, filled reference, uncorrected and corrected counterexamples at 50/50 and 70/30. There are 240 further cases with complex rotations at ranks 2, 3 and 4 including rank 3 in dimension 4. Seed 55725. The largest direct error was below $1.34\times10^{-15}$ and the two decompositions of a shared covariance agreed within $3.34\times10^{-16}$ at tolerance $10^{-9}$. The histogram keys are rounded to ten decimal places. Cross terms and their checks are reported only for balanced settings, with zeros as placeholders on the 70/30 rows. These are finite event sums, with no time integration or sample-based estimate of a probability. Agreement on the tested families does not establish necessity.

In the balanced corrected example at $r=.04$ the joint covariance is $-.25$, the aligned variance on that full direction is $0.035503$ and the output variance is $0.267751$. The true maximum standard deviation over the full plane is $0.192308$. A meter testing the balanced covariance alone would miss the discrepancy. The exact proof also treats the alternative correction based on subtracting squared transmission times the input variance.

### What the instrument should report

With two occupied modes, at least two blanks and an independently calibrated total of two, preselect one balanced setting. Keep both readings, the total over all channels and a validity flag on every launch. Compare the distribution of the sum on the chosen pair with a separate bypass run. Compare the covariance score with four times the variance of one port minus twice the variance of the sum. Use rotations of the remaining outputs, dark runs and independent linearity, saturation, timing, crosstalk and loss controls. The same incoming state must be reproduced. Deterministic wave powers give zero score. Filled fermion modes give one. For independent thinning of an incident integer count, the usual conditional variance formula gives the score equal to incident mean minus variance in count units. The surface cost alone selects none of these laws.

### Conditional precision calculation

Use one primary comparison, designed after the mathematical work. Assume a separately justified uniform aligned standard deviation ceiling $10^{-4}$ in the above units. A sample of aligned angles by itself is insufficient. Pair independent, identically prepared launches into $K=10^7$ pairs. For one preselected output record $Y=(X-X')^2/L^2$ in $[0,1]$. Clip measured scores to this interval, entering zero for missing pairs. Require independent checks that upward bias in the mean score is at most 0.0005 with failure probability at most 0.001. With one-sided Hoeffding error 0.004, put $e=0.0005+\sqrt{\log(250)/(2K)}$. Under those conditions, with joint error at most 0.005,

$$
M_{\min}^2\ge D-32L\sigma\ge 8(\bar Y-e)-2\sigma^2-64\sigma .
$$

Reject the restricted hypothesis $M_{\min}\le0.95$ for $\bar Y>(0.95^2+2\sigma^2+64\sigma)/8+e$, about 0.114638. At the ideal filled value 0.125 the implied minimum exceeds 0.99267. These are proposed precisions. No data were collected. If the ceiling, independence, balanced settings or other premises are unsupported, this test is inconclusive. The proposed budget is conditional on the uniform ceiling. Its verification is a separate problem. A low score only fails to reject. Multiple settings selected by their outcomes require a new error budget.

The sign-reversal measurements in §3 of the [proof](unsteady-proof.md) can estimate individual cross terms directly. For a specified pair of directions these values can replace their worst-case upper bounds in §4. Direct mean measurements are easier for that task. The remaining value of the general comparison is mathematical control over unseen directions.

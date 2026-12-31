# Resolving two counts in one gate

[Reader](counttail.md) · [Proof](counttail-proof.md) · [Literature and protocol](counttail-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B counttail.py
OPENBLAS_NUM_THREADS=1 python3 -B counttail_plot.py
~~~

[683 rows](counttail-data.csv) · [Calculation and sampler](counttail.py) · [Plot](counttail_plot.py)

## Reproduction

Seed 55621. In the table, low and high are the two means. For cap rows, distance is the maximum through the displayed cap, check is the requirement of that single vertex, and low_rate and high_rate give probabilities for small caps. For large rows compare a single vertex to its asymptote in check. A factorial series starting at the threshold and a log-normal inverse cover counts through $10^{11}$ without rounding a probability to zero before inversion. The first 40 gaps for each pair agree with SciPy survival probabilities and ordinary quantiles within $10^{-8}$. The very large rows illustrate the asymptote only. Curve rows give the attainable pulse rate in check.

For caps through two at the lower backgrounds and four at 0.45 and 2.4, a linear feasibility problem enforces one row-stochastic matrix and both output laws. HiGHS feasibility tolerances are $10^{-10}$. Check rows and probability residuals to $10^{-8}$. All cases pass at the bound and fail at 0.01 less separation. In kernel rows low_rate and high_rate are interval and output indices, check is the conditional probability. In off/on rows these three fields are output index, observed frequency and prediction for 10,000 and 180,000 independent samples per case. Tolerance is six binomial standard errors plus five observations. Thinned rows use independent Poisson launches, binomial efficiency and Poisson dark counts in 200,000 gates, with pulse indicator, observed and predicted tail probabilities and six standard errors as tolerance. These are simulation checks, with no inference from grid density.

## Predeclared example for a future experiment

Use a single known temporal mode, stable phase relative to the reader, randomized blanks and coherent pulses, separate calibration of photon flux, mode overlap, efficiency, number resolution, phase and noise. Fit nothing on test gates. Register 0, 1, or at least 2 in one fixed gate and include every gate. Control pulse leakage, dark events, pileup, missed triggers, afterpulsing, recovery and cross-talk with separated gates, blocked inputs and calibrated single and paired injections. A split pair of on/off readers requires a different prediction. Counts within a pulse include the full coherent multiphoton component.

Use 50,000 independent gates of each kind and only the at-least-two event as primary. For the **harmonic fixed-noise hypothesis** require independent calibration giving an upper separation $d_U=2.02$ and bounding upward blank-rate corrections by 0.00005 and downward pulse-rate corrections by 0.003 with joint failure probability at most 0.004. If those requirements or independence fail, withhold this test. Use one-sided Clopper–Pearson limits with error 0.003 each, widening by the respective corrections. Reject only if $\Phi^{-1}(p_{\rm pulse,L})-\Phi^{-1}(p_{\rm blank,U})>d_U$. The union bound gives at most 1% false rejection. Other means and thresholds are exploratory.

For planning, 39 blank and 10,283 pulse events near the predicted means give corrected bounds 0.001241 and 0.197715, required separation at least 2.1757 and pulse ceiling 0.15732 at $d_U$. The design row stores these as low_rate, high_rate, distance and check. These are hypothetical counts. A violation excludes this calibrated noisy record as the only input to a classical reader. It cannot establish the microscopic source of counts.

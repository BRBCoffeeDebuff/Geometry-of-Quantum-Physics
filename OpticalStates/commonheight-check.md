# Checking the fluctuation bound and a prospective test

[Reader](commonheight.md) · [Proof](commonheight-proof.md) · [Literature and protocol](commonheight-protocol.md) · [605 rows](commonheight-data.csv) · [Code](commonheight.py) · [Plot](commonheight_plot.py)

Run from OpticalStates in the [pinned environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 were used.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B commonheight.py
OPENBLAS_NUM_THREADS=1 python3 -B commonheight_plot.py
~~~

## Numerical verification

At seed 55724, enumerate all $d$-element subsets of output ports. For each event evaluate the squared absolute determinant of the occupied input columns restricted to that subset. Add the deterministic residual power to the event and accumulate the full covariance. The target moment formulas play no role in generating events. Rotate the complementary outputs by a fresh complex unitary and compare the joint histogram of the two fixed readings. This checks the example attaining the bound. Necessity comes from the proof.

| Rows | Comparison |
|---:|---|
| 32 | Two full directions, two blanks, 50/50 and 70/30, four discrete step sizes including zero, global scale 1 and 4 |
| 450 | Five preparations, 30 frames each including one rotation within the full space, three step sizes. Includes rank three with just one blank and rank five in eight modes |
| 123 | Sharp upper bound at 41 points for each of ranks two, three and five. The two-mode construction here uses one blank in dimension three, where it remains an example of attainability. The necessity proof requires at least four modes |

Worst mean or covariance discrepancy was $2.23\times10^{-15}$ or less. The largest half sum of absolute pair discrepancies was below $9.2\times10^{-16}$ after rounding bin coordinates to ten decimal places. Both pass $10^{-9}$. These are floating point checks of finite sums. There is no estimated experimental frequency, integration time step or sampling error on each event sum. The random settings do not establish a universal theorem.

At 70/30 and full spectrum $(1,1.6)$, step one plus residual wave power gives the dim output 0 or 1, and the bright output 0.42 or 1.42, with upper probability 0.7 in either experiment. Both variances are 0.21. A deterministic wave alone gives 0.70 and 1.12, with zero variances. Rescaling all amounts by four multiplies the spread by four and the variance by sixteen. The ratio in the plot is unchanged. The right panel illustrates the corresponding balanced settings analytically.

**Broken premise.** Rotate the two occupied inputs of the photon number state $|1,1\rangle$ by a balanced splitter. The normalized output is $(|2,0\rangle-|0,2\rangle)/\sqrt{2}$ up to phases. Add two untouched blanks to make four modes. An aligned reading has standard deviation one although $\mu/2=0.5$. Aligned readings fluctuate. The violation identifies the failed premise directly. A filled fermion pair instead gives exactly one at each aligned output, and mixing one of those modes with a blank gives spread 0.5. Standard quantum mechanics predicts both results.

## One prospective comparison, specified after the theory

Prepare the same rank-two source repeatedly in a lossless four-mode analyzer. Calibrate the total $L$ independently in linear units. Use separate bypass runs, dark runs, full-space rotations, and changes of the two unused outputs to check steady readings, blanks, gain, drift and consistency. Test for clipping, mode mismatch, undetected exits, phase-dependent loss and false events. Keep continuous or number-resolved readings and all launches. A click threshold destroys the information needed here. A finite list of checks can falsify the premises but cannot certify them over all bases.

Preselect one 50/50 mix with a blank. On each of $K=10^6$ independent pairs of identically prepared trials record $Y=(X-X')^2/L^2$ at that output. For ideal readings $0\le Y\le1$ and $E Y=2\operatorname{Var}(X)/L^2$. Clip observed scores to the same range, assigning zero to a missing pair for this lower test. Require independent calibration to bound any upward bias in the expected score by 0.001 with failure probability at most 0.001. If drift breaks independence or calibration fails, report the test as inconclusive. Do not count the two trials as two independent scores.

Under these conditions one-sided Hoeffding with tail 0.004 gives a joint error budget at most 0.005 and

$$
e=0.001+\sqrt{\log(250)/(2K)}=0.002661545,\qquad
\frac{b}{\mu}\ge d\sqrt{2\max(0,\bar Y-e)}.
$$

At rank two reject the restricted hypothesis $M_{\min}\le0.95\mu$ if $\bar Y>0.95^2/8+e$, approximately 0.1154741. The ideal equal filled pair predicts 0.125. At that value the full amounts would be bounded between 0.98929 and 1.01071 times the mean per mode, rounding outwards. This design has one primary comparison. Selecting the best setting retrospectively would invalidate its error budget. A low score cannot by itself establish unequal amounts. A score incompatible even with $b/\mu\le1$ challenges the model or its calibrations.

No experimental sample was taken. The allowance for score bias does not justify replacing exact full-mode steadiness by an approximate premise.

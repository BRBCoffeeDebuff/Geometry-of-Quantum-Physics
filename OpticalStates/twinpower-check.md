# 41T · Distinguish the pulses without measuring a cost directly

[Introduction](twinpower.md) · [Proof](twinpower-proof.md) · [Protocol](twinpower-protocol.md)

On fresh copies of the prepared state use a spectrometer, a coherent projection on the second Laguerre mode and, separately, an ideal Fourier time measurement. All records use an independent reference for the pulse origin. A calibrated fermionic analyzer can rotate the specified particle and vacancy pairs into the matching basis, undo the known second-mode preparation and read the local occupations. It must verify the target effect on the input register. Hidden excitations are not ruled out by a local success alone. Missing triggers and losses are included as failures with a separate loss flag.

## Test and comparisons

* The primary contrast is one mode probability, .551724 versus .275862. Classify the two promised pulses by the midpoint .413793. At least 59 successes in [141 trials](twinpower-test.csv) rejects the lower promise. Fewer reject the higher one. Under independent trials and at most .01 absolute bias per promise, each one-sided Hoeffding bound is .00990 or less. Intermediate preparations are possible. Other projections and clock records are diagnostic. There are no experimental data.
* Verify the width, translation and phase response independently using known modes and superpositions. For example an input trace distance .003, effect operator error .004 and missing fraction .003 exhaust the bias allowance. The second-mode probability for A changes by .01905 when the dimensionless delay $\Delta t/(2\tau)$ reaches .01. At .001 the shift is about .00193. [Offset scan](twinpower-clock.csv) includes the opposite delay and an alternative first-mode test. A loss of phase alignment can destroy the comparison. A common translation of the state and analyzer leaves rates unchanged.
* The conventional quantum prediction is projection probability. A classical matched filter on a normalized complex waveform gives the same fractional energy in that mode. Plain spectrometry sees the same distribution in both cases. Repeating a measurement of spectral intensity alone cannot decide which ideal pulse was sent. This test addresses sufficiency of the measured input data. It does not compare the resources of two physical sources unless their Hamiltonians are separately bounded.

## Independent checks and controls

For the clock plot let $P(x)=\sum p_j x^j$ and $s=(t-t_0)/(2\tau)$. We use the normalized positive-frequency Fourier amplitude

$$
 F(s)=\frac1{\sqrt{2\pi N}}\sum_j p_j\frac{\Gamma(j+3/2)}{(1/2+is)^{j+3/2}} .
$$

Its intensity is normalized in $ds$. This is an ideal covariant Fourier time measurement or a coherent waveform readout. No intrinsic time of detection has been derived. A resolution function must be convolved with these rates for a real clock. The reference projection uses $\int_0^\infty x^n e^{-(1+i\delta)x}dx=n!/(1+i\delta)^{n+1}$.

* [Code](twinpower.py) checks [five paired examples](twinpower-data.csv) and [256 additional complex root pairs](twinpower-checks.csv), seed 4125. Independent singular values, density eigenvalues, shifted projections, determinant, conjugation, and a 20-state exchange exponential agree within $1.9\,10^{-15}$ in the recorded normalized tests, against $10^{-9}$.
* [Numerical quadrature](twinpower-grid.csv) acts directly on the continuous kernel, including a displacement and overall phase. It also integrates the mode amplitude and, in a separate square-root variable, the complex Fourier trace. At cutoff 48 in $x$ and 160 nodes the maximum discrepancy was $5.9\,10^{-8}$ or less. Extending to 80 reduced it below $1.5\,10^{-12}$. The required tolerance was $10^{-7}$. Deliberately replacing the kernel by its absolute value gives the same incorrect largest amplitude .94405 for A as for B, where the replacement happens to be exact.
* [Profiles](twinpower-curves.csv) are deterministic. [Synthetic counts](twinpower-sampling.csv), seed 4126, use independent categorical mode draws with nested prefixes. At 141 launches observed rates were .5390 and .2482, with nominal standard errors .0419 and .0376. These draws only test counting precision.

Run from the repository root using Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/twinpower.py
python3 -B OpticalStates/twinpower_plot.py
~~~

# 41G · Protocol for a detector that sometimes sees two

[Reader](fewpairs.md) · [Derivation](fewpairs-proof.md) · [Frozen design](fewpairs-protocol.md)

## Instrument and decision

Prepare the filled chiral ladder with a repeatable drive. Collect two orthogonal first-harmonic channel differences by unit swaps into two blank oscillator receivers at $\Omega$ as in [41E](several-check.md). Record their full numbers in units $\hbar\Omega$ on every trigger. Count a total of one as a single, at least two as a multiple. Preserve ambiguous readings with a separate flag and include them as neither success nor multiple in the denominator of all trials. Calibration must cover those losses.

For the primary comparison there are two **independent** preparation conditions.

* The total available grade is at most two. Opposite unit shifts on two filled directions and two emptied directions followed by a stationary mixer do this exactly in the ideal model. Verify the available energy from the input levels and control spectrum. A mean energy of two is insufficient. An uncertain tail invalidates this step.
* Quadrature measurements against a calibrated reference on separate preparations bound the summed squared mean amplitudes by .01. Check phase drift and reference strength separately. The preparation must repeat, including its phase distribution.

Let $p$ be the true unconditional single rate. If $p\le.86$, the recorded single rate is at most .87 under the .01 absolute bias allowance. Otherwise $s\ge p-.01>.85$ and [the theorem](fewpairs-proof.md) requires $F_2\ge.0502980$. With at most two quanta and at least 90% efficiency for classifying a multiple, the reported multiple probability is at least .0226341. These cases exhaust the proposed local source.

Use **442 independent identical trials**. Reject this family only for **at least 401 reported singles and at most two reported multiples**. The two null cases have binomial tail bounds .009632 and .002560 respectively. Use the larger since each possible null belongs to one case. At the alternative, a prepared one randomly omitted 5% of the time with zero true multiples, the reported single probability is at least .94 and the false multiple rate at most .0002. The sum of the two miss bounds is .002574 or less. This union bound does not require the two statistics to be independent. The stated errors are conditional on calibration and stationarity. Allocate calibration failure probability separately.

Use dark, single and double standards at varying delays and both port combinations to calibrate losses, recovery, coincidence windows, number saturation and misclassification. For example, zero false multiples in 23,024 independent standard trials gives a one-sided 99% binomial upper limit below .0002. Calibration can be more expensive than the main comparison. A conditional Poisson model driven by classical intensities has at most $1/e$ true singles. Standard coherent quantum evolution of the specified fermionic system gives the same predictions as this note. The alternative changes source operation. No conclusion concerning arbitrary single-photon sources follows.

[Decision table](fewpairs-test.csv) searches integer sample sizes from 1 through 100,000 against the stated two thresholds. At grade three the comparison works at 1,111 trials. At four, eight and twenty it fails for this rule. Rows marked False give the smallest worst error found. They are failed designs. The false-multiple miss term increases beyond the search range and already exceeds .01 there. These diagnostics do not justify changing the predeclared primary rule after seeing data.

## Calculations and controls

The [solver](fewpairs.py) creates occupied fermion amplitudes as products of signed minors and acts with the density hops. A second calculation Fourier-transforms the driven symbols and evaluates all three nonnegative contributions to $F_2$. These are the squared vacuum and one-pair coefficients in [41F §1](neverpair-proof.md), plus the two-pair expression in [the proof](fewpairs-proof.md). The last expression is independently expanded in antisymmetric indices.

In the primary four-channel check, shift two streams up and two down by one. The first two columns of a balanced three-channel frame are the occupied spinors in levels $-1,0$. A fourth empty direction mixes into channel one with relative phase .47 radians. Acceptance is fixed to the two orthogonal differences among the first three channels. At zero angle this is the shared-vacancy example. At 40 degrees the calculated pair moment is .07184, so double counts have probability .03592. For two independent balanced pairs with separate difference analyzers the number law is $(1/4,1/2,1/4)$ and $F_2=1/2$. The bound gives only .12969, a visible slack.

[74 cases](fewpairs-data.csv) include complex analyzer rows, shifts by two, six channels and harmonics two and three. The largest residual is below $1.2\,10^{-15}$ with tolerance $10^{-9}$. A blank CSV entry for a count probability means two moments do not fix it at that grade. [Ten partial rotations](fewpairs-partial.csv) test cancellation with the coherent mean. [Cutoff and sampling](fewpairs-grid.csv) vary independently. Four samples give false promotions through aliasing, whereas depth one is already sufficient at 64 samples for these single shifts. At depth six and 32 or more samples the moments agree within tolerance. [Curves](fewpairs-curve.csv) and [plot](fewpairs_plot.py) show the conservative bound. Grid points are deterministic checks.

Reproduce with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No Monte Carlo samples.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/fewpairs.py
python3 -B OpticalStates/fewpairs_plot.py
~~~

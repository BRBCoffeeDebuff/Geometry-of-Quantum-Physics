# A limited range of phase control

[Reader](windowclock.md) · [Registration](windowclock-protocol.md) · [Mathematics](windowclock-proof.md)

Use the [same 49-path apparatus](shortmask-check.md) and a fresh entangled reference for each first-row trial. On the interval from zero to one target radian, randomize control strength with the conditional Poisson density at scale .01 or independently with a uniform density. Compare with the diagonal target for the chosen setting. Check the distribution of commands and independently measure the actual phase on known energies. Limit the combined absolute probability bias from this, preparation, switching, drift and readout to .0002 in either model. Treat loss and incomplete recovery as failures. Record all starts and settings.

* In the primary near-zero design, ideal and substituted miss rates are zero and .00009327032. Their bias intervals overlap. A bias below .00004663516 is necessary for separation.
* The uniform test has substituted miss rate .00321976528. In 4,167 independent uniform launches reject ideal recovery at five or more failures, or that specified substitution below five. [Exact binomial errors](windowclock-test.csv) are below .001683 and .004992 after allowing the bias, meeting .005 per direction per comparison. No extra settings are used to claim detection. Other laws and grid sizes are sensitivity checks. A finite test of this alternative neither reconstructs arbitrary hidden energy nor distinguishes the geometry from standard quantum mechanics. No physical trial.

## Reproduction

Use the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, deterministic calculations.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/windowclock.py
python3 -B OpticalStates/windowclock_plot.py
~~~

[Code](windowclock.py) · [Plot](windowclock_plot.py)

* [Optical table](windowclock-data.csv) compares adaptive integration with equal-probability midpoint grids of 16 through 4,096 commands and independent direct path propagation at selected grid points. An analytic sinc integral checks the uniform average to $10^{-9}$. At 4,096 the primary quadrature discrepancy is $3.1\,10^{-9}$, distinct from its worst angle error .0187 radians and the adaptive estimate below $3\,10^{-14}$. The uniform grid has discrepancy below $2\,10^{-11}$. These numerical nodes are separate from trial counts.
* [Outer-function checks](windowclock-power.csv) include a held-out interval [.07,.47] and a comparison with an invalid linear error rule. [Sign control](windowclock-sign.csv) uses ordered matrix exponentials. At one radian the fixed-order symmetry error is .122417, dropping below $10^{-15}$ with the correct reversed order. [Finite mean square](windowclock-rms.csv) integrates trial norms and moments independently to $10^{-9}$. None of these tests establishes optimality under extra physical constraints.

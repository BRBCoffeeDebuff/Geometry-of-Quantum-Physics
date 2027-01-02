# A spectral comparison with explicit matched inputs

[Reader](onepartner.md) · [Proof](onepartner-proof.md) · [Literature and protocol](onepartner-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onepartner.py
OPENBLAS_NUM_THREADS=1 python3 -B onepartner_plot.py
~~~

[Code](onepartner.py) · [Plot](onepartner_plot.py) · [31 rows](onepartner-data.csv)

Seed 55523. The code builds the actual power matrices, changes frames independently on every plane, tests the commutators with every candidate turn up to ten paths and checks an independent held-out vector for every passing sign. It diagonalizes the mean link reading through 64 paths and compares with the two sectors of the cycle. For three through ten paths it solves all angle constraints with independent choices of sign and recomputes the power lists. Check tolerance $10^{-8}$. Larger rings omit exhaustive columns. The plotted gap comes from numerical diagonalization. No laboratory measurements were made.

The three-path reflected ring has eight matches up to sign on the generic example and one on the aligned example. At ten paths these numbers are 1024 and one, with gap 0.00489435. At 64 paths the gap is $1.8821\times10^{-5}$. The ordinary ring permits a whole circle. Further controls include two contradictory pair readings, a one-plane anisotropy, disconnected paths and 24 tests of the $3+3$ counterexample. Grid points and sign choices are not experimental trials.

## One predeclared exclusion

Use three paths with two calibrated real quadratures each. On separate launches choose one of the three links uniformly and measure its normalized transmitted power. Fit the symmetric mean response $Q$ from six coordinate inputs and fifteen normalized pair sums. The ordinary aligned chain closed without reflection has a repeated maximum. Closing it with a reversal gives top eigenvalues $2/3,1/2$. A physical implementation can use programmed real waveforms and real electronics. It requires no perfect conjugation of an unknown quantum state.

If all 21 measured means are within $\epsilon$ of their ideal values, polarization bounds the operator error by $11\epsilon$ as in [55V](invisibleturn-proof.md). The two leading eigenvalues each change by at most this much. Reject the all-input ambiguity and therefore the common phase premise if the measured gap exceeds $22\epsilon$. For independent bounded $[0,1]$ readings with 300,000 trials per preparation, $\epsilon=\sqrt{\log(4200)/600000}<0.00373$ gives 99% family coverage before systematic allowances. At this precision twice the gap uncertainty is just below the ideal difference. An independently calibrated power measurement can instead supply simultaneous uncertainties. Include phase stability, leakage, input normalization, missing readings and instrument calibration before testing. Do not estimate settings on the same data without accounting for that choice.

A positive gap rejects a specific complex representation of the tested readings on the fixed real input coordinates. An unresolved gap does not certify degeneracy for the full span. Ordinary complex optics with a common phase predicts degeneracy. A more general real analyzer or additional phase reference can break it. This does not test fundamental quantum mechanics against a new dynamics.

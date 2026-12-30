# A two-axis version of the unknown-input test

[Result](unanimous.md) · [Proof](unanimous-proof.md) · [Screen](unanimous-protocol.md)

Use the [49U preparation, timing, invalid-record and independent calibration controls](sixrays-check.md). Change the four inputs to the diagonal directions $(\pm1,\pm1)/\sqrt2$. Pick one late fair setting $n=x$ or $y$ for all readers. Give each launch with three agreeing signs $s$ score
$$2s\,u\cdot n-(\sqrt2-1).$$
Every other launch scores zero and remains in the denominator. The two nonzero possibilities are 1 and $1-2\sqrt2$. They depend only on whether the agreed sign matches the sign of the input component. For the ideal inputs $2E[uu^T]=I_2$. The proof of [49U](sixrays-proof.md) therefore bounds the expectation by $1-1/\sqrt2$ under any prior measurement and subsequent classical processing. The chosen inputs reduce the score range to $2\sqrt2$.

With independent .98 registration per reader and incident visibility .995 the quantum forecast is .327012 versus a ceiling of .292893. On **92,281 independent fresh launches** reject the classical hypothesis if the observed average exceeds
$$1-1/\sqrt2+.005+2\sqrt{\log(100)/92281}\ \simeq\ .312022.$$
This uses a .005 calibration allowance above the classical ceiling and a separate .005 below the quantum forecast. Hoeffding's one-sided bound gives size at most .01 and power at least .90 under those assumptions. Independent tomography, extra-copy checks, absence of advance setting leakage and calibration of the complete instrument including loss are prerequisites. The .005 allowances must cover the actual score effects, including any uncertainty in those checks. A null result alone does not establish an early record. At .95 efficiency and the same visibility this budget already exceeds the forecast gap.

The [comparison table](unanimous-design.csv) uses zero trial count when the tolerance leaves no guaranteed gap. At the same .98 and .995 inputs [49U](sixrays-design.csv) required 791,613 launches under its wider range and smaller margin. These are two designs developed on paper. Use the aligned version alone as primary on new data or adjust size for multiple tests. No significance is claimed for their selection. Standard quantum mechanics is the forecast, with no further fitted parameters.

## Checks

From OpticalStates in the [pinned environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B unanimous.py
OPENBLAS_NUM_THREADS=1 python3 -B unanimous_plot.py
~~~

[168 matrix tests](unanimous-data.csv) with seed 4922 compare the pulled-back effects, individual and majority signs and the two levels of agreement with direct propagation. [41 positive parents](unanimous-parent.csv) check the sharp coarse bound at varying rates. The eight diagonal probe and setting pairs also reproduce the forecast directly from the full sign probabilities. Absolute tolerance $10^{-10}$. Three tables and a figure reproduced byte for byte.

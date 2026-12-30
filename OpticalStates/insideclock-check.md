# Direct phase scores and a search over larger total orders

[Reader](insideclock.md) · [Proof](insideclock-proof.md) · [Literature and protocol](insideclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B insideclock.py
OPENBLAS_NUM_THREADS=1 python3 -B insideclock_plot.py
~~~

[Curve](insideclock-data.csv) · [Larger spaces](insideclock-search.csv) · [Broken premises](insideclock-controls.csv) · [Implementation](insideclock.py)

The table uses explicit Fourier effects for each of the twelve preparations and settings. A second method builds a quadratic reward by summing the individual signed matrix effects. SLSQP optimizes joint amplitudes from a flat start including total orders up to 2, 4 and 8. This checks candidate attainability and searches for violations within those mixers. The analytic bound covers other receivers. The largest observed search discrepancy was below $3\times10^{-14}$ including both held-out costs. There is no sampling and no random seed. The numerical crossing is 1.174474516923. At 1.5 the switched and common errors are 0.12008 and 0.17098.

With the signal cap removed, the sine vector at total two has mean signal one and switched error 2.86%. Giving an external file the true label defeats both bounds. Dephasing the order pair loses all evidence, whereas a **common** random time shift on a coherent product changes neither score. The exact ideal for three consecutive reference levels and a separable input has switched error at least 21.13% under the signal cap, even with no total restriction. Our particular product reaches 25%.

For a measurement use a trusted two-mode preparation, a relative phase delay, controlled joint mixing within each total, and the 51Z complete reporting rule. A three-dimensional joint sector requires a general three-path unitary, which a passive two-mode beam splitter need not implement. Verify the order cap, nonnegative spectrum, switch independence and absence of other phase references. Keep absent or ambiguous outputs under a uniform fallback. This is an ideal comparison. A finite-sample inference from scores and a separate order monitor is a further question.

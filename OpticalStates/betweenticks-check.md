# Timing predictions, controls and one test

[Reader](betweenticks.md) · [Proof](betweenticks-proof.md) · [Literature and protocol](betweenticks-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B betweenticks.py
OPENBLAS_NUM_THREADS=1 python3 -B betweenticks_plot.py
~~~

[601 delays](betweenticks-data.csv) · [720 assignments](betweenticks-orders.csv) · [Five controls](betweenticks-tests.csv) · [Computation](betweenticks.py) · [Figure script](betweenticks_plot.py)

Python 3.12.14, NumPy 2.3.5, Matplotlib 3.10.8. With seed 5808, the direct Fourier transform and sine ratio agree at 320 held-out times within $10^{-9}$. All permutations used independent integrated matrix products. The coarsest 24-point Gauss–Legendre quadrature missed the score tolerance, worst error $1.65\times10^{-8}$ rounded up. Orders 48 and 96 gave errors below $2.7\times10^{-15}$. The exact score bounds do not rely on quadrature. At the nominal pair order the estimate of $\Pr(L>0.05)$ moved from 0.7600 to 0.7575 on refining from 2,000 to 8,000 midpoint samples. The largest grid change was 0.0025 over all five examples. Grid differences do not measure sampling uncertainty. The half-step prediction at exact minimal cost fails as a universal finite-error formula. A 0.04 radian calibration rotation reduces one midpoint to 0.5864. Uniform subbands, reweighting and the combined test still satisfy the robust bound. A compact sine pulse with two-sided spectrum passes a binary test over a finite shift window, checked at 40 and 160 samples.

**One predeclared analogue comparison.** Use six calibration launches or repeated preparations to establish the distinct labels with outside sums at most 0.05, an independent transfer measurement for the half-power cap on the occupied span, and spectral action metrology giving $B\le0.43$. Verify stable translation, the spectral edge, tails, losses and clock drift. Then apply 2,000 independent delays uniform between the first and last times. Allow total variation 0.01 in this law. Measure all outputs. Score one when measured $L>0.04$ or the trial is invalid. An absolute sum error at most 0.01 ensures every true $L>0.05$ scores. Use joint calibration risk at most 0.005 for all these bounds, which are design requirements. The model predicts mean at least 0.27097. A fraction below 0.234 rejects it at total risk below 0.01 since $\sqrt{\log(200)/4000}<0.0364$. The midpoint and assignment comparisons are mathematical diagnostics only. This tests the controlled linear waveform explanation. No click experiment or fundamental departure is claimed.

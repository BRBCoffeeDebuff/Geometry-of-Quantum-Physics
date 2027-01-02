# 59P · Circular amplitude and survival checks

[Reader](ringarrival.md) · [Proof](ringarrival-proof.md) · [Literature and protocol](ringarrival-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B ringarrival.py
OPENBLAS_NUM_THREADS=1 python3 -B ringarrival_plot.py
~~~

[288 settings](ringarrival-data.csv) · [Simulation](ringarrival.py) · [Plot](ringarrival_plot.py)

Grid sizes 32, 128 and 512 per oscillation. The left plot shows four cycles of the sixteen-cycle pattern on a rescaled quarter period, with the same intensity normalization. Trial mass 0.5 with 0.2 and 0.85 held out. Compare spectral first moments by FFT, the direct integral of absolute intensity differences, and the discrete conditional survival product. For an incoherent mixture calculate the grade from the coherent coefficients since energy is diagonal, then remove the cross term from the intensity. The two labels become independent of time. A shift by three leaves the discrepancy unchanged and consumes $3q$ additional units. The fixed-amplitude control violates a uniform mean budget.

Deterministic. Maximum balanced-survival, amplitude product, grade and cosine score residual below $1.8\times10^{-12}$. Maximum relative discrepancy quadrature bias fell from 0.00161 to 0.00000628, and relative disagreement of the interruption estimates from 0.00324 to 0.00001265. Zero cases excluded only from relative comparisons. The stable formula for the small miss uses $d^2/[2(S+\sqrt{S^2-d^2})]$.

At $q=0.5,n=16$ bounded mean, $G=8/17$, $\eta\approx9.49\times10^{-7}$ and $V\approx0.0749$. The power bound 0.326 is looser here than the trivial 0.25. Multiply the arm sign by the cosine of the calibrated sixteenth harmonic at the timestamp, assign zero to silence. Expect $qv/2=2/17$. Under the balanced independent-label null the expectation vanishes. With 2,000 independent launches, Hoeffding gives a two-sided 95% radius below 0.061. Reject the null at absolute mean above 0.071 if total timing and label bias is independently bounded by 0.01. Use one phase and harmonic chosen before collecting data. Measure timestamp response with a common pulser, check efficiency on each arm and calibrate energy from populations above a known floor. This score tests correlation only. A violation of the power inequality would require simultaneous upper bounds on grade and interruption error.

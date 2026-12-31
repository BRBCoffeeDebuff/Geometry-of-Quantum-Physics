# A prospective gate measurement

[Reader](switchgate.md) · [Proof](switchgate-proof.md) · [Literature and protocol](switchgate-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B switchgate.py
OPENBLAS_NUM_THREADS=1 python3 -B switchgate_plot.py
~~~

First run [53M](onehump-check.md) or use its tracked tables. To bypass floating point search, **python3 -B switchgate_exact.py** checks both old certificates, the additional mean-zero matrix and the two gate integrals from the stored integer witness. The matrix passes at 1.12. A 1.13 attempt fails the sufficient test. A tighter exploratory ±.010 estimate was also unsupported. The declared .015 target passes. [All bounds](switchgate-data.csv) use upward rounding for errors. At excess .0005 the interval already includes a third.

[Controls](switchgate-controls.csv) compare direct products of successive rotations against a spectral shift by one frequency, using 16,384 through 65,536 points. Gate and amplitude discrepancies stay below $3\times10^{-12}$. The cusps in the two alternative angles give slowly converging derivative estimates, about $7\times10^{-6}$ error even at the largest grid for the slower control. Use the analytic speeds. The constant violates the pin, the two nonconstant controls exceed the minimum, all have the same mean transfer as the ideal optimum. The second gate emphasizes both ends. The deterministic alternative checks do not give additional independent discoveries.

### Predeclared example with independent trials

Use a long flat calibrated beam with a synchronized modulator and a linear power meter, or one photon per trial with a uniform temporal density and ideal direct detection. Both predict the same incident-normalized fraction $\int gq\,dm$ for each specified switch. In the photon version the single score is one for an accepted second-path event and zero otherwise, including absence. Test the **middle gate alone** at 5%. A separate reference run maps incident flux, gate transmission, live time, phase alignment, path loss, leakage, saturation and background. Bound their combined shift of the mean independently at .002 before using the following numbers. For instance a gate timing offset $\Delta\theta$ contributes at most $|\Delta\theta|/2$. This is an assumed hard systematic budget. If it is statistical, reserve separate confidence error and recompute. Multiphoton pulses, recovery correlations and common drift require validation before applying the independent bounded-score bound.

[Sample sizes](switchgate-noise.csv) use $n\ge\log(40)/(2r^2)$ from two-sided Hoeffding. With $r=.002$, 461,110 independent trials suffice for that precision. Reject exact minimization under the calibrated conditions if the mean lies outside [.298171435,.331997525]. This controls size, with no claim of high power against a third under worst-case bias. For a larger margin use the full-speed alternative at .375. Repeated gate searches would need separate data or multiplicity correction. Independent verification of the pin, transfer, speed and flat illumination is essential. A constant bias bound on readings cannot by itself repair violations of those constraints. No hardware data were taken.

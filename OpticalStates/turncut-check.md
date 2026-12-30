# Rates, controls and error budget

[Reader](turncut.md) · [Proof](turncut-proof.md) · [Registration](turncut-protocol.md)

Run in OpticalStates under the [replay environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B turncut.py
OPENBLAS_NUM_THREADS=1 python3 -B turncut_plot.py
~~~

The [48-row list](turncut-rates.csv) numbers the axes **1 to 3**, with first angle given by origin, all angles in radians. Each row specifies the input phase, ordered site questions, scored joint sign and weight within the indicated sum. Divide the base and swap weights by $K$ for the final score. Tiny negative values in the computed zeros are floating-point residuals. Direct Kraus propagation and pulled-back effects agree with the predictions to below $10^{-14}$, also checked at 12 extra origins with seed 5006. Tolerance $10^{-10}$.

The [conditional box tests](turncut-boxes.csv) use 216 nonnegative variables spanning three settings per reader. The worst excess $d_s-b_{i,s}-f_{i,s}$ is zero in six tests. Without pair consistency or without the transposition penalty the worst excess reaches one. The [angular sweep](turncut-coverage.csv) finds an uncovered direction with one origin. This breaks that proof step alone. With both origins the capped coverage reaches the analytic floor at 15 degrees. Three tables and the figure replayed byte for byte.

The coefficients sum to $B=4+28/K$. An absolute upward perturbation of at most $\epsilon$ on every tested probability increases the score by at most $B\epsilon$. The ideal gap is exhausted at $(1/16-4P)/B\simeq0.00010506$. This conservative tolerance covers arbitrary perturbations to the listed rates. Statistical sampling, preparation leakage and setting independence must be examined before applying it to a device. This would test memory models within conventional quantum predictions.

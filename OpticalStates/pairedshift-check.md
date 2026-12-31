# 59Y · A direct two-pointer experiment

[Reader](pairedshift.md) · [Proof](pairedshift-proof.md) · [Literature and protocol](pairedshift-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B pairedshift.py
OPENBLAS_NUM_THREADS=1 python3 -B pairedshift_plot.py
~~~

[224 spectral evaluations](pairedshift-data.csv) · [64 propagation checks](pairedshift-checks.csv) · [Code](pairedshift.py) · [Figure](pairedshift_plot.py)

Use Fourier synthesis of both shift matrices and propagate the product amplitudes with and without intermediate blank projections. Check all accumulated date probabilities versus the differences of positions and test the retention of a newly marked position. The stopped control freezes the second pointer. One step later the first has advanced one place so a sharp date is wrong with probability one. A dark component contributes no motion. The always-active column charges the second motion even on silent launches.

Maximum identity residual below $5.67\times10^{-15}$ and maximum retention error below $1.56\times10^{-14}$. At large sizes use FFT probabilities for the arriving wave and exact discrete adjustment of the second pointer, with continuum values from scalar root finding, no draws. The reported zero target gives finite random accuracy $1/N$. The discrete optimization over floor shifts changes no position probabilities. At 32,768 ticks and 95% accuracy the second angle is 2.33443 versus 2.33453 in the limit. The arrival costs for flat, exponential, shaped and alternate-only laws are 0.01553, 0.01616, 0.00128 and 1.58175. The last is a failed regularity control. The smooth-limit column is a benchmark only there.

### Instrument scale

Use 32 steps, exponential conditional masses, $q=1-e^{-1}$, 95% target. Label every launch by actual inspection tick, reported difference and a later rereading or silence. Independently calibrate shift steps, sector leakage, time origin and relative phase. For 10,000 independent launches the expected correct fraction per launch is 0.60051. Allow 0.005 absolute systematic bias. A two-sided 95% Hoeffding test rejects the proposed finite implementation for a discrepancy above 0.0186. Keep this single primary setting. A stopped second pointer is a diagnostic, not a second choice of primary endpoint. The energy comparison needs a calibrated full generator. A finite experiment cannot by itself establish an asymptotic optimum.

# A cycle, a cutoff and three calibrated comparisons

[Reader](sheetstrength.md) · [Proof](sheetstrength-proof.md) · [Literature and protocol](sheetstrength-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B sheetstrength.py
OPENBLAS_NUM_THREADS=1 python3 -B sheetstrength_plot.py
~~~

[Code](sheetstrength.py) · [Plot](sheetstrength_plot.py) · [124 rows](sheetstrength-data.csv)

Seed 55617. Tolerance $10^{-8}$ for deterministic comparisons. All observations below are numerical or prospective.

* Use eight lattice sizes through 79, including odd and even. Compare the square root of a difference Laplacian by diagonalization with explicit real Fourier matrices. Test constant driving, a local discrete derivative term of coefficient 0.09 and a fivefold enhancement of the lowest frequency. The derivative term leaves a 0.09 residual on disjoint next-nearest edges. The flat law on eight bins has raw off-diagonal layer covariance −0.125 and disjoint edge covariance zero to arithmetic precision.
* For finite layer thickness $h$ compare the depth increment covariance from the stationary two-point function with independent innovations. Simulate 5,000 and 120,000 independent pairs of sections. The two edges start at 0 and 4 of eight bins. At $h=1/16$, the mean product of signs of their changes is predicted to be −0.000187 under flat driving and −0.148946 under the enhanced low mode, using $2\arcsin(\rho)/\pi$. The larger samples gave $0.00215\pm0.00289$ and $-0.15098\pm0.00285$. Six standard errors for regression checks. The small nonzero null matters because the layer has finite thickness.
* In the continuum compare the sharp square gate with its periodic mean-zero integral. Gate rows give the cutoff, derivative length in the step column, two variances, increment over the previous octave and its asymptotic value. At $2^{20}$ with $\ell=0.3$, the sharp variance rises by 0.07943 per octave. The integrated reading tends to about 2.799. Filtering a finite number of harmonics is a convergence check. A band-limited function cannot serve as a compactly supported test of locality. Probe rows give twice the current variance divided by the original action for exponentially weighted modes. Flat driving gives one at every width in these units.

## Prospective finite emulator test

Use the eight-bin geometry just specified. Freeze the two edge pairs, the gap and 3,000 independent launches. Calibrate the time step, overall gain, drift, leakage to other bins and sign thresholds on independent controls. Allow 0.02 combined bias with failure probability 0.005. Retain zeros. Reject the flat, positive-strength model only for an average sign product below $-0.000187-0.02-\sqrt{2\log(200)/3000}$, approximately −0.080. Total risk at most 1%. This tests one implementation of the finite law. It cannot verify an exact continuum gate limit or establish that light carries an accessible second clock.

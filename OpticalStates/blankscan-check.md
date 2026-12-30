# Coherent faults, grids and power

[Reader](blankscan.md) · [Proof](blankscan-proof.md) · [Literature and protocol](blankscan-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B blankscan.py
OPENBLAS_NUM_THREADS=1 python3 -B blankscan_plot.py
~~~

[Matrix checks](blankscan-checks.csv) exponentiate each rotation, form the actual phase averages, compare with the Fourier masks and diagonalize the measured Hermitian part on all states and on the non-target subspace. The four cases use equal, opposite, one-sided and independent phases. Twice-spins 0 through 18 and held-out 35 and 52 were tested at multiple determinant shifts. The largest mask error was below $1.6\times10^{-15}$ against $10^{-9}$. A finite grid longer than the largest possible Fourier order in each particular check integrates that matrix exactly. This check depends on dimension. The proof does not. [Fixed grids](blankscan-alias.csv) of size $M$ fail for a shift $6M$. [Uniform estimates](blankscan-data.csv) also cover spin blocks absent from propagation. No grid is counted as sampling evidence.

Use the [52P calibrations](signedbit-check.md) and independently verify an additional bound of .0005 in total variation on the applied common phase distribution relative to uniform. Its effect on a probability in $[0,1]$ is at most .0005. A common angle with fixed additive offsets before and after the mixer preserves the Fourier mask and the blank rate. Setting-dependent splitter drift or a hidden side channel needs separate bounds. Record every launch with missed controls as failures.

The [prospective rule](blankscan-power.csv) rejects $w\le.9$ at **130,331 bright in 150,000** independent trials or more. The null rate is at most .86715005. Conditional size is below .02470 and power exceeds .99999 at the calibrated alternative of at least .87274427. Reserve .025 for joint calibration failure. This is an alternative to 52P. Testing both needs multiplicity control.

A truly discrete dial has total variation one from uniform. A histogram cannot establish the required continuous density bound over unbounded frequencies. One would need an independently justified analog noise or phase-generation law, or a separate spectral constraint. No experiment has been performed.

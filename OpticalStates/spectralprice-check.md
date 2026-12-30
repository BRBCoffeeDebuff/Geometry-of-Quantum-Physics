# Interpreting a frequency-resolved test

[Reader](spectralprice.md) · [Proof](spectralprice-proof.md) · [Literature and protocol](spectralprice-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B spectralprice.py
OPENBLAS_NUM_THREADS=1 python3 -B spectralprice_plot.py
~~~

Use the [53M integer trial](onehump-trial.csv). [Spectrum and gate table](spectralprice-data.csv) compares direct sine propagation at 8,191 and 16,383 positive modes with full-period Fourier coefficients on four times the temporal grid. Phase rotations are real two-path matrices. Single harmonics are cross-checked against Bessel functions. All three profiles include the reserved carrier indices. The image comparison has maximum wave error below $1.2\times10^{-13}$ and first-moment, gate and squared-moment grid changes below $2\times10^{-16}$ in the recorded runs. Values below $10^{-14}$ share a plotting floor. The fast profile at $L=1024$ gives .125000005 against .25. At $L=1$ simply deleting the unphysical outputs loses 11.38% for the single harmonic. [Unused-column and sign controls](spectralprice-drive.csv) use a general unitary diagonal on the signed ladder. The other-column modification changes the determinant. A third and fourth path with opposite added phases give the same ambiguity at determinant one.

### A finite reading

Prepare one mode at known $L\Omega$. Read both paths with a calibrated frequency sorter and separately repeat the smooth time gate of [53N](switchgate-check.md). Count blanks and missing bins. To measure the absolute moment, the contribution beyond $|K|>R$ is at most $2B^2/R$ for this positive-frequency completion. This can be expensive. The following example avoids an unbounded score.

Using the 53M trial at $L=1$ in the engineered positive ladder, score **any** frequency change. Since the floor excludes downshifts, the mean signed shift .01699 already bounds this probability above. The uncorrected signed-envelope trial has out-of-range mass .02654 and cannot be a physical probability law on that ladder. Compare instead the normalized physical alternatives of idle versus the corrected switch. A higher contrast control is the single harmonic at $L=1$ with mean .122449 and second moment .130102. Since $K\ge0$ is integer, the change probability is at least $(\mathbb E K)^2/\mathbb E K^2>.115$ from the computed moments. For a proposed test use a conservative nominal floor .11, confirm independently with calibrated low-mode transition probabilities before freezing apparatus settings. With combined absolute error at most .01, 1,200 independent trials at midpoint .055 give each one-sided Hoeffding error at most $\exp[-2(1200)(.045)^2]<.008$ for the two separated hypotheses. Use the single harmonic only for that primary test. A smaller rate rejects the specified completion and calibration. It does not test quantum mechanics against the geometry. Independent mode initialization, drive stability, bin crosstalk, loss, recovery and dark-event checks are required. A frequency-mode emulator is a safer interpretation than an optical slowly varying envelope at $L=1$.

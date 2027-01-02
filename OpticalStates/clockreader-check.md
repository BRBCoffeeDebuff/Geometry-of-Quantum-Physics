# Testing the clock in the reader

[Reader](clockreader.md) · [Proof](clockreader-proof.md) · [Literature and protocol](clockreader-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B clockreader.py
OPENBLAS_NUM_THREADS=1 python3 -B clockreader_plot.py
~~~

[65 settings](clockreader-data.csv) · [Clock amplitudes](clockreader-states.csv). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Seed 54011 for known phase offsets.

Compute the best clock by diagonalization. Check upper and lower bounds using the largest and smallest ratios of matrix action to the positive trial vector, within $10^{-7}$. Independently group actual amplitudes by total energy and invert the conditional columns by singular value decomposition. Agreement is within $10^{-9}$, including the held-out ladders and clock cutoffs. Phase gradients averaged over $L$ roots of unity with no compensation give overlap 0.5. A pair of logical states at the same one-photon energy gives one. The shared column uses the correlated preparation with $M=L-1$ only, repeated alongside the scan for reference. The code constructs the joint amplitudes and decodes using the total energy. It never conditions the success rate on a favorable energy.

At $L=8,M=16$ the uniform, sine and optimal overlaps are 0.94853, 0.96242 and 0.96499. At $M=511$ the ratio of exact error to leading asymptotic error is 0.987 for $L=8$ and 0.974 for $L=13$. The design using only one harmonic is exact for $L=2$. Counting clock levels alone misses the quality of their preparation.

### Possible clock test

Use the specified $L=8$ source transformation, an independently generated entangled test pair and a trusted Bell analyzer. Require a product clock of at most eight levels for the independent ceiling 0.912899. For the contrasting prearranged preparation use the eight-term shared state and the total-energy reader. Verify separately the implemented source energy blocks, absence of other phase references at the receiver, support bounds, input independence, drift, phase gradients and detection loss. Preserve missed and failed trials as failures. This requires independent device characterization. The ceiling is specific to the stipulated source channel.

One prospective test of the product model uses 8,192 independent launches. Reject if measured overlap exceeds 0.912899 plus 0.01 externally bounded total bias plus $\sqrt{\log(100)/(2\cdot8192)}$ (threshold about 0.940). One-sided conditional false rejection is at most 1%. The shared ideal exceeds it by 0.060. A null is compatible with impaired shared preparation. A violation challenges the specified independent implementation, possibly via a clock leak. Ordinary quantum mechanics predicts both cases. The scans do not constitute experimental trials or separate significance tests.
